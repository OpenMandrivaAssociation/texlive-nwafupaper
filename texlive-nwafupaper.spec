%global tl_name nwafupaper
%global tl_revision 79239

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.02
Release:	%{tl_revision}.1
Summary:	LaTeX class for course papers/projects/reports at Northwest A&F University, C...
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/unicodetex/latex/nwafupaper
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nwafupaper.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/nwafupaper.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The nwafupaper class provides a simple and standardized interface for
writing course papers, course projects, and reports at Northwest A&F
University (NWAFU), China. Features: Three document types: course
paper(ctexart), course design(ctexart), report(ctexbook) Automatic cover
generation with customizable configuration Multiple font options (Latin,
CJK) with platform detection Proper pagination and header/footer styles
Appendix support with unified figure/table/equation numbering Internship
log environment with automatic date handling Bibliography support via
BibLaTeX (GB/T 7714-2015) Compilation requires XeLaTeX or LuaLaTeX with
UTF-8 encoding.

