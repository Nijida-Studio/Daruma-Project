# SPEC file for drm-temurin
# Daruma — a Nijida Studio project
# SPDX-License-Identifier: Apache-2.0
# ODTS Task: #176 https://github.com/Nijida-Studio/Daruma-Project/issues/176
# Intentional user-approved FP exception: preserve certified upstream
# binaries and their original signs; upstream runtime bugs remain UB.
%global temurin_build 2
%global temurin_archive OpenJDK25U-jdk_aarch64_mac_hotspot_%{version}_%{temurin_build}.tar.gz
%global temurin_sources OpenJDK25U-jdk-sources_%{version}_%{temurin_build}.tar.gz
%global temurin_sbom OpenJDK25U-sbom_aarch64_mac_hotspot_%{version}_%{temurin_build}.json
%global archive_root jdk-%{version}+%{temurin_build}
%global app /opt/daruma.opt/temurin25
%global jhome %{app}/Contents/Home
%global daruma_python /opt/daruma.opt/python/bin/python3
%global release_url https://github.com/adoptium/temurin25-binaries/releases/download/jdk-%{version}%%2B%{temurin_build}
%global __os_install_post %{nil}
%global debug_package %{nil}
%global _build_id_links none

Name:           drm-temurin
Version:        25.0.5.1
Release:        1
ExclusiveArch:  aarch64
Summary:        Official Eclipse Temurin 25 LTS Java Development Kit
License:        GPL-2.0-only WITH Classpath-exception-2.0 AND LicenseRef-Temurin-Bundled-Libraries
URL:            https://adoptium.net/temurin/
Source0:        %{release_url}/%{temurin_archive}
Source1:        %{release_url}/%{temurin_archive}.sha256.txt
Source2:        %{release_url}/%{temurin_archive}.sig
Source3:        adoptium-signing-key.asc
# Independent pre-incident immutable reference: Google R8 commit
# 4cdbfd3ff047c836e7ffe8c756c49ce42c79cc70, committed 2026-12-10.
Source4:        temurin-versions-r8-4cdbfd3f.json
# Corresponding signed official source and the pinned build script revision.
Source5:        %{release_url}/%{temurin_sources}
Source6:        %{release_url}/%{temurin_sources}.sha256.txt
Source7:        %{release_url}/%{temurin_sources}.sig
Source8:        https://codeload.github.com/adoptium/temurin-build/tar.gz/8d9fd6fa96e5066571a13823b07c2934e5958d8b#/temurin-build-8d9fd6fa96e5066571a13823b07c2934e5958d8b.tar.gz
Source9:        %{release_url}/%{temurin_sbom}
Source10:       %{release_url}/%{temurin_sbom}.sig
Source11:       %{release_url}/OpenJDK25U-sbom_aarch64_mac_hotspot_%{version}_%{temurin_build}-metadata.json
Source99:       daruma-temurin-audit.py
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.9
BuildRequires:  %{__tar}
BuildRequires:  %{__gzip}
Requires:       daruma-skeleton
Requires:       daruma-base-system
AutoReqProv:    no
Provides:       java = %{version}-%{release}
Provides:       javac = %{version}-%{release}
Provides:       java-devel = %{version}-%{release}

%description
Unmodified upstream Eclipse Temurin 25.0.5.1+2 LTS ARM64 macOS HotSpot JDK.
The full native bundle, including modules, native binaries, developer tools,
configuration, signed resources, legal notices, and upstream trust store,
is copied byte for byte. Daruma supplies only package paths and executable
symlinks. No strip, re-signing, or modification of upstream content is performed.
The official JDK is independently certified by its publisher; Daruma does not
claim a separate certification. The Java home is %{jhome}.

%prep
# The official binary, corresponding source and SBOM detached signatures
# were verified separately before any Java execution with official full
# fingerprint 3B04D753C9050D9A5D343F39843C48A565F8F04B, using a private keyring.
# Pin all authenticated inputs for offline rebuilds. No dependency on an
# untracked host-only OpenPGP implementation is needed during this replay.
printf '%%s  %%s\n' 248353ea41be39d5d2c1c67c7ce0ae4d1668966aacd0c5308464bc1be42f677b '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 53215aa5e19ec899aa8ef38d3644b572e2bef1b172a919bcdfe852816dbc8e0e '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' a0207721fac1441df0f4a7fc959b72fc942934b03b9e7d749ff6c4111b94e32a '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 466784df8a3cf06ce898ee6493140167db56a647edbad110b1f0566fd3555e46 '%{SOURCE3}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 9f556057bf0e05cb98763922216e561b9c7e5bbde990811a984bdf321cab1929 '%{SOURCE4}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 3fb4af3a690f6c0f47462f3f813a8f09dc4a237f0c6ab462a764f15bc15313a7 '%{SOURCE5}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 455597cc53328701d3d9cffed26eab512f4a02d9039f563d33dbf70d1adc3cb3 '%{SOURCE6}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 4ba059d266593498a546518ca1cbbb060ffa45213c9434f89fce634477439b80 '%{SOURCE7}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 0c9489a96b3c58c463327af7b33c147f2855da79a032ccad7aca2b9f377e5eea '%{SOURCE8}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 366d0e666f35d91e6510f26858caeaf6b492b97cbaf8856b2ce0246b749110ef '%{SOURCE9}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 11e4961dd0dbd726e6056766ec3ece46326e4eceea642966f404808e9bebd370 '%{SOURCE10}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 47f866d57031eb0a3bb46cc4678bb7bb583df6198046318cf05784ccab5627a0 '%{SOURCE11}' | /usr/bin/shasum -a 256 -c -
%{daruma_python} -c 'import json,sys; p=json.load(open(sys.argv[1]))["jdk-25"]["platforms"]["osx"]; assert p["archive"]==sys.argv[2] and p["sha256"]=="248353ea41be39d5d2c1c67c7ce0ae4d1668966aacd0c5308464bc1be42f677b"' '%{SOURCE4}' '%{temurin_archive}'
(cd '%{_sourcedir}' && /usr/bin/shasum -a 256 -c '%{SOURCE1}' && /usr/bin/shasum -a 256 -c '%{SOURCE6}')
%setup -q -c -T -n %{name}-%{version}
/usr/bin/tar -xpf '%{SOURCE0}'
# The vendor archive has mode 02755 on every directory. BSD tar may
# discard setgid when the unprivileged builder cannot take the archive
# group in a private replay. Set only the temporary directory group to
# the build user's group, then restore the original mode. Exact tar
# names, modes and file hashes are still independently asserted below.
/usr/bin/find '%{archive_root}' -type d -exec /usr/bin/chgrp "$(/usr/bin/id -gn)" {} +
/usr/bin/find '%{archive_root}' -type d -exec /bin/chmod g+s {} +
%{daruma_python} '%{SOURCE99}' '%{SOURCE0}' '%{archive_root}' '%{archive_root}'
/usr/bin/codesign --verify --deep --strict '%{archive_root}'
/usr/bin/grep -Fx 'IMPLEMENTOR="Eclipse Adoptium"' '%{archive_root}/Contents/Home/release'
/usr/bin/grep -Fx 'IMPLEMENTOR_VERSION="Temurin-%{version}+%{temurin_build}"' '%{archive_root}/Contents/Home/release'
/usr/bin/grep -Fx 'OS_ARCH="aarch64"' '%{archive_root}/Contents/Home/release'
/usr/bin/grep -Fx 'BUILD_SOURCE="git:8d9fd6fa96e5066571a13823b07c2934e5958d8b"' '%{archive_root}/Contents/Home/release'

