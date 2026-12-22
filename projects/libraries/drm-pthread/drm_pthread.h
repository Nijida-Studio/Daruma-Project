// SPDX-License-Identifier: Apache-2.0
#ifndef DRM_PTHREAD_H
#define DRM_PTHREAD_H
#include <pthread.h>
#include <time.h>
#ifdef __cplusplus
extern "C" {
#endif
/* Process-private only. Every operation on a given object must use this API. */
int drm_cond_init(pthread_cond_t *, const pthread_condattr_t *);
int drm_cond_destroy(pthread_cond_t *);
int drm_cond_wait(pthread_cond_t *, pthread_mutex_t *);
int drm_cond_timedwait(pthread_cond_t *, pthread_mutex_t *, const struct timespec *);
int drm_cond_signal(pthread_cond_t *);
int drm_cond_broadcast(pthread_cond_t *);
#ifdef __cplusplus
}
#endif
#endif
