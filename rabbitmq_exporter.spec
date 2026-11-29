%global debug_package %{nil}

Name:    rabbitmq_exporter
Version: 1.0.0
Release: 3%{?dist}
Summary: Prometheus exporter for RabbitMQ metrics
License: MIT
URL:     https://github.com/kbudde/%{name}

Source0: https://github.com/kbudde/%{name}/releases/download/v%{version}/%{name}_%{version}_linux_amd64.tar.gz
Source1: %{name}.service
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Prometheus exporter for RabbitMQ metrics.

%prep
%setup -c -T -q
tar xf %{_sourcedir}/%{name}_%{version}_linux_amd64.tar.gz

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%{_unitdir}/%{name}.service
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, prometheus, prometheus)%{_sharedstatedir}/prometheus

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.0.0-3
- Sign RPMs with the packages@cloudox.org GPG key (CADB06584F4D48AB)
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 1.0.0-2
- Publish RPMs as GitHub release assets instead of copying them over SSH
- Normalize changelog headers
* Wed Jun 10 2026 Ivan Garcia <igarcia@cloudox.org> - 1.0.0-1
- Initial packaging for the 1.0.0 branch