%build
# User-approved binary integration: no JDK source compilation.
test "$(/usr/bin/uname -m)" = arm64

%install
/usr/bin/install -d "%{buildroot}/opt/daruma.opt" "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_datadir}/doc/packages/%{name}"
/bin/cp -pR '%{archive_root}' "%{buildroot}%{app}"
: > tool-links.files
for tool in "%{buildroot}%{jhome}"/bin/*; do
    test -f "$tool" && test -x "$tool"
    name="${tool##*/}"
    /bin/ln -s "../../../opt/daruma.opt/temurin25/Contents/Home/bin/$name" "%{buildroot}%{_bindir}/$name"
    printf '%%s/%s\n' '%{_bindir}' "$name" >> tool-links.files
done
test "$(wc -l < tool-links.files | tr -d ' ')" = 30
/usr/bin/install -m 0644 '%{archive_root}/Contents/Home/legal/java.base/LICENSE' "%{buildroot}%{_defaultlicensedir}/%{name}/LICENSE"
cat > "%{buildroot}%{_datadir}/doc/packages/%{name}/README.daruma" <<'README'
Official, unmodified native Eclipse Temurin 25.0.5.1+2.
JAVA_HOME=/opt/daruma.opt/temurin25/Contents/Home
The package uses the Daruma PATH; it does not register with Apple java_home
or modify existing JDK installations, JAVA_HOME, user profiles or trust.
The full vendor legal notices are in Contents/Home/legal. The source RPM
contains the release's signed corresponding source archive and build scripts
at the exact revision recorded in the upstream JDK release file; the official
signed SBOM and verification materials are retained as well.
README

%check
export PATH="%{buildroot}%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
unset JAVA_HOME JAVA_TOOL_OPTIONS JDK_JAVA_OPTIONS _JAVA_OPTIONS CLASSPATH DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
B="%{buildroot}%{app}"
H="$B/Contents/Home"
%{daruma_python} '%{SOURCE99}' '%{SOURCE0}' "$B" '%{archive_root}'
/usr/bin/codesign --verify --deep --strict "$B"
for file in "$H/bin/java" "$H/bin/javac" "$H/lib/server/libjvm.dylib"; do
    test "$(/usr/bin/lipo -archs "$file")" = arm64
    /usr/bin/codesign --verify --strict "$file"
done
test "$(command -v java)" = "%{buildroot}%{_bindir}/java"
test "$(command -v javac)" = "%{buildroot}%{_bindir}/javac"
java -version
javac -version
jlink --version
mkdir -p check
cd check
cat > DarumaJavaCheck.java <<'JAVA'
import java.nio.charset.StandardCharsets;
import java.nio.file.Path;
public class DarumaJavaCheck {
    public static void main(String[] args) throws Exception {
        if (!System.getProperty("os.arch").equals("aarch64"))
            throw new AssertionError("Architecture");
        if (!Path.of(System.getProperty("java.home")).toRealPath().equals(Path.of(args[0]).toRealPath()))
            throw new AssertionError("Wrong JDK");
        if (!new String("日本語".getBytes(StandardCharsets.UTF_8), StandardCharsets.UTF_8).equals("日本語"))
            throw new AssertionError("Unicode");
        System.out.println("Daruma Temurin UTF-8 native compile/run PASS");
    }
}
JAVA
javac -encoding UTF-8 DarumaJavaCheck.java
java -Djava.awt.headless=true -cp . DarumaJavaCheck "$H"
jar --create --file check.jar --main-class DarumaJavaCheck DarumaJavaCheck.class
java -Djava.awt.headless=true -jar check.jar "$H"

%files -f tool-links.files
%defattr(-,root,wheel,-)
%{app}
%license %{_defaultlicensedir}/%{name}/LICENSE
%doc %{_datadir}/doc/packages/%{name}/README.daruma
