# Daruma — a Nijida Studio project
# Package Epic #539: https://github.com/Nijida-Studio/Daruma-Project/issues/539
# Documentation Item #574: https://github.com/Nijida-Studio/Daruma-Project/issues/574
# SPEC Work Task #575: https://github.com/Nijida-Studio/Daruma-Project/issues/575
# Rust task #263: https://github.com/Nijida-Studio/Daruma-Project/issues/263
%global app /opt/daruma.opt/puppeteer
%global __os_install_post %{nil}
%global debug_package %{nil}

Name:           puppeteer
Version:        25.7.0
Release:        2
Summary:        JavaScript API for controlling compatible browsers
License:        Apache-2.0 AND MIT AND ISC AND BSD-3-Clause AND 0BSD
URL:            https://pptr.dev/
Source0:        https://codeload.github.com/puppeteer/puppeteer/tar.gz/refs/tags/puppeteer-v%{version}#/puppeteer-%{version}-source.tar.gz
# Exact runtime closure resolved from Rust 1.101.0's version 1 lock,
# original upstream registry tarballs verified by the lock SHA-512 entries.
Source1:        puppeteer-%{version}-rust-runtime-inputs.tar.gz
Source2:        puppeteer-audit.cjs
Source3:        daruma-no-google-chrome.patch
Source4:        puppeteer-policy-test.cjs
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  nodejs >= 26.15.1
BuildRequires:  yarn = 1.22.22-1
Requires:       daruma-skeleton
Requires:       nodejs >= 26.15.1
AutoReqProv:    no

%description
Published Puppeteer JavaScript runtime and exact private dependencies for
the Rust 1.101.0 locked GUI-test stack. No browser binaries are included or
downloaded at package installation. Use an explicit verified compatible
browser executable. This package is not a claim of browser integration
acceptance before a native Chromium browser is available.

%prep
printf '%%s  %%s\n' 20099e1009aa9b3ae69db157bfe7b89c8246532c4c255f07095f063e4ef580e5 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' d2a13d0072ace406c8ee59527428f1163dcd70b541a81494bf6bf57e234a4242 '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' c457e2420f498c91af7308401d2f3f28a2bd7d577032f5c662caeea3f6d66fe7 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 360d8dbed05c86736c76c5700a7c8daa4df5cacd72c074690ff0670f9647d98f '%{SOURCE3}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' e8126f92bd3e71461eb096c3d77b07129f62c1d6bb0fa38fd501fbbaaa3b4c1e '%{SOURCE4}' | /usr/bin/shasum -a 256 -c -
%setup -q -n puppeteer-puppeteer-v%{version}
mkdir daruma-runtime-inputs
/usr/bin/tar -xzf '%{SOURCE1}' -C daruma-runtime-inputs

%build
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export HOME="$PWD/daruma-home" PUPPETEER_SKIP_DOWNLOAD=true PUPPETEER_SKIP_CHROMIUM_DOWNLOAD=true
mkdir -p "$HOME" "$PWD/daruma-empty-cache"
CACHE="$PWD/daruma-empty-cache"
cd daruma-runtime-inputs
%{_bindir}/yarn install --offline --frozen-lockfile --ignore-scripts --non-interactive --cache-folder "$CACHE"
# Test the genuine official published package without mutating its JavaScript.
%{_bindir}/node -e 'const a=require("node:assert/strict");a.equal(require("puppeteer/package.json").version,"%{version}");a.equal(typeof require("puppeteer").launch,"function");a.equal(require("puppeteer").PUPPETEER_REVISIONS.chrome,"152.0.7977.42");'
cd ..
%{_bindir}/node '%{SOURCE2}' "$PWD/daruma-runtime-inputs" "$PWD/daruma-runtime-inputs/node_modules" "$PWD/daruma-preflight-extraction"

