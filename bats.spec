%define oname bats-core
# disable tests on ABF, they are not happy in isolation.
# tests all pass when building locally
%bcond tests 0

Name:		bats
Version:	1.13.0
Release:	1
Source0:	https://github.com/bats-core/bats-core/archive/v%{version}/%{name}-%{version}.tar.gz
Summary:	Bash Automated Testing System
URL:		https://github.com/bats-core/bats-core
License:	MIT
Group:		Development/Tools
BuildArch:	noarch
BuildRequires:	bash
BuildRequires:	ncurses
BuildRequires:	parallel
BuildRequires:	procps-ng
Requires:	bash
Requires:	coreutils
Requires:	ncurses
Requires:	parallel

%description
Bats is a TAP-compliant testing framework for Bash 3.2 or above.
It provides a simple way to verify that the UNIX programs you
write behave as expected.

A Bats test file is a Bash script with special syntax for
defining test cases. Under the hood, each test case is just
a function with a description.

Bats is most useful when testing software written in Bash, but
you can use it to test any UNIX program.

Test cases consist of standard shell commands. Bats makes use
of Bash's errexit (set -e) option when running test cases.

If every command in the test case exits with a 0 status code
(success), the test passes.

In this way, each line is an assertion of truth.

%prep
%autosetup -n %{oname}-%{version} -p1

%install
./install.sh %{buildroot}%{_prefix}

%if %{with tests}
%check
./bin/bats --tap test
%endif

%files
%doc README.md
%license LICENSE.md
%{_bindir}/%{name}
%{_libexecdir}/%{oname}
%{_mandir}/man1/%{name}.1.*
%{_mandir}/man7/%{name}.7.*
%{_prefix}/lib/%{oname}
