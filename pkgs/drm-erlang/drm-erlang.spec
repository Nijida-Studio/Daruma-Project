# Daruma — a Nijida Studio project
# ODTS Task: #167 https://github.com/Nijida-Studio/Daruma-Project/issues/167
Name:           drm-erlang
Version:        29.2.1
Release:        1
Summary:        Native Erlang/OTP runtime, compiler and standard applications
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND MIT
URL:            https://www.erlang.org/
Source0:        https://github.com/erlang/otp/releases/download/OTP-%{version}/otp_src_%{version}.tar.gz
Source1:        https://github.com/erlang/otp/releases/download/OTP-%{version}/otp_src_%{version}.tar.gz.sigstore
Patch0:         otp-29.2.1-daruma-smoke-cpu-group.patch
# UB: the smoke spec selected direct cases requiring the existing opt group initialization.
# Select the complete original group; preserves both assertions and adds cases.
# Official release SHA256.txt and release metadata verified; signed SPDX attestation verified against erlang/otp.
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-llvm21 >= 21.1.8
BuildRequires:  drm-make
BuildRequires:  drm-perl
BuildRequires:  drm-pkgconf
BuildRequires:  drm-ncurses-devel
BuildRequires:  drm-openssl-devel
BuildRequires:  drm-flex-devel
BuildRequires:  drm-zlib-devel
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       daruma-skeleton
Requires:       drm-ncurses
Requires:       drm-openssl
Requires:       drm-flex
Requires:       drm-zlib
Provides:       erlang = %{version}-%{release}
%global app /opt/daruma.opt/erlang
%global debug_path %{_usrsrc}/debug/%{name}-%{version}-%{release}

%description
Native Erlang/OTP for Apple Silicon Daruma, including ERTS/BEAM, erl,
erlc, the standard applications, crypto/SSL/SSH and development tools.
The Java interface, wx GUI and ODBC integration are omitted until the
corresponding native optional providers exist.

%package debug
Summary:        Matching native Erlang/OTP debug symbols and sources
Requires:       %{name} = %{version}-%{release}
AutoReqProv:    no
%description debug
Native Mach-O dSYM bundles and matching C/C++ sources.

%prep
export LC_ALL=C.UTF-8
printf '%%s  %%s\n' f0e009b4279f0ec8c1071b470e83203ffe510ba48ac978f1f5ab394552b72491 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 2cd9a39647c7207ccba0ff1be9fdfc994813f78c12b33ef8895cbbbabc04c50b '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 3808219e8f680ea1a0caa71fd28902a23f3134dcfb8fd93f9c93b40cc7ab6af2 '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
%setup -q -n otp_src_%{version}
%patch -P 0 -p1

%build
export PATH="%{_bindir}:/opt/daruma.opt/llvm21/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH ERL_ROOTDIR ERL_LIBS ERL_FLAGS ERL_AFLAGS ERL_ZFLAGS
export CC=/opt/daruma.opt/llvm21/bin/clang CXX=/opt/daruma.opt/llvm21/bin/clang++
export SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG=%{_bindir}/pkg-config PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export ERL_TOP="$(pwd -P)"
export CPPFLAGS="-I%{_includedir}"
export CFLAGS="-O2 -g -gdwarf-4 -fdebug-prefix-map=$ERL_TOP=%{debug_path}/source -arch arm64 -isysroot $SDKROOT"
export CXXFLAGS="$CFLAGS"
export LDFLAGS="-arch arm64 -L%{_libdir} -isysroot $SDKROOT"
export HOME="$ERL_TOP/../daruma-erlang-home"
mkdir -p "$HOME"
./configure --prefix="%{app}" --with-ssl="%{_prefix}" --with-termcap --disable-builtin-zlib --without-javac --without-wx --without-odbc --enable-jit
%{__make} -j4

%install
export PATH="%{_bindir}:/opt/daruma.opt/llvm21/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export ERL_TOP="$(pwd -P)"
%{__make} -j1 install DESTDIR="%{buildroot}"
root="%{buildroot}%{app}"
/usr/bin/install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{debug_path}/symbols" "%{buildroot}%{debug_path}/source"
for tool in erl erlc epmd run_erl to_erl dialyzer typer escript ct_run; do
  test -x "$root/bin/$tool"
  ln -s "%{app}/bin/$tool" "%{buildroot}%{_bindir}/$tool"
