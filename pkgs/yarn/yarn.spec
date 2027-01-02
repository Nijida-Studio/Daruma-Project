# Daruma — a Nijida Studio project
# Package Epic #538: https://github.com/Nijida-Studio/Daruma-Project/issues/538
# Documentation Item #549: https://github.com/Nijida-Studio/Daruma-Project/issues/549
# SPEC Work Task #550: https://github.com/Nijida-Studio/Daruma-Project/issues/550
# Rust build-environment task #262: https://github.com/Nijida-Studio/Daruma-Project/issues/262
%global app /opt/daruma.opt/yarn
%global __os_install_post %{nil}
%global debug_package %{nil}

Name:           yarn
Version:        1.22.22
Release:        1
Summary:        Yarn Classic package manager for version 1 lockfiles
License:        BSD-2-Clause AND LicenseRef-Yarn-Bundled-Libraries
URL:            https://classic.yarnpkg.com/
Source0:        https://github.com/yarnpkg/yarn/releases/download/v%{version}/yarn-v%{version}.tar.gz
Source1:        https://github.com/yarnpkg/yarn/releases/download/v%{version}/yarn-v%{version}.tar.gz.asc
Source2:        https://dl.yarnpkg.com/debian/pubkey.gpg#/yarn-release-key.gpg
Source3:        https://codeload.github.com/yarnpkg/yarn/tar.gz/refs/tags/v%{version}#/yarn-%{version}-source.tar.gz
# Exact authenticated Rust 1.101.0 package.json + yarn.lock and 140 registry
# tarballs individually verified against the upstream lock SHA512 entries.
Source4:        rust-1.101.0-yarn-offline-fixture.tar.gz
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  nodejs >= 26.15.1
Requires:       daruma-skeleton
Requires:       nodejs >= 26.15.1
AutoReqProv:    no

%description
Official Yarn Classic distribution, maintained here as a compatibility
provider for unchanged version 1 lockfiles, including Rust 1.101.0.
The upstream 1.x line is frozen; this is not the modern Yarn 4 branch.
The official JavaScript bundle is preserved byte for byte, using Daruma's
native Node.js runtime. No dependency packages or browser binaries are
installed by this RPM.

%prep
# The release's detached signature was checked against full fingerprint
# 72ECF46A56B4AD39C907BBB71646B01B86E50310 in a private keyring. The
# official npm tarball's integrity and byte-identical CLI corroborate it.
printf '%%s  %%s\n' 88268464199d1611fcf73ce9c0a6c4d44c7d5363682720d8506f6508addf36a0 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' ce5a2cc19283cee2a4f931cc50769dcf695afb0dd40657d374f50f573bcb6cac '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' f8f78154312934e7894e29da119c9fb06b489d36e0b36ec1538a5b8486a2f59e '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 47d10b957569dee7a200628b680657d8d3cc28465c9e413948642131558d3eb8 '%{SOURCE3}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' cb017639011b0db3334cf936cd4e384ef8b8a4f336d45ed29ee8eccd01779b7c '%{SOURCE4}' | /usr/bin/shasum -a 256 -c -
%setup -q -n yarn-v%{version}

%build
# Official preassembled distribution; no source recompilation or npm install.
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
test "$(%{_bindir}/node bin/yarn.js --version)" = "%{version}"

%install
/usr/bin/install -d "%{buildroot}%{app}/bin" "%{buildroot}%{app}/lib" "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0755 bin/yarn.js "%{buildroot}%{app}/bin/"
/usr/bin/install -m 0644 lib/cli.js lib/v8-compile-cache.js "%{buildroot}%{app}/lib/"
/usr/bin/install -m 0644 package.json "%{buildroot}%{app}/"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/"
/usr/bin/install -m 0644 README.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
for name in yarn yarnpkg; do
    printf '%%s\n' '#!/bin/sh' 'exec %{_bindir}/node %{app}/bin/yarn.js "$@"' > "%{buildroot}%{_bindir}/$name"
    chmod 0755 "%{buildroot}%{_bindir}/$name"
