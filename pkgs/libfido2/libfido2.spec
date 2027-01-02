# Daruma — a Nijida Studio project
# Package Epic #542: https://github.com/Nijida-Studio/Daruma-Project/issues/542
# Documentation Item #561: https://github.com/Nijida-Studio/Daruma-Project/issues/561
# SPEC Work #562: https://github.com/Nijida-Studio/Daruma-Project/issues/562
Name: libfido2
Version: 1.17.0
Release: 1
Summary: Native FIDO2 library and security-key tools
License: BSD-2-Clause
URL: https://developers.yubico.com/libfido2/
Source0: https://developers.yubico.com/libfido2/Releases/libfido2-%{version}.tar.gz
# SHA-256 c1012c8871d71b65872fd5ff1a9d6b0838a55683a03e85ba97479ce57129c736
Requires: daruma-skeleton
Requires: libcbor
Requires: drm-openssl
Requires: drm-zlib
BuildRequires: daruma-base-system
BuildRequires: daruma-rpm-config
BuildRequires: drm-cmake
BuildRequires: drm-ninja
BuildRequires: drm-llvm21
BuildRequires: drm-pkgconf
BuildRequires: drm-gzip
BuildRequires: libcbor-devel >= 0.15.2
BuildRequires: drm-openssl-devel
BuildRequires: drm-zlib-devel
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native FIDO2 library using Darwin IOKit and CoreFoundation as the USB HID backend.

%package devel
Summary: FIDO2 development headers and linkage metadata
Requires: %{name} = %{version}-%{release}
Requires: drm-openssl-devel
%description devel
Native headers, shared linker name, pkg-config metadata and API manual pages.

%package static-devel
Summary: Static FIDO2 library
Requires: %{name}-devel = %{version}-%{release}
Requires: libcbor-devel
Requires: drm-openssl-devel
Requires: drm-zlib-devel
%description static-devel
Native static FIDO2 archive and development dependencies needed to link it.
macOS frameworks and transitive shared dependencies remain available.

%package tools
Summary: Native FIDO2 command-line tools
Requires: %{name} = %{version}-%{release}
%description tools
The upstream FIDO2 command-line programs and their manual pages.

%package doc
Summary: FIDO2 upstream documentation
%description doc
Original README, changelog and upstream-generated HTML manual pages.

%package debug
Summary: Native FIDO2 dSYMs
Requires: %{name} = %{version}-%{release}
AutoReqProv: no
%description debug
Matching dynamic-library and optional tool dSYM bundles.

%package debugsrc
Summary: FIDO2 debug sources
Requires: %{name}-debug = %{version}-%{release}
AutoReqProv: no
%description debugsrc
Selected native translation units and corresponding project headers.

%prep
printf '%%s  %%s\n' c1012c8871d71b65872fd5ff1a9d6b0838a55683a03e85ba97479ce57129c736 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
%setup -q

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CFLAGS CPPFLAGS CXXFLAGS LDFLAGS LIBS CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH PKG_CONFIG_PATH PKG_CONFIG_LIBDIR PKG_CONFIG_SYSROOT_DIR DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
export CC=%{_bindir}/clang-21 CXX=%{_bindir}/clang++-21
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export CFLAGS="-g -gdwarf-4 -fdebug-prefix-map=$PWD=%{debug_path}/source"
export CXXFLAGS="$CFLAGS"
export PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
cmake -S . -B native -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_INSTALL_PREFIX=%{_prefix} -DCMAKE_INSTALL_LIBDIR=lib -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_INSTALL_NAME_DIR=%{_libdir} -DCMAKE_MACOSX_RPATH=OFF -DBUILD_TESTS=ON -DBUILD_EXAMPLES=ON -DBUILD_SHARED_LIBS=ON -DBUILD_STATIC_LIBS=ON -DBUILD_TOOLS=ON -DBUILD_MANPAGES=ON -DUSE_HIDAPI=OFF -DUSE_PCSC=OFF -DFUZZ=OFF
cmake --build native --parallel 2

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
DESTDIR="%{buildroot}" cmake --install native
install -d "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
install -m0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
install -m0644 README.adoc NEWS "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
mv "%{buildroot}%{_defaultdocdir}/%{name}/html" "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
rmdir "%{buildroot}%{_defaultdocdir}/%{name}"
# Complete upstream HTML manual tree, 301 files/symlinks, reviewed during preflight.
test "$(find "%{buildroot}%{_defaultdocdir}/packages/%{name}/html" \( -type f -o -type l \) | wc -l | tr -d '[:space:]')" = 301
src="%{buildroot}%{debug_path}/source"
mkdir -p "$src/src/fido" "$src/tools" "$src/openbsd-compat" "%{buildroot}%{debug_path}/symbols"
for lib in "%{buildroot}%{_libdir}/libfido2.1.17.0.dylib" "%{buildroot}%{_bindir}/fido2-assert" "%{buildroot}%{_bindir}/fido2-cred" "%{buildroot}%{_bindir}/fido2-token"; do
 sym="%{buildroot}%{debug_path}/symbols/$(basename "$lib").dSYM"
 /usr/bin/dsymutil "$lib" -o "$sym"
 test "$(/usr/bin/dwarfdump --uuid "$lib" | awk '{print $2}')" = "$(/usr/bin/dwarfdump --uuid "$sym" | awk '{print $2}')"
 /usr/bin/dwarfdump --debug-info "$sym" > "daruma-$(basename "$lib")-debug.log"
 grep -F '%{debug_path}/source' "daruma-$(basename "$lib")-debug.log"
