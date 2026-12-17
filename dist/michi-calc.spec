# Packages a binary already built and staged by dist/stage.sh; see dist/package/rpm.sh
%global debug_package %{nil}
%global __strip /bin/true

Name:       michi-calc
Version:    %{pkgversion}
Release:    1
Summary:    Standard and Scientific calculator
License:    MIT
URL:        https://github.com/michilinux/michi-calc
BuildArch:  x86_64
AutoReqProv: no
Requires:   libwayland-client, libxkbcommon, libxkbcommon-x11, libX11, libX11-xcb, libxcb, libXcursor, libXi, fontconfig, hicolor-icon-theme

%description
A calculator with Standard and Scientific modes, in a modern interface themed
with Michi Carbonfox. It draws on the CPU and needs no GPU drivers.

%install
mkdir -p %{buildroot}
cp -a %{stagedir}/. %{buildroot}/

%files
/usr/bin/michi-calc
/usr/share/applications/com.michilinux.MichiCalc.desktop
/usr/share/metainfo/com.michilinux.MichiCalc.metainfo.xml
/usr/share/icons/hicolor/scalable/apps/com.michilinux.MichiCalc.svg
/usr/share/icons/hicolor/symbolic/apps/com.michilinux.MichiCalc-symbolic.svg
/usr/share/licenses/michi-calc/LICENSE
/usr/share/doc/michi-calc/README.md
