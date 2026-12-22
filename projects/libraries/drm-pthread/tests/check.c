#include "drm_pthread.h"
#include <assert.h>
#include <errno.h>
#include <stdio.h>
#include <unistd.h>
extern int plugin_signal(pthread_cond_t *);
extern int plugin_wait(pthread_cond_t *, pthread_mutex_t *);
static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t cv = PTHREAD_COND_INITIALIZER;
static int ready, reverse;
static void *worker(void *unused)
{
    (void)unused;
    assert(!pthread_mutex_lock(&m));
    ready = 1;
    assert(!(reverse ? plugin_wait(&cv,&m) : drm_cond_wait(&cv,&m)));
    assert(!pthread_mutex_unlock(&m));
    return NULL;
}
int main(void)
{
    alarm(60);
    pthread_condattr_t a;
    assert(!pthread_condattr_init(&a));
    assert(!pthread_condattr_setpshared(&a,PTHREAD_PROCESS_SHARED));
    pthread_cond_t other;
    assert(drm_cond_init(&other,&a) == ENOTSUP);
    assert(!pthread_condattr_destroy(&a));
    for (int i=0; i<10000; ++i) {
        ready=0; reverse=i%2;
        pthread_t t;
        assert(!pthread_create(&t,NULL,worker,NULL));
        for (;;) {
            assert(!pthread_mutex_lock(&m));
            if (ready) break;
            assert(!pthread_mutex_unlock(&m));
            sched_yield();
        }
        assert(drm_cond_destroy(&cv)==EBUSY);
        assert(!(reverse ? drm_cond_signal(&cv) : plugin_signal(&cv)));
        assert(!drm_cond_destroy(&cv));
        assert(!drm_cond_init(&cv,NULL));
        assert(!pthread_mutex_unlock(&m));
        assert(!pthread_join(t,NULL));
    }
    assert(!drm_cond_destroy(&cv));
    puts("10000 cross-dylib handoffs with immediate reuse passed");
}
