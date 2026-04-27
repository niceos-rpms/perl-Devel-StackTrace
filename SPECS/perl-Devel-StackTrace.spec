Name:           perl-Devel-StackTrace
Epoch:          1
Version:        2.05
Release:        1%{?dist}
Summary:        Stack trace and stack frame objects for Perl
Summary(ru):    Трассировка стека вызовов и объекты frame для Perl
License:        Artistic-2.0
URL:            https://metacpan.org/release/Devel-StackTrace
Source0:        https://cpan.metacpan.org/authors/id/D/DR/DROLSKY/Devel-StackTrace-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Инструменты сборки.
# EN: Build tooling.
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

# RU: Зависимости модуля (используются при сборке и во время выполнения).
# EN: Module dependencies (used for both build and runtime).
BuildRequires:  perl(base)
BuildRequires:  perl(bytes)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(overload)
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

# RU: Тестовый набор.
# EN: Test suite.
BuildRequires:  perl(Test::Harness)
BuildRequires:  perl(Test::More) >= 0.96

%description
Devel::StackTrace provides an object-oriented interface to Perl stack traces.
It encapsulates information obtained via caller() and exposes it as a set
of stack frame objects for diagnostics, debugging, and logging.

%description -l ru
Devel::StackTrace предоставляет объектную модель для работы со стеком
вызовов Perl. Модуль инкапсулирует данные, получаемые через функцию
caller(), и предоставляет удобный интерфейс для анализа стека выполнения.

Объект Devel::StackTrace содержит набор объектов Devel::StackTrace::Frame
— по одному на каждый уровень стека. Каждый frame включает всю информацию,
доступную через caller() начиная с Perl 5.6.0, и может использоваться для
диагностики, логирования и отладки.

%prep
%autosetup -n Devel-StackTrace-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 2.05-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
