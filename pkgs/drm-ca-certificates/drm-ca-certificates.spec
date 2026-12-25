# SPEC file for drm-ca-certificates
# Daruma — a Nijida Studio project
# Copyright (c) 2026 Nijida Studio
# SPDX-License-Identifier: Apache-2.0
# Website: https://daruma.nijida.de/
# Contact: projects@nijida.de
# ODTS Task: #193
# https://github.com/Nijida-Studio/Daruma-Project/issues/193

Name:           drm-ca-certificates
Version:        20261203
Release:        1
Summary:        Public Mozilla CA roots for Daruma TLS consumers
License:        MPL-2.0
URL:            https://curl.se/docs/caextract.html
Source0:        https://curl.se/ca/cacert-2026-12-03.pem
# Source0 SHA256: e356a5219f234da64b8589947e3a6f1ed9fc0906358c8d354d804bf3c0ff2f12
Source1:        https://curl.se/ca/cacert-2026-12-03.pem.sha256
# Source1 SHA256: 611c68dda085911c3467e11bcfdb4d4e73b3542d80f4de7573231f7d8e2af9b1
Source2:        https://www.mozilla.org/MPL/2.0/index.txt#/MPL-2.0.txt
# Source2 SHA256: 3f3d9e0024b1921b067d6f7f88deb4a60cbe7a78e76c64e3f1d7fc3b779b9d04
BuildArch:      noarch
Requires:       daruma-skeleton
BuildRequires:  daruma-base-system
BuildRequires:  daruma-rpm-config
BuildRequires:  drm-coreutils
BuildRequires:  drm-openssl
Provides:       ca-certificates = %{version}-%{release}

%global ca_dir %{_datadir}/ca-certificates
%global ssl_dir %{_sysconfdir}/ssl

%description
Versioned public Mozilla CA roots in the curl project's PEM export. Daruma
TLS consumers may use the package-managed bundle directly. No certificates
are issued and no Apple keychain, system trust file or private key is modified.
The PEM export does not reproduce all Mozilla browser-specific trust constraints.

%prep
%setup -q -c -T
printf '%%s  %%s\n' e356a5219f234da64b8589947e3a6f1ed9fc0906358c8d354d804bf3c0ff2f12 "%{SOURCE0}" 611c68dda085911c3467e11bcfdb4d4e73b3542d80f4de7573231f7d8e2af9b1 "%{SOURCE1}" 3f3d9e0024b1921b067d6f7f88deb4a60cbe7a78e76c64e3f1d7fc3b779b9d04 "%{SOURCE2}" | %{_bindir}/sha256sum -c -
cp "%{SOURCE0}" .
cp "%{SOURCE1}" .
%{_bindir}/sha256sum -c cacert-2026-12-03.pem.sha256

%build
# Data package: no source transformation or network access during DBS.

%install
/usr/bin/install -d "%{buildroot}%{ca_dir}" "%{buildroot}%{ssl_dir}" \
    "%{buildroot}%{_defaultlicensedir}/%{name}" "%{buildroot}%{_defaultdocdir}/packages/%{name}"
