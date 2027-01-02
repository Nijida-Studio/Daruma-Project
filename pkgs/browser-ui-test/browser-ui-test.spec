# Daruma — a Nijida Studio project
# Package Epic #540, documentation Item #580, Work Task #581
# https://github.com/Nijida-Studio/Daruma-Project/issues/540
%global app /opt/daruma.opt/browser-ui-test
%global commit 26eae4fc0a5611acb92406345eb2d3391d7c6546
%global __os_install_post %{nil}
%global debug_package %{nil}

Name:           browser-ui-test
Version:        0.25.2
Release:        1
Summary:        JavaScript framework for browser UI tests
License:        MIT
URL:            https://github.com/GuillaumeGomez/browser-UI-test
Source0:        https://codeload.github.com/GuillaumeGomez/browser-UI-test/tar.gz/%{commit}#/browser-ui-test-%{version}-source.tar.gz
Source1:        browser-ui-test-%{version}-rust-runtime-inputs.tar.gz
Source2:        browser-ui-test-audit.cjs
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  nodejs >= 26.15.1
BuildRequires:  puppeteer = 25.7.0-2
Requires:       daruma-skeleton
Requires:       nodejs >= 26.15.1
Requires:       puppeteer = 25.7.0-2
AutoReqProv:    no

%description
Browser UI test framework using a declarative GOML script language. Daruma
packages the pinned Rust documentation GUI-test version and three private
pure JavaScript dependencies. Puppeteer comes from the separately owned
Daruma RPM; no browser is included or downloaded. Native Chromium browser
integration is a separate acceptance requirement.

%prep
printf '%%s  %%s\n' 849a9176e185dcc15a74d73f9ea0ad905cdd98db759f37b8d67c9f5779411b2b '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' b04cb66c1c07547ee4bde8024bf03156c93e938f25eb4978ded47925bc82c587 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 44d3f0f40cc8740f71aa18f26291b956fd93f691e23c8284e9bf719f4e4a1312 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
%setup -q -n browser-UI-test-%{commit}
mkdir -p daruma-inputs
/usr/bin/tar -xzf '%{SOURCE1}' -C daruma-inputs

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
mkdir -p daruma-verified
%{_bindir}/node '%{SOURCE2}' "$PWD/daruma-inputs" "$PWD/daruma-verified" "$PWD"

%install
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
/usr/bin/install -d "%{buildroot}%{app}" "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
mkdir -p daruma-staged-verification
%{_bindir}/node '%{SOURCE2}' "$PWD/daruma-inputs" "$PWD/daruma-staged-verification" "$PWD" "%{buildroot}" "$PWD/browser-ui-test.files"
printf '%%s\n' '#!/bin/sh' 'exec %{_bindir}/node %{app}/node_modules/browser-ui-test/src/index.js "$@"' > "%{buildroot}%{_bindir}/browser-ui-test"
chmod 0755 "%{buildroot}%{_bindir}/browser-ui-test"
for n in browser-ui-test css-unit-converter pngjs readline-sync; do
    /usr/bin/install -m 0644 "daruma-verified/$n/LICENSE" "%{buildroot}%{_defaultlicensedir}/%{name}/$n-LICENSE"
done
/usr/bin/install -m 0644 README.md goml-script.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 daruma-inputs/graph.json "%{buildroot}%{_defaultdocdir}/packages/%{name}/runtime-graph.json"

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-tmp" PUPPETEER_SKIP_DOWNLOAD=true PUPPETEER_SKIP_CHROMIUM_DOWNLOAD=true
mkdir -p "$HOME" "$TMPDIR"
test "$(%{_bindir}/node -p 'process.execPath')" = /opt/daruma.opt/nodejs/bin/node
test "$(%{_bindir}/node -p 'process.arch')" = arm64
test "$(%{_bindir}/rpm -q --qf '%%{VERSION}-%%{RELEASE}' puppeteer)" = 25.7.0-2
STAGED="%{buildroot}%{app}/node_modules"
%{_bindir}/node -e 'const p=require("node:path"),a=require("node:assert/strict");const m=process.argv[1];const b=require(p.join(m,"browser-ui-test"));a.equal(require(p.join(m,"browser-ui-test/package.json")).version,"0.25.2");a.equal(typeof b.runTests,"function");a.equal(require(p.join(m,"puppeteer/package.json")).version,"25.7.0");a.equal(require("node:fs").realpathSync(p.join(m,"puppeteer")),"/opt/daruma.opt/puppeteer/node_modules/puppeteer");' "$STAGED"
ln -s "$STAGED" node_modules
%{_bindir}/node tools/parser.js
%{_bindir}/node tools/doc.js
%{_bindir}/node tools/check-examples.js
%{_bindir}/node "$STAGED/browser-ui-test/src/index.js" --help
MISSING="$PWD/daruma-nonexistent-chromium"
test ! -e "$MISSING"
if %{_bindir}/node "$STAGED/browser-ui-test/src/index.js" --test-file tests/full-check/basic.goml --variable DOC_PATH tests/html_files --executable-path "$MISSING" > daruma-negative-browser.log 2>&1; then
    cat daruma-negative-browser.log
    exit 1
fi
cat daruma-negative-browser.log
grep -F "Browser was not found at the configured executablePath ($MISSING)" daruma-negative-browser.log
grep -F "0 succeeded, 1 failed, 0 filtered out" daruma-negative-browser.log
test ! -d "$HOME/.cache/puppeteer"

%files -f browser-ui-test.files
%defattr(-,root,wheel,-)
%{_bindir}/browser-ui-test
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/browser-ui-test-LICENSE
%license %{_defaultlicensedir}/%{name}/css-unit-converter-LICENSE
%license %{_defaultlicensedir}/%{name}/pngjs-LICENSE
%license %{_defaultlicensedir}/%{name}/readline-sync-LICENSE
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/goml-script.md
%doc %{_defaultdocdir}/packages/%{name}/runtime-graph.json
