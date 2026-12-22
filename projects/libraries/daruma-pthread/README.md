# daruma-pthread 0.1.0 — experimental Darwin condition variables

Daruma #95 under #89. This is a cooperative runtime for macOS arm64.
The ABI is provisional. No system libraries are replaced.

## Build and try

Run `make check CC=/usr/bin/clang` from this directory. The test executable
and a separately linked plugin exchange signals in both directions. The second
test cancels one waiter while another survives. Use a private prefix for a
consumer test (the following commands run from this directory).

```sh
prefix=$(mktemp -d)
make install PREFIX="$prefix"
clang -I"$prefix/include" -dynamiclib tests/plugin.c -L"$prefix/lib" -ldaruma_pthread \
  -install_name @rpath/plugin.dylib -o "$prefix/lib/plugin.dylib"
clang -I"$prefix/include" tests/check.c "$prefix/lib/plugin.dylib" \
  -L"$prefix/lib" -ldaruma_pthread -Wl,-rpath,"$prefix/lib" -o "$prefix/check"
"$prefix/check"
```

For RPM builds, archive Makefile, daruma_pthread.c, daruma_pthread.h, tests/*.c
and the repository LICENSE under daruma-pthread-0.1.0/ in a gzip tarball.
Use pkgs/daruma-pthread/daruma-pthread.spec. The developer package supplies
the header and link symlink. Consumers must set an appropriate run path.

## Contract

Use PTHREAD_COND_INITIALIZER or daruma_cond_init, a normal process-private
pthread mutex and a predicate loop. Call daruma_cond_wait or daruma_cond_timedwait
with that mutex locked. Deadlines are absolute CLOCK_REALTIME values.
Notify via daruma_cond_signal or daruma_cond_broadcast. Prevent new waits before
daruma_cond_destroy. It returns EBUSY if unselected waiters remain. Never copy
a live object. Only deferred cancellation is in scope.

The address identifies a queue in one shared runtime. Each waiter owns a
private event. Selection detaches the waiter under a bucket lock before
it attempts to reacquire the caller's mutex. A cancelled selected waiter
can pass its signal to an earlier eligible registration. The queue holds
no reference to released public storage after selection.

Every module using the same condition must opt in, including inline timed
waits. Existing libraries may continue using system pthreads for separate
objects. For a closed binary use owner callbacks or separate events.
A cached address works only if the operation on it uses this API.
Stock std::condition_variable is not integrated by including this header.
Do not mix stock C++ waits with wrapper notifications.

The GCC bridge is a separate diagnostic experiment. Release blockers include
bootstrap and linkage integration, contention and cancellation stress,
error paths, process lifecycle, relative waits, compatibility and full #76
validation. No async cancellation, process-shared conditions or post-fork
use before exec. The current prototype aborts on internal mutex setup or
reacquisition failure. No performance guarantee.
