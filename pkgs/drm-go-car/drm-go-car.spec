# Daruma — a Nijida Studio project
# ODTS Task: #368
# https://github.com/Nijida-Studio/Daruma-Project/issues/368
Name:           drm-go-car
Version:        2.17.0
Release:        1
Summary:        CAR content-addressed archive command-line tool
License:        (Apache-2.0 OR MIT) AND Apache-2.0 AND MIT AND BSD-2-Clause AND BSD-3-Clause AND MPL-2.0
URL:            https://github.com/ipld/go-car
Source0:        https://github.com/ipld/go-car/archive/refs/tags/v%{version}.tar.gz#/go-car-%{version}.tar.gz
Source1:        go-car-%{version}-cmd-vendor.tar.gz
Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-go >= 1.25.7
BuildRequires:  drm-python >= 3.15
BuildRequires:  %{__tar}
Provides:       car = %{version}-%{release}

%global native_go /opt/daruma.opt/go/bin/go
%global native_python /opt/daruma.opt/python/bin/python3.15

%description
Native or platform-independent Content Addressable aRchive (CAR) tool for
local archive creation, reading, verification and extraction. RPM 6 uses
this command for CAR archive support. The Go runtime is statically linked
using the upstream release's CGO-disabled build setting; module source and
licenses are retained in the source RPM and license directory.

%prep
# Exact source archive compared to official tag commit a95c3df95441327b750cc8bfcc74062d6ed3c702.
printf '%%s  %%s\n' b9508c006afacef76f8191fb90dd23a9e590e5e5ffcfcd5d6e2cf90755af9714 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' a3f01f33542397af7c37b14b86d97decd1c661f0261cb7d0fce73de71b4046b2 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
%setup -q -n go-car-%{version}
# Vendored from upstream's exact cmd/go.mod and cmd/go.sum; go mod verify passed.
tar -xzf '%{SOURCE1}' -C cmd
test -s cmd/vendor/modules.txt
# Upstream go:generate writes the exact git describe tag to this embedded file.
# Release tarballs lack .git, so supply that already verified tag directly.
printf 'v%s' '%{version}' > cmd/car/version.txt

%build
export PATH="/opt/daruma.opt/go/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off GOWORK=off GOENV=off GOMAXPROCS=2 GOFLAGS=-mod=vendor
unset GOPRIVATE GONOPROXY GONOSUMDB
export GOPATH="$PWD/.gopath" GOMODCACHE="$PWD/.gomodcache" GOCACHE="$PWD/.gocache" HOME="$PWD/.testhome"
mkdir -p "$GOPATH" "$GOMODCACHE" "$GOCACHE" "$HOME"
cd cmd
%{native_go} build -p=1 -trimpath -buildvcs=false -o daruma-car ./car

%install
/usr/bin/install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}/vendor" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0755 cmd/daruma-car "%{buildroot}%{_bindir}/car"
/usr/bin/install -m 0644 LICENSE.md "%{buildroot}%{_defaultlicensedir}/%{name}/"
/usr/bin/install -m 0644 README.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
# Retain the module notices in their original relative paths.
cd cmd/vendor
find . -type f \( -iname 'license*' -o -iname 'copying*' -o -iname 'notice*' -o -name PATENTS \) -print | while IFS= read -r f; do
  out="%{buildroot}%{_defaultlicensedir}/%{name}/vendor/$f"
  /usr/bin/install -d "$(dirname "$out")"
  /usr/bin/install -m0644 "$f" "$out"
done

%check
export PATH="/opt/daruma.opt/go/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off GOWORK=off GOENV=off GOMAXPROCS=2 GOFLAGS=-mod=vendor
unset GOPRIVATE GONOPROXY GONOSUMDB
export GOPATH="$PWD/.gopath" GOMODCACHE="$PWD/.gomodcache" GOCACHE="$PWD/.gocache" HOME="$PWD/.testhome"
cd cmd
%{native_go} test -p=1 -count=1 -json ./... > daruma-upstream-test.json 2> daruma-upstream-test.err || { cat daruma-upstream-test.err; exit 1; }
%{native_python} -I - <<'PY'
import json
from pathlib import Path
rows=[json.loads(line) for line in Path('daruma-upstream-test.json').read_text().splitlines()]
assert not any(r['Action']=='fail' for r in rows)
assert {r['Package'] for r in rows if r['Action']=='pass' and not r.get('Test')} == {'github.com/ipld/go-car/cmd/car'}
passed=[r['Test'] for r in rows if r['Action']=='pass' and r.get('Test','').startswith('TestScript/')]
assert len(passed)==13,passed
assert sum(r['Action']=='pass' and r.get('Test')=='TestScript' for r in rows)==1
assert not any(r['Action']=='skip' and r.get('Test') for r in rows)
print('PASS: 13/13 original script cases, TestScript parent passed; car/lib has no test files')
PY
B="%{buildroot}%{_bindir}/car"
test "$(/usr/bin/lipo -archs "$B")" = arm64
/usr/bin/otool -L "$B"
"$B" --version | grep -Fx 'car version v%{version}'
# Go's own release build retains DWARF; no separate dSYM required for this tool.

%files
%defattr(-,root,wheel,-)
%{_bindir}/car
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE.md
%license %{_defaultlicensedir}/%{name}/vendor/
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