done

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin" LC_ALL=C
export HOME="$PWD/daruma-test-home" PUPPETEER_SKIP_DOWNLOAD=true PUPPETEER_SKIP_CHROMIUM_DOWNLOAD=true
mkdir -p "$HOME" "$PWD/daruma-rust-fixture" "$PWD/daruma-empty-cache"
STAGED="%{buildroot}%{app}/bin/yarn.js"
test "$(%{_bindir}/node "$STAGED" --version)" = "%{version}"
test "$(%{_bindir}/node -p 'process.arch')" = arm64
test "$(%{_bindir}/node -p 'process.execPath')" = '/opt/daruma.opt/nodejs/bin/node'
for f in bin/yarn.js lib/cli.js lib/v8-compile-cache.js package.json; do
    /usr/bin/cmp "$f" "%{buildroot}%{app}/$f"
done
/usr/bin/tar -xzf '%{SOURCE4}' -C daruma-rust-fixture
CACHE="$PWD/daruma-empty-cache"
cd daruma-rust-fixture
printf '%%s\n' '343fb652d1388218c30ff16eec46c967d70abc78adb2d2d139adb7e709741f60  package.json' 'ce84e45522c78ae21d396530784442936e767ccbad7203fd5fb4b8da4c639ffd  yarn.lock' | /usr/bin/shasum -a 256 -c -
%{_bindir}/node -e 'const fs=require("fs"),crypto=require("crypto"),lock=fs.readFileSync("yarn.lock","utf8");let m=new Map;for(const x of lock.matchAll(/^  integrity sha512-([A-Za-z0-9+/=]+)$/gm))m.set(x[1],(m.get(x[1])||0)+1);const names=fs.readdirSync("mirror");if(names.length!==140)throw Error("mirror file count");for(const n of names){let h=crypto.createHash("sha512").update(fs.readFileSync("mirror/"+n)).digest("base64");if(!m.get(h))throw Error("unexpected mirror digest "+n);m.set(h,m.get(h)-1)}if([...m.values()].some(Boolean))throw Error("missing mirror input"); console.log("140 lockfile integrity hashes verified");'
%{_bindir}/node "$STAGED" install --offline --frozen-lockfile --ignore-scripts --non-interactive --cache-folder "$CACHE"
printf '%%s\n' '343fb652d1388218c30ff16eec46c967d70abc78adb2d2d139adb7e709741f60  package.json' 'ce84e45522c78ae21d396530784442936e767ccbad7203fd5fb4b8da4c639ffd  yarn.lock' | /usr/bin/shasum -a 256 -c -
%{_bindir}/node -e 'const a=require("node:assert/strict"),p=require("node:path"),fs=require("fs"),f=require.resolve("browser-ui-test/package.json"),r=require("node:module").createRequire(f); a.equal(require(f).version,"0.25.2"); let q=r.resolve("puppeteer");a.ok(q.startsWith(process.cwd()+"/node_modules/"));while(!fs.existsSync(p.join(q,"package.json")))q=p.dirname(q);a.equal(JSON.parse(fs.readFileSync(p.join(q,"package.json"))).version,"25.7.0");a.equal(require("typescript").version,"5.9.3");require("browser-ui-test");console.log("Rust locked local consumer passed: browser-ui-test 0.25.2, Puppeteer 25.7.0, TypeScript 5.9.3");'
test ! -d "$HOME/.cache/puppeteer"

%files
%defattr(-,root,wheel,-)
%dir %{app}
%dir %{app}/bin
%dir %{app}/lib
%{app}/bin/yarn.js
%{app}/lib/cli.js
%{app}/lib/v8-compile-cache.js
%{app}/package.json
%{_bindir}/yarn
%{_bindir}/yarnpkg
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
