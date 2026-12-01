Name:		python-geographiclib
Version:	2.1
Release:	1
Summary:	The geodesic routines from GeographicLib
License:	MIT
Group:		Development/Python
URL:		https://geographiclib.sourceforge.io/Python/
Source0:	geographiclib-2.1.tar.gz
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(setuptools)

%description
The geodesic routines from GeographicLib.

%prep
%setup -q -n geographiclib-2.1

%files
%license LICENSE
%doc README.md
%{python_sitelib}/geographiclib
%{python_sitelib}/geographiclib-2.1.dist-info
