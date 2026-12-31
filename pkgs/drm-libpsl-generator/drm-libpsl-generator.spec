# Daruma — a Nijida Studio project
# ODTS Task: #271
# https://github.com/Nijida-Studio/Daruma-Project/issues/271
Name:           drm-libpsl-generator
Version:        0.23.3
Release:        1
Summary:        Public Suffix List DAFSA generator
License:        BSD-3-Clause
URL:            https://github.com/rockdaboot/libpsl
Source0:        https://github.com/rockdaboot/libpsl/releases/download/%{version}/libpsl-%{version}.tar.gz
Source1:        https://github.com/rockdaboot/libpsl/releases/download/%{version}/libpsl-%{version}.tar.gz.sig
Source2:        libpsl-%{version}-release-key.asc
BuildArch:      noarch
Requires:       daruma-skeleton
Requires:       drm-python >= 3.15
Requires:       drm-python < 3.16
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-python >= 3.15
BuildRequires:  drm-python < 3.16
BuildRequires:  drm-libpsl = 0.23.3-1
BuildRequires:  %{__tar}

%global native_python /opt/daruma.opt/python/bin/python3.15

%description
Optional upstream psl-make-dafsa program for converting Public Suffix List
snapshots to deterministic binary and C/C++ lookup tables, using the native
Daruma Python interpreter. The existing Libpsl runtime uses its bundled data
and does not require the generator.

%prep
# Exact source, signature and key already authenticated for the Libpsl #268 RPM.
printf '%%s  %%s\n' 93941f85a1e7bd593fa94f299233cb5dfc91cd144fd9a78a6ceb75001c5b03be '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' d5c096dc9e580f2bac1394fa4f6ce4bd18762e1ca9e60cb0f074f9c1a907ab8d '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 11cf514b05d957c2439af6deab3255066560a2ce690ee854b9b96053d88367ad '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
%setup -q -n libpsl-%{version}
printf '%%s  %%s\n' fe6adc7fb8014f57d28d69b18d0aa3e581efb432544922e12131a5d4a87bd954 list/public_suffix_list.dat | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 785da667aa0f0f859b6ca3f10466884e0060ebfd1a1e84d1ea1cd966c6aeca93 src/suffixes_dafsa.h | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 6b1a4c4997453e0a7f28d32d7e6a170cd5f17304a6951e23f1b29e80bfa7f467 tests/psl.dafsa | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' afe6a4c11d141a68c46194fcbfc5da1ecba7954060843654846f585d622d2a04 tests/psl_ascii.dafsa | /usr/bin/shasum -a 256 -c -

%build
%{native_python} -I -c 'import sys; assert sys.version_info[:2] == (3,15); print(sys.executable)'

%install
/usr/bin/install -d "%{buildroot}%{_bindir}" "%{buildroot}%{_mandir}/man1" "%{buildroot}%{_defaultlicensedir}/%{name}"
# Retain the original program body; only fix its packaged interpreter path.
{ printf '#!%s\n' '%{native_python}'; /usr/bin/tail -n +2 src/psl-make-dafsa; } > "%{buildroot}%{_bindir}/psl-make-dafsa"
chmod 0755 "%{buildroot}%{_bindir}/psl-make-dafsa"
/usr/bin/install -m 0644 src/psl-make-dafsa.1 "%{buildroot}%{_mandir}/man1/"
/usr/bin/install -m 0644 src/LICENSE.chromium "%{buildroot}%{_defaultlicensedir}/%{name}/"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C PYTHONNOUSERSITE=1
unset PYTHONHOME PYTHONPATH
GEN="%{buildroot}%{_bindir}/psl-make-dafsa"
PSL=list/public_suffix_list.dat
/usr/bin/tail -n +2 "$GEN" > generator-body.txt
/usr/bin/tail -n +2 src/psl-make-dafsa | /usr/bin/cmp - generator-body.txt
"$GEN" --output-format=binary "$PSL" generated.dafsa
"$GEN" --output-format=binary --encoding=ascii "$PSL" generated-ascii.dafsa
"$GEN" --output-format=cxx+ "$PSL" generated.h
/usr/bin/cmp tests/psl.dafsa generated.dafsa
/usr/bin/cmp tests/psl_ascii.dafsa generated-ascii.dafsa
# The upstream C++ data includes the input file's mtime. Independently validate
# that field, then compare every other byte against the signed release header.
%{native_python} -I - <<'PY'
import pathlib, re
input_path = pathlib.Path('list/public_suffix_list.dat')
expected = pathlib.Path('src/suffixes_dafsa.h').read_bytes()
actual = pathlib.Path('generated.h').read_bytes()
pattern = rb'static time_t _psl_file_time = ([0-9]+);'
a = re.findall(pattern, actual)
e = re.findall(pattern, expected)
assert len(a) == len(e) == 1 and int(a[0]) == int(input_path.stat().st_mtime)
assert re.sub(pattern, b'timestamp', actual) == re.sub(pattern, b'timestamp', expected)
print('PASS: C++ table, counts, input checksum, filename and timestamp')
PY
for name in generated.dafsa generated-ascii.dafsa; do
  "%{_bindir}/psl" --load-psl-file "$name" --is-public-suffix co.uk example.co.uk xn--p1ai > "${name}.actual"
  "%{_bindir}/psl" --use-builtin-data --is-public-suffix co.uk example.co.uk xn--p1ai > "${name}.expected"
  /usr/bin/cmp "${name}.actual" "${name}.expected"
  cat "${name}.actual"
done
printf 'PASS: original binary UTF-8/ASCII outputs and native PSL consumers\n'

%files
%defattr(-,root,wheel,-)
%{_bindir}/psl-make-dafsa
%{_mandir}/man1/psl-make-dafsa.1*
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE.chromium
