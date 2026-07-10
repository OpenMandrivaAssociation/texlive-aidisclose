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
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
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

