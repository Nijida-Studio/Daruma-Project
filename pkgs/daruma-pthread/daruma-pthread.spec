# SPDX-License-Identifier: Apache-2.0
# Daruma #95 / #89, experimental
# ODTS Project Information:
# ODTS Task: #98
#   https://github.com/Nijida-Studio/Daruma-Project/issues/98
# ODTS Task: #104
#   https://github.com/Nijida-Studio/Daruma-Project/issues/104
# ODTS Task: #95
#   https://github.com/Nijida-Studio/Daruma-Project/issues/95

Name: daruma-pthread
Version: 0.1.0
Release: 2
Summary: Cooperative condition variables for Darwin
License: Apache-2.0
URL: https://github.com/Nijida-Studio/Daruma-Project/issues/95
Source0: %{name}-%{version}.tar.gz
BuildRequires: daruma-base-system
BuildRequires: %{__make}
Requires: daruma-skeleton

BuildRequires:  drm-gcc >= 16.2.0

%description
Experimental process-private condition variables for cooperating clients.

%package devel
Summary: Headers and linker symlink for daruma-pthread
Requires: %{name} = %{version}-%{release}

%description devel
C interface for clients sharing a single daruma-pthread runtime.

%prep
%autosetup

%build
# ODTS #98, #104: use the installed Daruma compiler configuration.
%{daruma_compilers}
%{__make} CC=%{__cc} CFLAGS='-O2 -mmacosx-version-min=27.0'

%install
%{daruma_compilers}
%{__make} install PREFIX=%{_prefix} DESTDIR=%{buildroot}

%check
%{daruma_compilers}
%{__make} check CC=%{__cc}

%files
%license LICENSE
%{_libdir}/libdaruma_pthread.0.dylib

%files devel
%{_includedir}/daruma_pthread.h
%{_libdir}/libdaruma_pthread.dylib