/usr/bin/install -m 0644 "%{SOURCE0}" "%{buildroot}%{ca_dir}/daruma-ca-bundle.crt"
/usr/bin/install -m 0644 "%{SOURCE1}" "%{buildroot}%{_defaultdocdir}/packages/%{name}/"
/usr/bin/install -m 0644 "%{SOURCE2}" "%{buildroot}%{_defaultlicensedir}/%{name}/MPL-2.0.txt"
# OpenSSL's compiled-in default path. Treat the link as noreplace config so
# local overrides are separate from routine package bundle updates.
/bin/ln -s ../../share/ca-certificates/daruma-ca-bundle.crt "%{buildroot}%{ssl_dir}/cert.pem"
cat > "%{buildroot}%{_defaultdocdir}/packages/%{name}/README" <<'DOC'
Daruma public CA bundle (Mozilla via curl CA Extract, 2026-12-03).
Canonical package data: /usr/local/share/ca-certificates/daruma-ca-bundle.crt.
Default OpenSSL path: /usr/local/etc/ssl/cert.pem (configuration link).
Updates replace the canonical data only; local trust overrides must be managed
separately. Do not edit the package-owned canonical bundle. Application-specific
SSL_CERT_FILE or an independently maintained local CA file may be used where
supported. The package does not modify the macOS keychain or /etc/ssl/cert.pem.
The curl PEM export is not identical to Mozilla browser trust policy: some
browser-specific constraints are not represented. Source and dated checksum:
https://curl.se/docs/caextract.html
https://curl.se/ca/cacert-2026-12-03.pem.sha256
Licensed under MPL 2.0. No user/private CA certificates are included.
DOC

%check
export PATH="%{_bindir}:/usr/bin:/bin:/usr/sbin:/sbin"
unset SSL_CERT_FILE SSL_CERT_DIR OPENSSL_CONF OPENSSL_MODULES DYLD_LIBRARY_PATH DYLD_FALLBACK_LIBRARY_PATH
bundle="%{buildroot}%{ca_dir}/daruma-ca-bundle.crt"
cmp "%{SOURCE0}" "$bundle"
test "$(grep -c '^-----BEGIN CERTIFICATE-----$' "$bundle")" = 113
test "$(grep -c '^-----END CERTIFICATE-----$' "$bundle")" = 113
if grep -q 'PRIVATE KEY-----' "$bundle"; then exit 1; fi
mkdir -p root-check
# Split only public certificates and verify every upstream fingerprint.
awk 'index($0, "# Fingerprint (SHA-256): ")==1 {fp=$NF} /^-----BEGIN CERTIFICATE-----$/ {n++; f=sprintf("root-check/%%03d.pem",n); print fp > (f ".fingerprint"); active=1} active {print > f} /^-----END CERTIFICATE-----$/ {close(f); active=0}' "$bundle"
count=0
for cert in root-check/*.pem; do
  fp=$(openssl x509 -in "$cert" -noout -fingerprint -sha256 | cut -d= -f2)
  test "$fp" = "$(cat "$cert.fingerprint")"
  openssl x509 -in "$cert" -noout -ext basicConstraints | grep -q 'CA:TRUE'
  openssl verify -no-CApath -no-CAstore -CAfile "$bundle" "$cert"
  count=$((count+1))
done
test "$count" = 113
test "$(cat root-check/*.fingerprint | sort -u | wc -l | tr -d ' ')" = 113
# Temporary unrelated self-signed certificate is not in the packaged trust set.
# It must be rejected under the bundle and accepted only by its explicit fixture.
umask 077
openssl req -x509 -newkey rsa:2048 -noenc -subj '/CN=Daruma isolated verification fixture' \
    -days 1 -keyout root-check/fixture.key -out root-check/fixture.crt > root-check/fixture.log 2>&1
if openssl verify -no-CApath -no-CAstore -CAfile "$bundle" root-check/fixture.crt; then exit 1; fi
openssl verify -no-CApath -no-CAstore -CAfile root-check/fixture.crt root-check/fixture.crt
rm -f root-check/fixture.key root-check/fixture.crt
printf 'CA verification: 113 unique positive trust anchors and negative/positive control passed\n'

%files
%defattr(-,root,wheel,-)
%dir %{ca_dir}
%{ca_dir}/daruma-ca-bundle.crt
%dir %{ssl_dir}
%config(noreplace) %{ssl_dir}/cert.pem
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/MPL-2.0.txt
%dir %{_defaultdocdir}/packages/%{name}
%doc %{_defaultdocdir}/packages/%{name}/README
%doc %{_defaultdocdir}/packages/%{name}/cacert-2026-12-03.pem.sha256
