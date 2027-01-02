# Daruma — a Nijida Studio project
# Package Epic #623, Item #624, SPEC Work #625.
%global commit 5155865cca5e79641f6f1c731279a428e2aa1b63
%global app /opt/daruma.opt/depot_tools
%global __os_install_post %{nil}
%global debug_package %{nil}

Name:           depot_tools
Version:        2026.12.30
Release:        1
Summary:        Chromium project checkout tools
License:        BSD-3-Clause AND MIT AND Apache-2.0
URL:            https://chromium.googlesource.com/chromium/tools/depot_tools/
Source0:        https://chromium.googlesource.com/chromium/tools/depot_tools/+archive/%{commit}.tar.gz#/depot_tools-%{commit}.tar.gz
Source1:        depot_tools-launcher.sh
Source2:        parameterized-0.8.1-py2.py3-none-any.whl
Patch0:         depot_tools-python315.patch
Patch1:         depot_tools-no-bootstrap.patch
BuildArch:      noarch
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  python >= 3.15.3
Requires:       daruma-skeleton
Requires:       python >= 3.15.3
AutoReqProv:    no

%description
Immutable pinned Chromium checkout tools using the native Daruma Python.
Provides gclient and fetch for Git checkouts without implicit auto-update,
telemetry, virtual Python bootstrap or system Git configuration changes by
installation. Other Chromium build tool and cloud-service integrations are
separate acceptance scopes, not a claim of full browser checkout.

%prep
printf '%%s  %%s\n' 33f8f0159c7dd7a0445ab0cddc11c351b968a6b7c49f9ec437e217a190dfeb75 '%{SOURCE0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 398ce9078db5437a06bc2567de947dc76846078dca09cdc72d503c4d1d2e572b '%{SOURCE1}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 9cbb0b69a03e8695d68b3399a8a5825200976536fe1cb79db60ed6a4c8c9efe9 '%{SOURCE2}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 8aaba8368ac643f3aa302de83f51b8bb16aa7969e2f1daf4aebbfbde5ca49014 '%{PATCH0}' | /usr/bin/shasum -a 256 -c -
printf '%%s  %%s\n' 0959506edea39759814a8fa7a89dc54bd8943c0bad45ee61a59cbf91d763e13b '%{PATCH1}' | /usr/bin/shasum -a 256 -c -
%setup -q -c -T
/usr/bin/tar -xzf '%{SOURCE0}'
%patch -P0 -p1 -F0
%patch -P1 -p1 -F0

%build
# Pure Python source and native launchers; no package-manager bootstrap.
test -x /opt/daruma.opt/python/bin/python3
/opt/daruma.opt/python/bin/python3 -V

%install
/usr/bin/install -d "%{buildroot}%{app}" "%{buildroot}%{_bindir}" "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
# Explicit filesets: root Python modules plus checkout configurations,
# imported private dependencies and SCM integration (not tests/agent tooling).
for f in *.py; do /usr/bin/install -m 0644 "$f" "%{buildroot}%{app}/"; done
for d in fetch_configs jj metadata third_party; do
    /usr/bin/find "$d" -type f \( -name '*.py' -o -name 'LICENSE*' -o -name COPYING -o -name 'README.chromium' \) | while read f; do
        /usr/bin/install -d "%{buildroot}%{app}/$(/usr/bin/dirname "$f")"
        /usr/bin/install -m 0644 "$f" "%{buildroot}%{app}/$f"
    done
done
# Upstream Python wrapper can be used under the documented bypass only.
# Keep the wrapper private: no PATH owner collisions with native gn/ninja/python.
for n in gclient vpython3; do /usr/bin/install -m 0755 "$n" "%{buildroot}%{app}/$n"; done
/usr/bin/install -m 0755 '%{SOURCE1}' "%{buildroot}%{_bindir}/gclient"
/usr/bin/install -m 0755 '%{SOURCE1}' "%{buildroot}%{_bindir}/fetch"
/usr/bin/install -m 0644 LICENSE "%{buildroot}%{_defaultlicensedir}/%{name}/depot_tools-LICENSE"
/usr/bin/install -m 0644 third_party/colorama/LICENSE.txt "%{buildroot}%{_defaultlicensedir}/%{name}/colorama-LICENSE"
/usr/bin/install -m 0644 third_party/schema/LICENSE-MIT "%{buildroot}%{_defaultlicensedir}/%{name}/schema-LICENSE"
/usr/bin/install -m 0644 third_party/repo/COPYING "%{buildroot}%{_defaultlicensedir}/%{name}/repo-COPYING"
/usr/bin/install -m 0644 README.md README.gclient.md "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/find "%{buildroot}%{app}" -type d | /usr/bin/sed "s|^%{buildroot}|%%dir |" > depot_tools.files
/usr/bin/find "%{buildroot}%{app}" -type f | /usr/bin/sed "s|^%{buildroot}||" >> depot_tools.files

%check
export HOME="$PWD/daruma-test-home" TMPDIR="$PWD/daruma-test-tmp"
export PATH="/opt/daruma.opt/python/bin:%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin:$PWD"
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL="$HOME/.gitconfig"
export PYTHONDONTWRITEBYTECODE=1 DEPOT_TOOLS_UPDATE=0 DEPOT_TOOLS_METRICS=0 DEPOT_TOOLS_COLLECT_METRICS=0
export VPYTHON_BYPASS='manually managed python not supported by chrome operations'
unset PYTHONHOME PYTHONPATH
mkdir -p "$HOME" "$TMPDIR" "$PWD/daruma-test-deps"
/usr/bin/unzip -q '%{SOURCE2}' -d "$PWD/daruma-test-deps"
export PYTHONPATH="$PWD/daruma-test-deps"
for t in gclient_eval_unittest gclient_paths_test gclient_utils_test fetch_test gn_helper_test detect_host_arch_test from_third_party_test gclient_test gclient_smoketest gclient_no_sync_smoketest gclient_git_smoketest gclient_scm_test gclient_cipd_smoketest gclient_gcs_smoketest; do
    /opt/daruma.opt/python/bin/python3 "tests/$t.py"
done
unset PYTHONPATH
# Actual staged scripts must run on native Python without test-only wheels.
STAGED="%{buildroot}%{app}"
/opt/daruma.opt/python/bin/python3 "$STAGED/gclient.py" --help
/opt/daruma.opt/python/bin/python3 "$STAGED/fetch.py" --help
DARUMA_DEPOT_TOOLS_NO_BOOTSTRAP=1 /opt/daruma.opt/python/bin/python3 -c 'import sys,os;sys.path.insert(0,sys.argv[1]);import gsutil; target=sys.argv[2]; assert not os.path.exists(target); error=None; exec("try:\n gsutil.ensure_gsutil(gsutil.VERSION,target,False)\nexcept gsutil.InvalidGsutilError as e:\n error=str(e)"); assert error and "does not bootstrap" in error; assert not os.path.exists(target)' "$STAGED" "$PWD/daruma-nonexistent-gsutil"

%files -f depot_tools.files
%defattr(-,root,wheel,-)
%{_bindir}/gclient
%{_bindir}/fetch
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/depot_tools-LICENSE
%license %{_defaultlicensedir}/%{name}/colorama-LICENSE
%license %{_defaultlicensedir}/%{name}/schema-LICENSE
%license %{_defaultlicensedir}/%{name}/repo-COPYING
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README.md
%doc %{_defaultdocdir}/packages/%{name}/README.gclient.md
