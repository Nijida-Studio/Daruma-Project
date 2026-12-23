CC = clang
CFLAGS ?= -O2
WARN = -std=c11 -Wall -Wextra -Werror -I.
PREFIX ?= /usr/local
LIB = libdaruma_pthread.0.dylib
all: $(LIB)
$(LIB): daruma_pthread.c daruma_pthread.h
	$(CC) $(CFLAGS) $(WARN) -dynamiclib -install_name @rpath/$@ -current_version 0.1.0 -compatibility_version 0.1 daruma_pthread.c -o $@
tests/plugin.dylib: tests/plugin.c $(LIB)
	$(CC) $(CFLAGS) $(WARN) -dynamiclib -install_name @rpath/plugin.dylib $< ./$(LIB) -o $@
tests/check: tests/check.c tests/plugin.dylib $(LIB)
	$(CC) $(CFLAGS) $(WARN) -UNDEBUG $< tests/plugin.dylib ./$(LIB) -Wl,-rpath,@loader_path -Wl,-rpath,@loader_path/.. -o $@
tests/cancel: tests/cancel.c $(LIB)
	$(CC) $(CFLAGS) $(WARN) -UNDEBUG $< ./$(LIB) -Wl,-rpath,@loader_path/.. -o $@
check: tests/check tests/cancel
	./tests/cancel
	./tests/check
install: $(LIB)
	install -d $(DESTDIR)$(PREFIX)/lib $(DESTDIR)$(PREFIX)/include
	install -m 755 $(LIB) $(DESTDIR)$(PREFIX)/lib/
	ln -sf $(LIB) $(DESTDIR)$(PREFIX)/lib/libdaruma_pthread.dylib
	install -m 644 daruma_pthread.h $(DESTDIR)$(PREFIX)/include/
.PHONY: all check install
