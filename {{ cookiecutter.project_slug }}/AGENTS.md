# Working on this document

This repository holds a {{ 'Polish' if cookiecutter.language == 'polish' else 'English' }}-language
{{ cookiecutter.document_type | lower }} built with KOMA-Script `scrartcl`. Read
`README.md` and the parts of the text a task touches before changing anything.
This file is the shared source of rules for agents; `CLAUDE.md` and
`.github/copilot-instructions.md` point to it.

## Text and argument

{% if cookiecutter.language == 'polish' -%}
Write in Polish with correct diacritics. Put a tie after single-letter
prepositions and conjunctions (`w~`, `z~`, `i~`, `a~`). Use `\enquote` so
csquotes prints Polish quotation marks.
{%- else -%}
Write in English. Use `\enquote` so csquotes prints the right quotation marks.
{%- endif %}
Keep the author's voice: editing for language is no licence to change the
meaning or to add positions. Where a view or a justification is missing, mark
the place for the author instead of writing it for them.

Keep opinions, established facts and proposed actions apart. Never invent
sources, quotations, statistics or bibliographic data. Add a source only after
checking that it supports the claim, and link every citation to an entry in
the BibLaTeX bibliography processed by Biber.

Prefer short paragraphs and concrete mechanisms over slogans. Use lists and
tables when they make a comparison easier. Avoid long asides and em dashes.

## Layout

| Path | Purpose |
| --- | --- |
| `main.tex` | Preamble, metadata and chapter order |
| `sources/` | Chapter text included with `\input` |
| `figures/` | Illustrations and diagrams |
| `references.bib` | Verified sources |
| `latexmkrc` | Engine, build options and output directory |
| `Makefile` | Shared entry point for terminal, editor and CI |
| `Containerfile` | TeX Live dependencies on Fedora |
| `.vscode/` | Tasks and LaTeX Workshop integration |
| `.github/workflows/build.yaml` | Document checks and PDF publishing |

Keep metadata and formatting in the main file and the argument in the
chapters. Add a new chapter at the right place in `main.tex`. Use `\label`,
`\ref`, `\autocite` and `\enquote` instead of hand-numbering and hand-formatted
quotations. Escape LaTeX special characters in running text (`\%`, `\&`, `\_`).

Use KOMA-Script options and commands instead of adding `geometry` or
`titlesec`. Do not combine Babel with Polyglossia. Boxes use the existing
`keypoints` environment. Author biographies and affiliations need data from
the author; never fill them in.

## Building and checking

After changing LaTeX sources run `make test`. The container is the default
path: do not install TeX on the host. Add a missing package to `Containerfile`,
rebuild the image with `make image` and run the test again. Podman is
preferred; CI selects Docker through `ENGINE`.

Read the first error in the build log, not only the latexmk summary. A PDF
existing does not mean the build succeeded: it needs a zero exit code, a clean
ChkTeX run, no unresolved references and no overfull boxes. After typography
changes look at the rendered pages, especially hyphenation, the table of
contents and page breaks.

After changing the build configuration run `make ci-artifacts`, the path CI
uses. After changing editor tasks validate their JSON, and after changing the
workflow check it with actionlint if available. Never claim tests passed that
were not run.

## Tooling changes

Make small changes that match the task. Use the existing Make targets and
standard tools instead of adding helper scripts. Comments explain a
non-obvious reason; they do not repeat the code.

Generated output stays in ignored directories, never in the sources. Do not
add Markdown files for notes, plans or status. Do not commit, tag or push
without the author's consent.
