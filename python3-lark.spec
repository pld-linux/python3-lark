#
# Conditional build:
%bcond_without	doc	# Sphinx documentation
%bcond_without	tests	# unit tests

Summary:	Modern parsing library
Summary(pl.UTF-8):	Nowoczesna biblioteka parsująca
Name:		python3-lark
Version:	1.3.1
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/lark/
Source0:	https://files.pythonhosted.org/packages/source/l/lark/lark-%{version}.tar.gz
# Source0-md5:	4cd79a5ca06dfc57c984a89a87ef938e
URL:		https://pypi.org/project/lark/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	python3-setuptools >= 1:80
BuildRequires:	python3-setuptools_scm >= 9.2.2
%if %{with tests}
BuildRequires:	python3-interegular >= 0.3.1
BuildRequires:	python3-regex
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
%if %{with doc}
BuildRequires:	python3-pillow
BuildRequires:	python3-recommonmark
BuildRequires:	python3-requests >= 2.28.1
BuildRequires:	python3-sphinx_gallery
BuildRequires:	python3-sphinx_markdown_tables
BuildRequires:	python3-sphinx_rtd_theme >= 1.2
BuildRequires:	sphinx-pdg-3
%endif
Requires:	python3-modules >= 1:3.8
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Lark is a modern general-purpose parsing library for Python.

With Lark, you can parse any context-free grammar, efficiently, with
very little code. Main Features:
- Builds a parse-tree (AST) automagically, based on the structure of
  the grammar
- Earley parser
  - Can parse all context-free grammars
  - Full support for ambiguous grammars
- LALR(1) parser
  - Fast and light, competitive with PLY
  - Can generate a stand-alone parser
- CYK parser, for highly ambiguous grammars
- EBNF grammar
- Unicode fully supported
- Automatic line & column tracking
- Standard library of terminals (strings, numbers, names, etc.)
- Import grammars from Nearley.js
- Extensive test suite

%description -l pl.UTF-8
Lark to nowoczesna biblioteka parsująca ogólnego przeznaczenia dla
Pythona.

Przy użyciu Larka można analizować dowolną gramatykę bezkontekstową w
sposób wydajny, przy użyciu małej ilości kodu. Główne możliwości:
- automatyczne tworzenie drzewa składniowego (AST) w oparciu o
  strukturę gramatyki
- parser Earleya
  - może analizować wszystkie gramatyki bezkontekstowe
  - pełna obsługa gramatyk niejednoznacznych
- parser LALR(1)
  - szybki i lekki, konkurencyjny dla PLY
  - może generować samodzielne analizatory
- parser CYK dla bardzo niejednoznacznych gramatyk
- gramatyki EBNF
- pełna obsługa Unicode
- automatyczne śledzenie wierszy i kolumn
- standardowa biblioteka symboli końcowych (łańcuchów, liczb, nazw
  itp.)
- importowanie gramatyk z Nearley.js
- obszerny zestaw testów

%package apidocs
Summary:	API documentation for Python lark module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona lark
Group:		Documentation

%description apidocs
API documentation for Python lark module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona lark.

%prep
%setup -q -n lark-%{version}

%build
%py3_build_pyproject

%if %{with tests}
%{__python3} -m tests
%endif

%if %{with doc}
%{__make} -C docs html \
	SPHINXBUILD=sphinx-build-3
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

install -d $RPM_BUILD_ROOT%{_examplesdir}/python3-lark-%{version}
cp -pr examples/* $RPM_BUILD_ROOT%{_examplesdir}/python3-lark-%{version}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md LICENSE README.md
%{py3_sitescriptdir}/lark
%{py3_sitescriptdir}/lark-%{version}.dist-info
%{_examplesdir}/python3-lark-%{version}

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/{_downloads,_images,_static,examples,*.html,*.js}
%endif