done
for f in aes256 assert authkey bio blob buf cbor compress config cred credman dev ecdh eddsa err es256 es384 hid hid_osx info io iso7816 largeblob log pin random reset rs1 rs256 time touch tpm types u2f util; do
 install -m0644 "src/$f.c" "$src/src/"
done
for f in assert_get assert_verify base64 bio config cred_make cred_verify credman fido2-assert fido2-cred fido2-token largeblob pin token util; do
 install -m0644 "tools/$f.c" "$src/tools/"
done
for f in bsd-asprintf bsd-getpagesize clock_gettime endian_win32 explicit_bzero explicit_bzero_win32 freezero recallocarray strlcat timingsafe_bcmp strlcpy strsep readpassphrase; do
 install -m0644 "openbsd-compat/$f.c" "$src/openbsd-compat/"
done
install -m0644 src/*.h "$src/src/"
install -m0644 src/fido/*.h "$src/src/fido/"
install -m0644 tools/extern.h "$src/tools/"
install -m0644 openbsd-compat/*.h "$src/openbsd-compat/"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
ctest --test-dir native --no-tests=error --output-on-failure
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
lib="%{buildroot}%{_libdir}/libfido2.1.17.0.dylib"
test "$(/usr/bin/lipo -archs "$lib")" = arm64
/usr/bin/otool -D "$lib" | grep -Fx '%{_libdir}/libfido2.1.dylib'
/usr/bin/otool -L "$lib" > daruma-linkage.log
cat daruma-linkage.log
grep -F '%{_libdir}/libcbor.0.15.dylib' daruma-linkage.log
grep -F '%{_libdir}/libcrypto.3.dylib' daruma-linkage.log
grep -F '%{_libdir}/libz.1.dylib' daruma-linkage.log
grep -F '/System/Library/Frameworks/IOKit.framework/' daruma-linkage.log
grep -F '/System/Library/Frameworks/CoreFoundation.framework/' daruma-linkage.log
! grep -E '/opt/homebrew/|/rpm/build/BUILD/' daruma-linkage.log
cat > daruma-consumer.c <<'SRC'
#include <fido.h>
#include <assert.h>
int main(void) {
 fido_init(0);
 fido_dev_t *dev = fido_dev_new();
 assert(dev);
 fido_dev_free(&dev);
 assert(!dev);
 return 0;
}
SRC
%{_bindir}/clang-21 -I"%{buildroot}%{_includedir}" -I%{_includedir} daruma-consumer.c -L"%{buildroot}%{_libdir}" -lfido2 -o daruma-shared
DYLD_LIBRARY_PATH="%{buildroot}%{_libdir}" ./daruma-shared
%{_bindir}/clang-21 -I"%{buildroot}%{_includedir}" -I%{_includedir} daruma-consumer.c "%{buildroot}%{_libdir}/libfido2.a" -L%{_libdir} -lcbor -lcrypto -lz -framework CoreFoundation -framework IOKit -o daruma-static
./daruma-static

%files
%defattr(-,root,wheel,-)
%{_libdir}/libfido2.1.dylib
%{_libdir}/libfido2.1.17.0.dylib
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE

%files devel
%defattr(-,root,wheel,-)
%dir %{_includedir}/fido
%{_includedir}/fido.h
%{_includedir}/fido/bio.h
%{_includedir}/fido/config.h
%{_includedir}/fido/credman.h
%{_includedir}/fido/eddsa.h
%{_includedir}/fido/err.h
%{_includedir}/fido/es256.h
%{_includedir}/fido/es384.h
%{_includedir}/fido/param.h
%{_includedir}/fido/rs256.h
%{_includedir}/fido/types.h
%{_libdir}/libfido2.dylib
%{_libdir}/pkgconfig/libfido2.pc
%{_mandir}/man3/eddsa_pk_free.3.gz
%{_mandir}/man3/eddsa_pk_from_EVP_PKEY.3.gz
%{_mandir}/man3/eddsa_pk_from_ptr.3.gz
%{_mandir}/man3/eddsa_pk_new.3.gz
%{_mandir}/man3/eddsa_pk_to_EVP_PKEY.3.gz
%{_mandir}/man3/es256_pk_free.3.gz
%{_mandir}/man3/es256_pk_from_EC_KEY.3.gz
%{_mandir}/man3/es256_pk_from_EVP_PKEY.3.gz
%{_mandir}/man3/es256_pk_from_ptr.3.gz
%{_mandir}/man3/es256_pk_new.3.gz
%{_mandir}/man3/es256_pk_to_EVP_PKEY.3.gz
%{_mandir}/man3/es384_pk_free.3.gz
%{_mandir}/man3/es384_pk_from_EC_KEY.3.gz
%{_mandir}/man3/es384_pk_from_EVP_PKEY.3.gz
%{_mandir}/man3/es384_pk_from_ptr.3.gz
%{_mandir}/man3/es384_pk_new.3.gz
%{_mandir}/man3/es384_pk_to_EVP_PKEY.3.gz
%{_mandir}/man3/fido_assert_allow_cred.3.gz
%{_mandir}/man3/fido_assert_authdata_len.3.gz
%{_mandir}/man3/fido_assert_authdata_ptr.3.gz
%{_mandir}/man3/fido_assert_authdata_raw_len.3.gz
%{_mandir}/man3/fido_assert_authdata_raw_ptr.3.gz
%{_mandir}/man3/fido_assert_blob_len.3.gz
%{_mandir}/man3/fido_assert_blob_ptr.3.gz
%{_mandir}/man3/fido_assert_clientdata_hash_len.3.gz
%{_mandir}/man3/fido_assert_clientdata_hash_ptr.3.gz
%{_mandir}/man3/fido_assert_count.3.gz
%{_mandir}/man3/fido_assert_empty_allow_list.3.gz
%{_mandir}/man3/fido_assert_flags.3.gz
%{_mandir}/man3/fido_assert_free.3.gz
%{_mandir}/man3/fido_assert_hmac_secret_len.3.gz
%{_mandir}/man3/fido_assert_hmac_secret_ptr.3.gz
%{_mandir}/man3/fido_assert_id_len.3.gz
%{_mandir}/man3/fido_assert_id_ptr.3.gz
%{_mandir}/man3/fido_assert_largeblob_key_len.3.gz
%{_mandir}/man3/fido_assert_largeblob_key_ptr.3.gz
%{_mandir}/man3/fido_assert_new.3.gz
%{_mandir}/man3/fido_assert_rp_id.3.gz
%{_mandir}/man3/fido_assert_set_authdata.3.gz
%{_mandir}/man3/fido_assert_set_authdata_raw.3.gz
%{_mandir}/man3/fido_assert_set_clientdata.3.gz
%{_mandir}/man3/fido_assert_set_clientdata_hash.3.gz
%{_mandir}/man3/fido_assert_set_count.3.gz
%{_mandir}/man3/fido_assert_set_extensions.3.gz
%{_mandir}/man3/fido_assert_set_hmac_salt.3.gz
%{_mandir}/man3/fido_assert_set_hmac_secret.3.gz
%{_mandir}/man3/fido_assert_set_rp.3.gz
%{_mandir}/man3/fido_assert_set_sig.3.gz
%{_mandir}/man3/fido_assert_set_up.3.gz
%{_mandir}/man3/fido_assert_set_uv.3.gz
%{_mandir}/man3/fido_assert_set_winhello_appid.3.gz
%{_mandir}/man3/fido_assert_sig_len.3.gz
%{_mandir}/man3/fido_assert_sig_ptr.3.gz
%{_mandir}/man3/fido_assert_sigcount.3.gz
%{_mandir}/man3/fido_assert_user_display_name.3.gz
%{_mandir}/man3/fido_assert_user_icon.3.gz
%{_mandir}/man3/fido_assert_user_id_len.3.gz
%{_mandir}/man3/fido_assert_user_id_ptr.3.gz
%{_mandir}/man3/fido_assert_user_name.3.gz
%{_mandir}/man3/fido_assert_verify.3.gz
%{_mandir}/man3/fido_bio_dev_enroll_begin.3.gz
%{_mandir}/man3/fido_bio_dev_enroll_cancel.3.gz
%{_mandir}/man3/fido_bio_dev_enroll_continue.3.gz
%{_mandir}/man3/fido_bio_dev_enroll_remove.3.gz
%{_mandir}/man3/fido_bio_dev_get_info.3.gz
%{_mandir}/man3/fido_bio_dev_get_template_array.3.gz
%{_mandir}/man3/fido_bio_dev_set_template_name.3.gz
%{_mandir}/man3/fido_bio_enroll_free.3.gz
%{_mandir}/man3/fido_bio_enroll_last_status.3.gz
%{_mandir}/man3/fido_bio_enroll_new.3.gz
%{_mandir}/man3/fido_bio_enroll_remaining_samples.3.gz
%{_mandir}/man3/fido_bio_info_free.3.gz
%{_mandir}/man3/fido_bio_info_max_samples.3.gz
%{_mandir}/man3/fido_bio_info_new.3.gz
%{_mandir}/man3/fido_bio_info_type.3.gz
%{_mandir}/man3/fido_bio_template.3.gz
%{_mandir}/man3/fido_bio_template_array_count.3.gz
%{_mandir}/man3/fido_bio_template_array_free.3.gz
%{_mandir}/man3/fido_bio_template_array_new.3.gz
%{_mandir}/man3/fido_bio_template_free.3.gz
%{_mandir}/man3/fido_bio_template_id_len.3.gz
%{_mandir}/man3/fido_bio_template_id_ptr.3.gz
%{_mandir}/man3/fido_bio_template_name.3.gz
%{_mandir}/man3/fido_bio_template_new.3.gz
%{_mandir}/man3/fido_bio_template_set_id.3.gz
%{_mandir}/man3/fido_bio_template_set_name.3.gz
%{_mandir}/man3/fido_cbor_info_aaguid_len.3.gz
%{_mandir}/man3/fido_cbor_info_aaguid_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_algorithm_cose.3.gz
%{_mandir}/man3/fido_cbor_info_algorithm_count.3.gz
%{_mandir}/man3/fido_cbor_info_algorithm_type.3.gz
%{_mandir}/man3/fido_cbor_info_attfmts_len.3.gz
%{_mandir}/man3/fido_cbor_info_attfmts_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_certs_len.3.gz
%{_mandir}/man3/fido_cbor_info_certs_name_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_certs_value_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_cfgcmds_len.3.gz
%{_mandir}/man3/fido_cbor_info_cfgcmds_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_decrypt.3.gz
%{_mandir}/man3/fido_cbor_info_encid_len.3.gz
%{_mandir}/man3/fido_cbor_info_encid_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_encstate_len.3.gz
%{_mandir}/man3/fido_cbor_info_encstate_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_extensions_len.3.gz
%{_mandir}/man3/fido_cbor_info_extensions_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_free.3.gz
%{_mandir}/man3/fido_cbor_info_fwversion.3.gz
%{_mandir}/man3/fido_cbor_info_id_len.3.gz
%{_mandir}/man3/fido_cbor_info_id_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_long_touch_reset.3.gz
%{_mandir}/man3/fido_cbor_info_maxcredbloblen.3.gz
%{_mandir}/man3/fido_cbor_info_maxcredcntlst.3.gz
%{_mandir}/man3/fido_cbor_info_maxcredidlen.3.gz
%{_mandir}/man3/fido_cbor_info_maxlargeblob.3.gz
%{_mandir}/man3/fido_cbor_info_maxmsgsiz.3.gz
%{_mandir}/man3/fido_cbor_info_maxpinlen.3.gz
%{_mandir}/man3/fido_cbor_info_maxrpid_minpinlen.3.gz
%{_mandir}/man3/fido_cbor_info_minpinlen.3.gz
%{_mandir}/man3/fido_cbor_info_new.3.gz
%{_mandir}/man3/fido_cbor_info_new_pin_required.3.gz
%{_mandir}/man3/fido_cbor_info_options_len.3.gz
%{_mandir}/man3/fido_cbor_info_options_name_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_options_value_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_pin_policy.3.gz
%{_mandir}/man3/fido_cbor_info_pin_policy_url_len.3.gz
%{_mandir}/man3/fido_cbor_info_pin_policy_url_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_protocols_len.3.gz
%{_mandir}/man3/fido_cbor_info_protocols_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_reset_transports_len.3.gz
%{_mandir}/man3/fido_cbor_info_reset_transports_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_rk_remaining.3.gz
%{_mandir}/man3/fido_cbor_info_state_len.3.gz
%{_mandir}/man3/fido_cbor_info_state_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_transports_len.3.gz
%{_mandir}/man3/fido_cbor_info_transports_ptr.3.gz
%{_mandir}/man3/fido_cbor_info_uv_attempts.3.gz
%{_mandir}/man3/fido_cbor_info_uv_count_since_pin.3.gz
%{_mandir}/man3/fido_cbor_info_uv_modality.3.gz
%{_mandir}/man3/fido_cbor_info_versions_len.3.gz
%{_mandir}/man3/fido_cbor_info_versions_ptr.3.gz
%{_mandir}/man3/fido_cred_aaguid_len.3.gz
%{_mandir}/man3/fido_cred_aaguid_ptr.3.gz
%{_mandir}/man3/fido_cred_attstmt_len.3.gz
%{_mandir}/man3/fido_cred_attstmt_ptr.3.gz
%{_mandir}/man3/fido_cred_authdata_len.3.gz
%{_mandir}/man3/fido_cred_authdata_ptr.3.gz
%{_mandir}/man3/fido_cred_authdata_raw_len.3.gz
%{_mandir}/man3/fido_cred_authdata_raw_ptr.3.gz
%{_mandir}/man3/fido_cred_clientdata_hash_len.3.gz
%{_mandir}/man3/fido_cred_clientdata_hash_ptr.3.gz
%{_mandir}/man3/fido_cred_display_name.3.gz
%{_mandir}/man3/fido_cred_empty_exclude_list.3.gz
%{_mandir}/man3/fido_cred_entattest.3.gz
%{_mandir}/man3/fido_cred_exclude.3.gz
%{_mandir}/man3/fido_cred_flags.3.gz
%{_mandir}/man3/fido_cred_fmt.3.gz
%{_mandir}/man3/fido_cred_free.3.gz
%{_mandir}/man3/fido_cred_hmac_secret_len.3.gz
%{_mandir}/man3/fido_cred_hmac_secret_ptr.3.gz
%{_mandir}/man3/fido_cred_id_len.3.gz
%{_mandir}/man3/fido_cred_id_ptr.3.gz
%{_mandir}/man3/fido_cred_largeblob_key_len.3.gz
%{_mandir}/man3/fido_cred_largeblob_key_ptr.3.gz
%{_mandir}/man3/fido_cred_new.3.gz
%{_mandir}/man3/fido_cred_payment.3.gz
%{_mandir}/man3/fido_cred_pin_minlen.3.gz
%{_mandir}/man3/fido_cred_prot.3.gz
%{_mandir}/man3/fido_cred_pubkey_len.3.gz
%{_mandir}/man3/fido_cred_pubkey_ptr.3.gz
%{_mandir}/man3/fido_cred_rp_id.3.gz
%{_mandir}/man3/fido_cred_rp_name.3.gz
%{_mandir}/man3/fido_cred_set_attobj.3.gz
%{_mandir}/man3/fido_cred_set_attstmt.3.gz
%{_mandir}/man3/fido_cred_set_authdata.3.gz
%{_mandir}/man3/fido_cred_set_authdata_raw.3.gz
%{_mandir}/man3/fido_cred_set_blob.3.gz
%{_mandir}/man3/fido_cred_set_clientdata.3.gz
%{_mandir}/man3/fido_cred_set_clientdata_hash.3.gz
%{_mandir}/man3/fido_cred_set_entattest.3.gz
%{_mandir}/man3/fido_cred_set_extensions.3.gz
%{_mandir}/man3/fido_cred_set_fmt.3.gz
%{_mandir}/man3/fido_cred_set_hmac_salt.3.gz
%{_mandir}/man3/fido_cred_set_hmac_secret.3.gz
%{_mandir}/man3/fido_cred_set_id.3.gz
%{_mandir}/man3/fido_cred_set_pin_minlen.3.gz
%{_mandir}/man3/fido_cred_set_prot.3.gz
%{_mandir}/man3/fido_cred_set_rk.3.gz
%{_mandir}/man3/fido_cred_set_rp.3.gz
%{_mandir}/man3/fido_cred_set_sig.3.gz
%{_mandir}/man3/fido_cred_set_type.3.gz
%{_mandir}/man3/fido_cred_set_user.3.gz
%{_mandir}/man3/fido_cred_set_uv.3.gz
%{_mandir}/man3/fido_cred_set_x509.3.gz
%{_mandir}/man3/fido_cred_sig_len.3.gz
%{_mandir}/man3/fido_cred_sig_ptr.3.gz
%{_mandir}/man3/fido_cred_sigcount.3.gz
%{_mandir}/man3/fido_cred_type.3.gz
%{_mandir}/man3/fido_cred_user_id_len.3.gz
%{_mandir}/man3/fido_cred_user_id_ptr.3.gz
%{_mandir}/man3/fido_cred_user_name.3.gz
%{_mandir}/man3/fido_cred_verify.3.gz
%{_mandir}/man3/fido_cred_verify_self.3.gz
%{_mandir}/man3/fido_cred_x5c_len.3.gz
%{_mandir}/man3/fido_cred_x5c_list_count.3.gz
%{_mandir}/man3/fido_cred_x5c_list_len.3.gz
%{_mandir}/man3/fido_cred_x5c_list_ptr.3.gz
%{_mandir}/man3/fido_cred_x5c_ptr.3.gz
%{_mandir}/man3/fido_credman_del_dev_rk.3.gz
%{_mandir}/man3/fido_credman_get_dev_metadata.3.gz
%{_mandir}/man3/fido_credman_get_dev_rk.3.gz
%{_mandir}/man3/fido_credman_get_dev_rp.3.gz
%{_mandir}/man3/fido_credman_metadata_free.3.gz
%{_mandir}/man3/fido_credman_metadata_new.3.gz
%{_mandir}/man3/fido_credman_rk.3.gz
%{_mandir}/man3/fido_credman_rk_count.3.gz
%{_mandir}/man3/fido_credman_rk_existing.3.gz
%{_mandir}/man3/fido_credman_rk_free.3.gz
%{_mandir}/man3/fido_credman_rk_new.3.gz
%{_mandir}/man3/fido_credman_rk_remaining.3.gz
%{_mandir}/man3/fido_credman_rp_count.3.gz
%{_mandir}/man3/fido_credman_rp_free.3.gz
%{_mandir}/man3/fido_credman_rp_id.3.gz
%{_mandir}/man3/fido_credman_rp_id_hash_len.3.gz
%{_mandir}/man3/fido_credman_rp_id_hash_ptr.3.gz
%{_mandir}/man3/fido_credman_rp_name.3.gz
%{_mandir}/man3/fido_credman_rp_new.3.gz
%{_mandir}/man3/fido_credman_set_dev_rk.3.gz
%{_mandir}/man3/fido_dev_build.3.gz
%{_mandir}/man3/fido_dev_cancel.3.gz
%{_mandir}/man3/fido_dev_close.3.gz
%{_mandir}/man3/fido_dev_enable_entattest.3.gz
%{_mandir}/man3/fido_dev_flags.3.gz
%{_mandir}/man3/fido_dev_force_fido2.3.gz
%{_mandir}/man3/fido_dev_force_pin_change.3.gz
%{_mandir}/man3/fido_dev_force_u2f.3.gz
%{_mandir}/man3/fido_dev_free.3.gz
%{_mandir}/man3/fido_dev_get_assert.3.gz
%{_mandir}/man3/fido_dev_get_cbor_info.3.gz
%{_mandir}/man3/fido_dev_get_puat.3.gz
%{_mandir}/man3/fido_dev_get_retry_count.3.gz
%{_mandir}/man3/fido_dev_get_touch_begin.3.gz
%{_mandir}/man3/fido_dev_get_touch_status.3.gz
%{_mandir}/man3/fido_dev_get_uv_retry_count.3.gz
%{_mandir}/man3/fido_dev_has_pin.3.gz
%{_mandir}/man3/fido_dev_has_uv.3.gz
%{_mandir}/man3/fido_dev_info_free.3.gz
%{_mandir}/man3/fido_dev_info_manifest.3.gz
%{_mandir}/man3/fido_dev_info_manufacturer_string.3.gz
%{_mandir}/man3/fido_dev_info_new.3.gz
%{_mandir}/man3/fido_dev_info_path.3.gz
%{_mandir}/man3/fido_dev_info_product.3.gz
%{_mandir}/man3/fido_dev_info_product_string.3.gz
%{_mandir}/man3/fido_dev_info_ptr.3.gz
%{_mandir}/man3/fido_dev_info_set.3.gz
%{_mandir}/man3/fido_dev_info_vendor.3.gz
%{_mandir}/man3/fido_dev_io_handle.3.gz
%{_mandir}/man3/fido_dev_is_fido2.3.gz
%{_mandir}/man3/fido_dev_is_winhello.3.gz
%{_mandir}/man3/fido_dev_largeblob_get.3.gz
%{_mandir}/man3/fido_dev_largeblob_get_array.3.gz
%{_mandir}/man3/fido_dev_largeblob_remove.3.gz
%{_mandir}/man3/fido_dev_largeblob_set.3.gz
%{_mandir}/man3/fido_dev_largeblob_set_array.3.gz
%{_mandir}/man3/fido_dev_major.3.gz
%{_mandir}/man3/fido_dev_make_cred.3.gz
%{_mandir}/man3/fido_dev_minor.3.gz
%{_mandir}/man3/fido_dev_new.3.gz
%{_mandir}/man3/fido_dev_new_with_info.3.gz
%{_mandir}/man3/fido_dev_open.3.gz
%{_mandir}/man3/fido_dev_open_with_info.3.gz
%{_mandir}/man3/fido_dev_protocol.3.gz
%{_mandir}/man3/fido_dev_puat_len.3.gz
%{_mandir}/man3/fido_dev_puat_ptr.3.gz
%{_mandir}/man3/fido_dev_reset.3.gz
%{_mandir}/man3/fido_dev_set_io_functions.3.gz
%{_mandir}/man3/fido_dev_set_pin.3.gz
%{_mandir}/man3/fido_dev_set_pin_minlen.3.gz
%{_mandir}/man3/fido_dev_set_pin_minlen_rpid.3.gz
%{_mandir}/man3/fido_dev_set_puat.3.gz
%{_mandir}/man3/fido_dev_set_sigmask.3.gz
%{_mandir}/man3/fido_dev_set_timeout.3.gz
%{_mandir}/man3/fido_dev_set_transport_functions.3.gz
%{_mandir}/man3/fido_dev_supports_cred_prot.3.gz
%{_mandir}/man3/fido_dev_supports_credman.3.gz
%{_mandir}/man3/fido_dev_supports_permissions.3.gz
%{_mandir}/man3/fido_dev_supports_pin.3.gz
%{_mandir}/man3/fido_dev_supports_uv.3.gz
%{_mandir}/man3/fido_dev_toggle_always_uv.3.gz
%{_mandir}/man3/fido_init.3.gz
%{_mandir}/man3/fido_set_log_handler.3.gz
%{_mandir}/man3/fido_strerr.3.gz
%{_mandir}/man3/rs256_pk_free.3.gz
%{_mandir}/man3/rs256_pk_from_EVP_PKEY.3.gz
%{_mandir}/man3/rs256_pk_from_RSA.3.gz
%{_mandir}/man3/rs256_pk_from_ptr.3.gz
%{_mandir}/man3/rs256_pk_new.3.gz
%{_mandir}/man3/rs256_pk_to_EVP_PKEY.3.gz

%files static-devel
%defattr(-,root,wheel,-)
%{_libdir}/libfido2.a

%files tools
%defattr(-,root,wheel,-)
%{_bindir}/fido2-assert
%{_bindir}/fido2-cred
%{_bindir}/fido2-token
%{_mandir}/man1/fido2-assert.1.gz
%{_mandir}/man1/fido2-cred.1.gz
%{_mandir}/man1/fido2-token.1.gz

%files doc
%defattr(-,root,wheel,-)
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.adoc
%doc %{_defaultdocdir}/packages/%{name}/NEWS
%{_defaultdocdir}/packages/%{name}/html/

%files debug
%defattr(-,root,wheel,-)
%dir %{debug_path}
%{debug_path}/symbols/

%files debugsrc
%defattr(-,root,wheel,-)
%{debug_path}/source/
