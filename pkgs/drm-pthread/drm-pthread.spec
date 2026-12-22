# SPDX-License-Identifier: Apache-2.0
# Daruma #95 / #89, experimental
Name: drm-pthread
Version: 0.1.0
Release: 1
Summary: Cooperative condition variables for Darwin
License: Apache-2.0
URL: https://github.com/Nijida-Studio/Daruma-Project/issues/95
Source0: %{name}-%{version}.tar.gz
BuildRequires: daruma-base-system
BuildRequires: %{__make}
Requires: daruma-skeleton

%description
Experimental process-private condition variables for cooperating clients.

%package devel
Summary: Headers and linker symlink for drm-pthread
Requires: %{name} = %{version}-%{release}

%description devel
C interface for clients sharing a single drm-pthread runtime.

%prep
%autosetup

%build
%{__make} CC=/usr/bin/clang CFLAGS='-O2 -mmacosx-version-min=27.0'

%install
%{__make} install PREFIX=%{_prefix} DESTDIR=%{buildroot}

%check
%{__make} check CC=/usr/bin/clang

%files
%license LICENSE
%{_libdir}/libdrm_pthread.0.dylib

%files devel
%{_includedir}/drm_pthread.h
%{_libdir}/libdrm_pthread.dylib
