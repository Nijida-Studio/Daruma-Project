#include "drm_pthread.h"
int plugin_signal(pthread_cond_t *key) { return drm_cond_signal(key); }
int plugin_wait(pthread_cond_t *key, pthread_mutex_t *mx)
{ return drm_cond_wait(key, mx); }
