/* Independent header and runtime checks for WWW::Curl, ODTS #228, #230.
 * SPDX-License-Identifier: Apache-2.0
 */
#include <curl/curl.h>
#include <curl/multi.h>
#include <dlfcn.h>
#include <inttypes.h>
#include <stdio.h>
#include <string.h>

#define VALUE(v) do { \
    if ((v) < 0) printf("%s=%jd\n", #v, (intmax_t)(v)); \
    else printf("%s=%ju\n", #v, (uintmax_t)(v)); \
} while (0)

int main(void)
{
    Dl_info lib;
    if (curl_global_init(CURL_GLOBAL_DEFAULT) != CURLE_OK) return 1;
    const curl_version_info_data *runtime = curl_version_info(CURLVERSION_NOW);
    if (!runtime || runtime->version_num != LIBCURL_VERSION_NUM ||
        strcmp(runtime->version, LIBCURL_VERSION) ||
        !dladdr((void *)curl_version_info, &lib) ||
        strcmp(lib.dli_fname, "/usr/local/lib/libcurl.4.dylib"))
        return 2;
    fprintf(stderr, "Native C headers %s, runtime %s, library %s\n",
            LIBCURL_VERSION, runtime->version, lib.dli_fname);
    printf("libcurl=%s\n", runtime->version);
    VALUE(CURLE_OK);
    VALUE(CURLE_PEER_FAILED_VERIFICATION);
    VALUE(CURLE_SSL_CACERT);
    VALUE(CURLM_CALL_MULTI_PERFORM);
    VALUE(CURLM_OK);
    VALUE(CURLMOPT_MAXCONNECTS);
    VALUE(CURLMSG_DONE);
    VALUE(CURLSHOPT_SHARE);
    VALUE(CURL_LOCK_DATA_COOKIE);
    VALUE(CURLOPT_URL);
    VALUE(CURLOPT_FILE);
    VALUE(CURLOPT_WRITEHEADER);
    VALUE(CURLOPT_RESOLVE);
    VALUE(CURLOPT_RESUME_FROM_LARGE);
    VALUE(CURLINFO_HTTP_CODE);
    VALUE(CURLINFO_SIZE_DOWNLOAD_T);
    VALUE(CURLINFO_COOKIELIST);
    VALUE(CURL_HTTP_VERSION_2);
    VALUE(CURL_ERROR_SIZE);
    VALUE(CURLAUTH_ONLY);
    VALUE(CURLAUTH_ANY);
    VALUE(CURLPROTO_ALL);
    VALUE(CURL_ZERO_TERMINATED);

    const struct curl_easyoption *o = NULL;
    while ((o = curl_easy_option_next(o)))
        printf("CURLOPT_%s=%d\n", o->name, (int)o->id);
    curl_global_cleanup();
    return 0;
}
