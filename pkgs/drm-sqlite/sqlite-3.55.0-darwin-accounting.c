/* SPDX-License-Identifier: Apache-2.0
** Daruma #275. Exercise the staged library at the Darwin zone boundary.
** The largest request matches sessionBufferGrow() in SQLite 3.55.0.
** The test touches only the endpoints of each large buffer.
*/
#include <assert.h>
#include <dlfcn.h>
#include <limits.h>
#include <malloc/malloc.h>
#include <sqlite3.h>
#include <stdio.h>
#include <sys/stat.h>
#include <unistd.h>

#ifdef NDEBUG
# error This regression check requires assertions
#endif

#define MAX_REQUEST 2147483391ULL

static void check_status(unsigned char *p, sqlite3_uint64 requested){
  sqlite3_int64 count, peak, bytes;
  sqlite3_uint64 capacity = sqlite3_msize(p);
  assert(sqlite3_status64(SQLITE_STATUS_MALLOC_COUNT, &count, &peak, 0)==SQLITE_OK);
  assert(sqlite3_status64(SQLITE_STATUS_MEMORY_USED, &bytes, &peak, 0)==SQLITE_OK);
  assert(count==(p!=NULL));
  assert(bytes==sqlite3_memory_used() && bytes>=0 && bytes==(sqlite3_int64)capacity);
  if( p ){
    size_t zone = malloc_size(p);
    assert(capacity>=requested && capacity<=INT_MAX && capacity<=zone);
    if( zone<=INT_MAX ) assert(capacity==zone);
    printf("requested=%llu zone=%zu usable=%llu tracked=%lld\n",
           requested, zone, capacity, bytes);
  }else{
    assert(capacity==0 && bytes==0);
  }
}

static void exercise(sqlite3_uint64 requested, int grow){
  unsigned char *p = NULL;
  if( grow ){
    p = sqlite3_malloc64(65536);
    assert(p);
    p[0] = 42;
    check_status(p, 65536);
    p = sqlite3_realloc64(p, requested);
    assert(p && p[0]==42);
  }else{
    p = sqlite3_malloc64(requested);
    assert(p);
    p[0] = 42;
  }
  p[requested-1] = 23;
  check_status(p, requested);
  assert(sqlite3_realloc64(p, MAX_REQUEST+1)==NULL);
  assert(p[0]==42 && p[requested-1]==23);
  check_status(p, requested);
  if( grow ){
    p = sqlite3_realloc64(p, 65536);
    assert(p && p[0]==42);
    check_status(p, 65536);
  }
  sqlite3_free(p);
  check_status(NULL, 0);
}

int main(int argc, char **argv){
  Dl_info library;
  struct stat want, have;
  sqlite3_uint64 last_page = ((sqlite3_uint64)INT_MAX+1) - getpagesize();
  assert(argc==2 && dladdr((void *)sqlite3_malloc64, &library));
  assert(stat(argv[1], &want)==0 && stat(library.dli_fname, &have)==0);
  assert(want.st_dev==have.st_dev && want.st_ino==have.st_ino);
  assert(sqlite3_initialize()==SQLITE_OK);
  check_status(NULL, 0);
  assert(sqlite3_malloc64(MAX_REQUEST+1)==NULL);
  assert(last_page<MAX_REQUEST);
  for(int grow=0; grow<=1; ++grow){
    exercise(last_page, grow);
    exercise(last_page+1, grow);
    exercise(MAX_REQUEST, grow);
  }
  assert(sqlite3_shutdown()==SQLITE_OK);
  check_status(NULL, 0);
  return 0;
}
