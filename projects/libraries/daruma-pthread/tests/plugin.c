#include "daruma_pthread.h"
int plugin_signal(pthread_cond_t *key) { return daruma_cond_signal(key); }
int plugin_wait(pthread_cond_t *key, pthread_mutex_t *mx)
{ return daruma_cond_wait(key, mx); }
