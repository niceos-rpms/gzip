Name:           gzip
Version:        1.14
Release:        1%{?dist}
Summary:        File compression and decompression
Summary(ru):    Сжатие и распаковка файлов
License:        GPL-3.0-or-later AND GFDL-1.3-only
URL:            https://www.gnu.org/software/gzip/
Source0:        https://ftp.gnu.org/gnu/gzip/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  less

Provides:       /bin/gunzip
Provides:       /bin/gzip
Provides:       /bin/zcat
Provides:       bundled(gnulib)

%description
Gzip is a popular utility for compressing and decompressing files. It uses the
LZ77 compression algorithm together with Huffman coding to reduce file sizes.
Gzip is commonly used to create .gz files and supports stream-based operation
for interactive and batch use.

%description -l ru
Gzip — популярная утилита для сжатия и распаковки файлов. Использует алгоритм
Lempel-Ziv (LZ77) и кодирование Хаффмана для уменьшения размера данных. Часто
применяется для создания файлов .gz и поддерживает работу с потоками данных,
что удобно как в интерактивном, так и в пакетном режиме.

%prep
%autosetup -p1

%build
%configure --disable-silent-rules
make %{?_smp_mflags}

%install
make DESTDIR=%{buildroot} install %{?_smp_mflags}
install -vdm 755 %{buildroot}%{_bindir}
rm -rf %{buildroot}%{_infodir}

%check
%if 0%{?with_check}
make %{?_smp_mflags} check
%endif

%files
%defattr(-,root,root,-)
%{_bindir}/*
%{_mandir}/*/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.14-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
