#include "daruma_pthread.h"
#include <assert.h>
#include <unistd.h>
static pthread_mutex_t mx = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t cv = PTHREAD_COND_INITIALIZER;
static int entered;
static void unlock(void *p) { assert(!pthread_mutex_unlock(p)); }
static void *worker(void *unused)
{
    (void)unused;
    assert(!pthread_mutex_lock(&mx));
    pthread_cleanup_push(unlock, &mx);
    ++entered;
    assert(!daruma_cond_wait(&cv, &mx));
    pthread_cleanup_pop(1);
    return NULL;
}
int main(void)
{
    alarm(60);
    for (int i=0; i<1000; ++i) {
        pthread_t a,b;
        entered=0;
        assert(!pthread_create(&a,NULL,worker,NULL));
        assert(!pthread_create(&b,NULL,worker,NULL));
        for (;;) {
            assert(!pthread_mutex_lock(&mx));
            if (entered==2) break;
            assert(!pthread_mutex_unlock(&mx));
            sched_yield();
        }
        assert(!pthread_cancel(a));
        assert(!pthread_mutex_unlock(&mx));
        void *result;
        assert(!pthread_join(a,&result) && result==PTHREAD_CANCELED);
        assert(!pthread_mutex_lock(&mx));
        assert(!daruma_cond_broadcast(&cv));
        assert(!daruma_cond_destroy(&cv));
        assert(!daruma_cond_init(&cv,NULL));
        assert(!pthread_mutex_unlock(&mx));
        assert(!pthread_join(b,NULL));
    }
    assert(!daruma_cond_destroy(&cv));
}
