%define srcname sphinxcontrib-serializinghtml

Name:           python3-sphinxcontrib-serializinghtml
Version:        2.0.0
Release:        1%{?dist}
Summary:        A Sphinx extension that provides serialization of HTML documents
Summary(ru):    Расширение для Sphinx, предоставляющее сериализацию HTML-документов

License:        MIT
URL:            https://pypi.org/project/sphinxcontrib-serializinghtml
Source0:        https://files.pythonhosted.org/packages/source/s/sphinxcontrib_serializinghtml/sphinxcontrib_serializinghtml-2.0.0.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

Requires:       python3

Provides:       python%{python3_version}dist(%{srcname})

%description
sphinxcontrib-serializinghtml is a Sphinx extension that adds a builder to
serialize HTML documentation output into a structured form. This is useful for
tooling that needs to post-process or consume Sphinx-generated HTML documents.

%description -l ru
sphinxcontrib-serializinghtml — расширение для Sphinx, добавляющее сборщик,
который сохраняет HTML-документацию в сериализованном (структурированном)
формате. Это удобно для инструментов, которым требуется дальнейшая обработка или
использование результатов сборки Sphinx.

%prep
%autosetup -p1 -n sphinxcontrib_serializinghtml-%{version}

%build
pip3 wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
pip3 install --ignore-installed --no-deps --root=%{buildroot} --no-index --no-user --find-links=dist sphinxcontrib-serializinghtml

if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%files
%doc README.rst
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 2.0.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
