// SPDX-License-Identifier: Apache-2.0
#include "daruma_pthread.h"
#include <errno.h>
#include <stdint.h>
#include <stdlib.h>

/* A waiter's own event survives destruction and reuse of the public object.
   The bucket lock serializes registration, selection and cancellation. */
typedef struct waiter {
    struct waiter *next;
    pthread_cond_t *key;
    pthread_mutex_t *mutex;
    pthread_cond_t event;
    uint64_t ticket, cutoff;
} waiter;

typedef struct {
    pthread_mutex_t gate;
    waiter *head;
    uint64_t sequence;
} bucket;

static bucket table[127];
static pthread_once_t once = PTHREAD_ONCE_INIT;

static void setup(void)
{
    for (size_t i = 0; i < sizeof table / sizeof *table; ++i)
        if (pthread_mutex_init(&table[i].gate, NULL)) abort();
}

static bucket *lookup(const pthread_cond_t *key)
{
    pthread_once(&once, setup);
    return &table[((uintptr_t)key >> 3) % (sizeof table / sizeof *table)];
}

int daruma_cond_init(pthread_cond_t *key, const pthread_condattr_t *attr)
{
    if (attr) {
        int scope;
        int rc = pthread_condattr_getpshared(attr, &scope);
        if (rc) return rc;
        if (scope != PTHREAD_PROCESS_PRIVATE) return ENOTSUP;
    }
    return pthread_cond_init(key, attr);
}

int daruma_cond_destroy(pthread_cond_t *key)
{
    bucket *b = lookup(key);
    pthread_mutex_lock(&b->gate);
    for (waiter *w = b->head; w; w = w->next)
        if (w->key == key) {
            pthread_mutex_unlock(&b->gate);
            return EBUSY;
        }
    int rc = pthread_cond_destroy(key);
    pthread_mutex_unlock(&b->gate);
    return rc;
}

/* On deferred cancellation, pass a consumed signal only to a waiter
   that was already queued at the original notification. */
static int select_waiters(bucket *b, uintptr_t address, uint64_t cutoff, int all)
{
    waiter **link = &b->head;
    while (*link) {
        waiter *w = *link;
        if ((uintptr_t)w->key != address || w->ticket > cutoff) {
            link = &w->next;
            continue;
        }
        int rc = pthread_cond_signal(&w->event);
        if (rc) return rc;
        *link = w->next;
        w->key = NULL;
        w->cutoff = all ? 0 : cutoff;
        if (!all) break;
    }
    return 0;
}

static int notify(pthread_cond_t *key, int all)
{
    bucket *b = lookup(key);
    pthread_mutex_lock(&b->gate);
    int rc = select_waiters(b, (uintptr_t)key, b->sequence, all);
    pthread_mutex_unlock(&b->gate);
    return rc;
}

int daruma_cond_signal(pthread_cond_t *key) { return notify(key, 0); }
int daruma_cond_broadcast(pthread_cond_t *key) { return notify(key, 1); }

typedef struct {
    bucket *b;
    waiter *w;
    uintptr_t address;
} cleanup;

static void finish(cleanup *c, int cancelled)
{
    waiter *w = c->w;
    if (w->key) {
        waiter **link = &c->b->head;
        while (*link != w) link = &(*link)->next;
        *link = w->next;
    } else if (cancelled && w->cutoff) {
        select_waiters(c->b, c->address, w->cutoff, 0);
    }
    pthread_mutex_unlock(&c->b->gate);
    pthread_cond_destroy(&w->event);
    if (pthread_mutex_lock(w->mutex)) abort();
}

static void cancel_wait(void *p) { finish(p, 1); }

static int wait_impl(pthread_cond_t *key, pthread_mutex_t *mutex,
                     const struct timespec *deadline)
{
    bucket *b = lookup(key);
    waiter w = { .key = key, .mutex = mutex, .event = PTHREAD_COND_INITIALIZER };
    cleanup c = { b, &w, (uintptr_t)key };
    pthread_mutex_lock(&b->gate);
    waiter **tail = &b->head;
    while (*tail) tail = &(*tail)->next;
    w.ticket = ++b->sequence;
    *tail = &w;
    int rc = pthread_mutex_unlock(mutex);
    if (rc) {
        *tail = NULL;
        pthread_mutex_unlock(&b->gate);
        pthread_cond_destroy(&w.event);
        return rc;
    }
    pthread_cleanup_push(cancel_wait, &c);
    rc = deadline ? pthread_cond_timedwait(&w.event, &b->gate, deadline)
                  : pthread_cond_wait(&w.event, &b->gate);
    pthread_cleanup_pop(0);
    if (!w.key && rc == ETIMEDOUT) rc = 0;
    finish(&c, 0);
    return rc;
}

int daruma_cond_wait(pthread_cond_t *key, pthread_mutex_t *mutex)
{ return wait_impl(key, mutex, NULL); }

int daruma_cond_timedwait(pthread_cond_t *key, pthread_mutex_t *mutex,
                       const struct timespec *deadline)
{
    if (!deadline || deadline->tv_nsec < 0 || deadline->tv_nsec >= 1000000000L)
        return EINVAL;
    return wait_impl(key, mutex, deadline);
}