done
/usr/bin/install -m 0644 LICENSE.txt "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.txt"
/bin/cp -R LICENSES "%{buildroot}%{_defaultlicensedir}/%{name}/"
# ERTS contains duplicate public executables and nested native NIFs. Preserve
# the relative symbol paths rather than collapsing same-named Mach-O files.
find "$root" -type f > .daruma-erlang-installed-files
count=0
while IFS= read -r f; do
  case "$(/usr/bin/file -b "$f")" in
    Mach-O*) ;;
    *) continue ;;
  esac
  test "$(/usr/bin/lipo -archs "$f")" = arm64
  if /usr/bin/otool -L "$f" | sed '1d' | grep -Eq '/opt/homebrew/|/rpm/build/'; then exit 1; fi
  rel=${f#"$root/"}
  bundle="%{buildroot}%{debug_path}/symbols/$rel.dSYM"
  mkdir -p "${bundle%/*}"
  /usr/bin/dsymutil "$f" -o "$bundle"
  uuid=$(/usr/bin/dwarfdump --uuid "$f" | awk '{print $2}')
  test -n "$uuid"
  test "$uuid" = "$(/usr/bin/dwarfdump --uuid "$bundle" | awk '{print $2}')"
  count=$((count+1))
done < .daruma-erlang-installed-files
test "$count" -gt 0
printf 'Native Mach-O files checked: %%s\n' "$count"
find . -type f \( -name '*.c' -o -name '*.h' -o -name '*.cc' -o -name '*.cpp' -o -name '*.hpp' -o -name '*.S' -o -name '*.inc' -o -name '*.inl' \) -print > .daruma-erlang-sources
/usr/local/bin/bsdtar -cf .daruma-erlang-sources.tar -T .daruma-erlang-sources
/usr/local/bin/bsdtar -xf .daruma-erlang-sources.tar -C "%{buildroot}%{debug_path}/source"

%check
export PATH="%{_bindir}:/opt/daruma.opt/llvm21/bin:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export ERL_TOP="$(pwd -P)"
export HOME="$ERL_TOP/../daruma-erlang-home"
unset ERL_LIBS ERL_FLAGS ERL_AFLAGS ERL_ZFLAGS ERL_ROOTDIR CPATH C_INCLUDE_PATH CPLUS_INCLUDE_PATH LIBRARY_PATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH CFLAGS CXXFLAGS CPPFLAGS LDFLAGS LIBS
export CC=/opt/daruma.opt/llvm21/bin/clang CXX=/opt/daruma.opt/llvm21/bin/clang++ SDKROOT="$(/usr/bin/xcrun --show-sdk-path)"
export PKG_CONFIG=%{_bindir}/pkg-config PKG_CONFIG_LIBDIR="%{_libdir}/pkgconfig:%{_datadir}/pkgconfig"
export CPPFLAGS="-I%{_includedir}" LDFLAGS="-L%{_libdir}"
stage="%{buildroot}%{app}/lib/erlang"
test "$(cat "$stage/releases/29/OTP_VERSION")" = "%{version}"
# Check the actual staged VM and compiler using the normal relocatable Erlang root.
export ERL_ROOTDIR="$stage"
"$stage/bin/erl" -noshell -eval '29 = list_to_integer(erlang:system_info(otp_release)), true = erlang:is_integer(1), true = is_list(code:lib_dir(stdlib)), true = is_list(code:lib_dir(compiler)), {ok,_}=application:ensure_all_started(ssl), io:format("Native OTP core OK~n"), halt(0).'
mkdir -p ../daruma-erlang-smoke
printf '%s\n' '-module(daruma_smoke).' '-export([answer/0]).' 'answer() -> 6 * 7.' > ../daruma-erlang-smoke/daruma_smoke.erl
"$stage/bin/erlc" -o ../daruma-erlang-smoke ../daruma-erlang-smoke/daruma_smoke.erl
"$stage/bin/erl" -noshell -pa ../daruma-erlang-smoke -eval '42 = daruma_smoke:answer(), halt(0).'
unset ERL_ROOTDIR
# Official upstream smoke category with the actual staged VM to avoid test-only
# wx modules in the build tree. CPU smoke selection expands to original opt group.
%{__make} -j4 release_tests
export PATH="$stage/bin:$PATH"
(cd release/tests/test_server; "$stage/bin/erl" -noshell -s ts install -s ts smoke_test batch -s init stop)
test -s release/tests/test_server/index.html
find release/tests/test_server -name suite.log -type f -print > .daruma-erlang-testlogs
test -s .daruma-erlang-testlogs
while IFS= read -r f; do
  awk '/^=successful[[:space:]]/ {s=$2; ps=1} /^=failed[[:space:]]/ {f=$2; pf=1} /^=user_skipped[[:space:]]/ {u=$2} /^=auto_skipped[[:space:]]/ {a=$2} END {if(!ps || !pf) exit 1; print "OTP suite", FILENAME, "passed",s,"failed",f,"user-skipped",u+0,"auto-skipped",a+0; if(f!=0) exit 1}' "$f"
done < .daruma-erlang-testlogs

%files
%defattr(-,root,wheel,-)
%{app}
%{_bindir}/erl
%{_bindir}/erlc
%{_bindir}/epmd
%{_bindir}/run_erl
%{_bindir}/to_erl
%{_bindir}/dialyzer
%{_bindir}/typer
%{_bindir}/escript
%{_bindir}/ct_run
%license %{_defaultlicensedir}/%{name}

%files debug
%defattr(-,root,wheel,-)
%{debug_path}
