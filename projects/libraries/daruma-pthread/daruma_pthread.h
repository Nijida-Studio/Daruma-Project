// SPDX-License-Identifier: Apache-2.0
#ifndef DARUMA_PTHREAD_H
#define DARUMA_PTHREAD_H
#include <pthread.h>
#include <time.h>
#ifdef __cplusplus
extern "C" {
#endif
/* Process-private only. Every operation on a given object must use this API. */
int daruma_cond_init(pthread_cond_t *, const pthread_condattr_t *);
int daruma_cond_destroy(pthread_cond_t *);
int daruma_cond_wait(pthread_cond_t *, pthread_mutex_t *);
int daruma_cond_timedwait(pthread_cond_t *, pthread_mutex_t *, const struct timespec *);
int daruma_cond_signal(pthread_cond_t *);
int daruma_cond_broadcast(pthread_cond_t *);
#ifdef __cplusplus
}
#endif
#endif
