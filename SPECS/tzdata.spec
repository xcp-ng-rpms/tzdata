%global package_speccommit 156a776e957eb07792ded644b8add2bebbabb38e
%global usver 2026d
%global xsver 1
%global xsrel %{xsver}%{?xscount}%{?xshash}
Summary: Timezone data
Name: tzdata
Version: 2026d
%define tzdata_version 2026d
%define tzcode_version 2026d
Release: %{?xsrel}%{?dist}
License: Public Domain
URL: https://www.iana.org/time-zones
Source0: tzdata2026d.tar.gz
Source1: tzcode2026d.tar.gz
Patch0: 0002-Fix-have-snprintf-error.patch

BuildRequires: make
BuildRequires: gawk, glibc, perl-interpreter
BuildRequires: glibc-common >= 2.5.90-7
Conflicts: glibc-common <= 2.3.2-63
BuildArchitectures: noarch
ExcludeArch: i686

%description
This package contains data files with rules for various timezones around
the world.

%prep
%autosetup -p1 -c -a 1

# tzdata-2018g introduced 25:00 transition times.  This breaks OpenJDK.
# Use rearguard for java
mkdir rearguard
make VERSION=%{version} tzdata%{version}-rearguard.tar.gz.t
mv tzdata%{version}-rearguard.tar.gz rearguard
pushd rearguard
tar zxf tzdata%{version}-rearguard.tar.gz
popd

# Use rearguard for rhel (overwrite default vangaurd data)
tar zxf rearguard/tzdata%{version}-rearguard.tar.gz

echo "%{name}%{tzdata_version}" >> VERSION

%build
# Run make to create the tzdata.zi file
rm tzdata.zi
make VERSION=%{version} DATAFORM=rearguard tzdata.zi

FILES="africa antarctica asia australasia europe northamerica southamerica
       etcetera backward factory"

mkdir zoneinfo/{,posix,right}
zic -y ./yearistype -d zoneinfo -L /dev/null -p America/New_York $FILES
zic -y ./yearistype -d zoneinfo/posix -L /dev/null $FILES
zic -y ./yearistype -d zoneinfo/right -L leapseconds $FILES

# grep -v tz-art.htm tz-link.htm > tz-link.html

%install
rm -fr $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_datadir}
cp -prd zoneinfo $RPM_BUILD_ROOT%{_datadir}
install -p -m 644 zone.tab zone1970.tab iso3166.tab leap-seconds.list leapseconds tzdata.zi $RPM_BUILD_ROOT%{_datadir}/zoneinfo
ln -f $RPM_BUILD_ROOT%{_datadir}/zoneinfo/Asia/Shanghai $RPM_BUILD_ROOT%{_datadir}/zoneinfo/Asia/Beijing

%files
%{_datadir}/zoneinfo
%license LICENSE
%doc README
%doc theory.html
%doc tz-link.html
%doc tz-art.html

%changelog
* Tue Sep 15 2026 Lin Liu <lin.liu01@citrix.com> - 2026d-1
- XSI-2366: Update tzdata to 2026d for the Alberta and NWT changes

* Mon Jul 13 2026 Bengang Yuan <bengang.yuan@citrix.com> - 2026b-1
- CP-313614: Update tzdata to 2026b

* Wed Oct 30 2024 Alex Brett <alex.brett@cloud.com> - 2024a-2
- CP-52060: Port a xenserver-release triggerin that creates Asia/Beijing zone to tzdata

* Tue May 14 2024 Lin Liu <lin.liu@citrix.com> - 2024a-1
- First imported release

