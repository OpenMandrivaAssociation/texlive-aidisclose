%global tl_name aidisclose
%global tl_revision 79452

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.12.0
Release:	%{tl_revision}.1
Summary:	Generate disclosure statements and checklists for the use of generative AI
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/aidisclose
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/aidisclose.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/aidisclose.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
Requires(pre):	texlive-tlpkg
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a standardized, transparent way to declare the use
of generative artificial intelligence (AI) tools in academic, technical,
and professional documents. It implements an extension of the GAIDeT
(Generative AI Delegation Taxonomy), letting authors mark which tasks
were delegated to AI, list the tools used (or state that none were), add
optional numbered or unnumbered comments, and automatically typeset a
formatted disclosure section or chapter with a task-based checklist.
Configuration uses a key-value interface, and citations for the taxonomy
and the package can be managed automatically. The package detects the
document language through babel or polyglossia and ships translations
for fourteen languages, falling back to English. A companion web
generator/configurator is available at https://aidisclose.org.

%prep
%setup -q -c -a1
rm -rf tlpkg
if [ -d RELOC ]; then
	cp -a RELOC/. .
	rm -rf RELOC
fi

%build

%install
mkdir -p %{buildroot}%{_datadir}/texmf-dist
# Flat tlnet layout: tex/ doc/ source/ fonts/ ... -> texmf-dist/
if [ -d texmf-dist ]; then
	cp -a texmf-dist/. %{buildroot}%{_datadir}/texmf-dist/
elif [ -d texmf ]; then
	mkdir -p %{buildroot}%{_datadir}/texmf
	cp -a texmf/. %{buildroot}%{_datadir}/texmf/
else
	for d in * .[!.]* ..?*; do
		[ -e "$d" ] || continue
		case "$d" in tlpkg|RELOC) continue ;; esac
		cp -a "$d" %{buildroot}%{_datadir}/texmf-dist/
	done
fi
rm -rf %{buildroot}%{_datadir}/texmf-dist/tlpkg

%files
%dir %{_datadir}/texmf-dist
%dir %{_datadir}/texmf-dist/doc
%dir %{_datadir}/texmf-dist/tex
%dir %{_datadir}/texmf-dist/doc/latex
%dir %{_datadir}/texmf-dist/tex/latex
%dir %{_datadir}/texmf-dist/doc/latex/aidisclose
%dir %{_datadir}/texmf-dist/tex/latex/aidisclose
%dir %{_datadir}/texmf-dist/tex/latex/aidisclose/langdef
%doc %{_datadir}/texmf-dist/doc/latex/aidisclose/README.md
%doc %{_datadir}/texmf-dist/doc/latex/aidisclose/RELEASE_NOTES.md
%doc %{_datadir}/texmf-dist/doc/latex/aidisclose/aidisclose-doc.pdf
%doc %{_datadir}/texmf-dist/doc/latex/aidisclose/aidisclose-doc.tex
%{_datadir}/texmf-dist/tex/latex/aidisclose/aidisclose.sty
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-cat.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-cz.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-de.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-dk.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-en.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-es.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-fr.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-gr.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-it.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-nl.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-pl.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-pt.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-sk.ldf
%{_datadir}/texmf-dist/tex/latex/aidisclose/langdef/aidisclose-uk.ldf