%install
/usr/bin/install -d "%{buildroot}%{app}" "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/bin/cp -R daruma-runtime-inputs/node_modules "%{buildroot}%{app}/"
# Generated Yarn state and command symlinks are not upstream npm payload.
# The separate native launcher is supplied below.
/usr/bin/find "%{buildroot}%{app}" -type d -name .bin -prune -exec /bin/rm -rf '{}' ';'
/bin/rm -f "%{buildroot}%{app}/node_modules/.yarn-integrity"
printf '%%s\n' '#!/bin/sh' 'exec %{_bindir}/node %{app}/node_modules/puppeteer/lib/puppeteer/node/cli.js "$@"' > "%{buildroot}%{_bindir}/puppeteer"
chmod 0755 "%{buildroot}%{_bindir}/puppeteer"
for lic in puppeteer-upstream-LICENSE mitt-3.0.1-LICENSE parsel-js-1.2.3-LICENSE rxjs-7.8.2-LICENSE.txt tslib-2.8.1-LICENSE.txt urlpattern-polyfill-10.1.0-LICENSE; do
    /usr/bin/install -m 0644 "daruma-runtime-inputs/licenses/$lic" "%{buildroot}%{_defaultlicensedir}/%{name}/"
done
/usr/bin/install -m 0644 README.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 daruma-runtime-inputs/graph.json "%{buildroot}%{_defaultdocdir}/packages/%{name}/runtime-graph.json"
/usr/bin/install -m 0644 daruma-runtime-inputs/vendored-inventory.json "%{buildroot}%{_defaultdocdir}/packages/%{name}/vendored-inventory.json"
%{_bindir}/node '%{SOURCE2}' "$PWD/daruma-runtime-inputs" "%{buildroot}%{app}/node_modules" "$PWD/daruma-staged-extraction" "%{buildroot}" "$PWD/puppeteer.files"

# Audit and explicit manifest were completed against exact published inputs.
# Apply only the reviewed product-policy changes to that same staged payload.
(cd "%{buildroot}%{app}/node_modules" && /usr/bin/patch -p1 -F0 < '%{SOURCE3}')

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export HOME="$PWD/daruma-home" TMPDIR="$PWD/daruma-test-temp" PUPPETEER_SKIP_DOWNLOAD=true PUPPETEER_SKIP_CHROMIUM_DOWNLOAD=true
mkdir -p "$TMPDIR"
test "$(%{_bindir}/node -p 'process.execPath')" = '/opt/daruma.opt/nodejs/bin/node'
test "$(%{_bindir}/node -p 'process.arch')" = arm64
# Original getConfiguration unit suite: its source is valid unmodified JS.
# Copy into the private build tree (not into the RPM stage).
/bin/cp packages/puppeteer/src/getConfiguration.test.ts daruma-runtime-inputs/node_modules/puppeteer/lib/puppeteer/getConfiguration.test.js
%{_bindir}/node --test --test-reporter=spec daruma-runtime-inputs/node_modules/puppeteer/lib/puppeteer/getConfiguration.test.js
STAGED="%{buildroot}%{app}/node_modules/puppeteer"
MISSING="$PWD/daruma-nonexistent-chromium"
test ! -e "$MISSING"
%{_bindir}/node -e '(async()=>{const p=require(process.argv[1]),a=require("node:assert/strict"),missing=process.argv[2];a.equal(p.PUPPETEER_REVISIONS.chrome,"152.0.7977.42");await a.rejects(p.launch({executablePath:missing,headless:true}),e=>{a.equal(e.message,"Browser was not found at the configured executablePath ("+missing+")");console.log(e.message);return true;});})();' "$STAGED" "$MISSING"
%{_bindir}/node '%{SOURCE4}' "%{buildroot}%{app}/node_modules" "$MISSING"
test ! -d "$HOME/.cache/puppeteer"
%{_bindir}/node "%{buildroot}%{app}/node_modules/puppeteer/lib/puppeteer/node/cli.js" --help

%files -f puppeteer.files
%defattr(-,root,wheel,-)
%{_bindir}/puppeteer
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/puppeteer-upstream-LICENSE
%license %{_defaultlicensedir}/%{name}/mitt-3.0.1-LICENSE
%license %{_defaultlicensedir}/%{name}/parsel-js-1.2.3-LICENSE
%license %{_defaultlicensedir}/%{name}/rxjs-7.8.2-LICENSE.txt
%license %{_defaultlicensedir}/%{name}/tslib-2.8.1-LICENSE.txt
%license %{_defaultlicensedir}/%{name}/urlpattern-polyfill-10.1.0-LICENSE
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/runtime-graph.json
%doc %{_defaultdocdir}/packages/%{name}/vendored-inventory.json
