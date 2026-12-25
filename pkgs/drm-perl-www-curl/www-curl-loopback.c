/* Local test origin for the WWW::Curl 4.17 HTTP and TLS cases, ODTS #229.
 * SPDX-License-Identifier: Apache-2.0
 *
 * Accept HTTP proxy request syntax, but never forward traffic or resolve
 * names. CONNECT switches this same socket to TLS with a test certificate.
 * Standard input is a lifetime pipe from the test driver.
 */
#include <arpa/inet.h>
#include <errno.h>
#include <poll.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <unistd.h>
#include <openssl/err.h>
#include <openssl/ssl.h>

static SSL_CTX *context(const char *cert, const char *key)
{
    SSL_CTX *ctx = SSL_CTX_new(TLS_server_method());
    if (!ctx || SSL_CTX_use_certificate_file(ctx, cert, SSL_FILETYPE_PEM) != 1
        || SSL_CTX_use_PrivateKey_file(ctx, key, SSL_FILETYPE_PEM) != 1
        || SSL_CTX_check_private_key(ctx) != 1) {
        ERR_print_errors_fp(stderr);
        exit(1);
    }
    return ctx;
}

/* The suite sends a single, small request per connection. */
static int headers(int fd, SSL *ssl, char *buf, size_t cap)
{
    size_t used = 0;
    while (used < cap - 1) {
        int n = ssl ? SSL_read(ssl, buf + used, (int)(cap - 1 - used))
                    : (int)read(fd, buf + used, cap - 1 - used);
        if (n <= 0) return 0;
        used += (size_t)n;
        buf[used] = 0;
        if (strstr(buf, "\r\n\r\n")) return 1;
    }
    return 0;
}

static int respond(int fd, SSL *ssl, const char *p)
{
    size_t left = strlen(p);
    while (left) {
        int n = ssl ? SSL_write(ssl, p, (int)left) : (int)write(fd, p, left);
        if (n <= 0) return 0;
        left -= (size_t)n;
        p += n;
    }
    return 1;
}

static int serve(int fd, SSL_CTX *trusted, SSL_CTX *untrusted)
{
    static const char response[] =
        "HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\n"
        "Set-Cookie: fixture=ok; Path=/\r\n"
        "Content-Length: 13\r\nConnection: close\r\n\r\nDaruma curl!\n";
    char buf[16384], target[256];
    if (!headers(fd, NULL, buf, sizeof buf)) return 0;
    if (!strncmp(buf, "GET ", 4)) {
        if (sscanf(buf, "GET %255s", target) != 1) return 0;
        printf("GET %s\n", target);
        return respond(fd, NULL, response);
    }
    if (sscanf(buf, "CONNECT %255s", target) != 1) return 0;
    int bad = !strcmp(target, "www.rapidssl.com:443")
              || !strcmp(target, "127.0.0.3:1");
    if (!respond(fd, NULL, "HTTP/1.1 200 Connection established\r\n\r\n"))
        return 0;
    ERR_clear_error();
    SSL *ssl = SSL_new(bad ? untrusted : trusted);
    if (!ssl || !SSL_set_fd(ssl, fd)) {
        SSL_free(ssl);
        return 0;
    }
    /* A rejected certificate can fail the handshake or close the TLS
     * session before HTTP, depending on the client verification stage. */
    int request = SSL_accept(ssl) == 1 && headers(fd, ssl, buf, sizeof buf);
    int ok = 1;
    if (request) {
        ok = !strncmp(buf, "GET / HTTP/", 11) && respond(fd, ssl, response);
        SSL_shutdown(ssl);
    }
    printf("TLS %s %s\n", target, request ? "GET" : "no-HTTP");
    SSL_free(ssl);
    return ok;
}

int main(int argc, char **argv)
{
    if (argc != 5) return 2;
    signal(SIGPIPE, SIG_IGN);
    SSL_CTX *good = context(argv[1], argv[2]);
    SSL_CTX *bad = context(argv[3], argv[4]);
    int listener = socket(AF_INET, SOCK_STREAM, 0);
    struct sockaddr_in addr = {0};
    addr.sin_family = AF_INET;
    addr.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    socklen_t len = sizeof addr;
    if (listener < 0 || bind(listener, (struct sockaddr *)&addr, len)
        || listen(listener, 16) || getsockname(listener, (struct sockaddr *)&addr, &len)) {
        perror("local test listener");
        return 1;
    }
    printf("%u\n", (unsigned)ntohs(addr.sin_port));
    fflush(stdout);
    struct pollfd fds[] = {{STDIN_FILENO, POLLIN, 0}, {listener, POLLIN, 0}};
    for (;;) {
        int rc = poll(fds, 2, 120000);
        if (rc < 0 && errno == EINTR) continue;
        if (rc <= 0) return 1;
        if (fds[0].revents) break;
        if (!(fds[1].revents & POLLIN)) return 1;
        int fd = accept(listener, NULL, NULL);
        if (fd < 0) return 1;
        alarm(20);
        int ok = serve(fd, good, bad);
        close(fd);
        alarm(0);
        if (!ok) {
            ERR_print_errors_fp(stderr);
            return 1;
        }
    }
    close(listener);
    SSL_CTX_free(good);
    SSL_CTX_free(bad);
    return 0;
}
