# 📄 Cookiecutter LaTeX Article

A cookiecutter template for a **single LaTeX article** (position paper,
report, white paper) in **English or Polish**. One document = one repo. The
generated project builds in a TeX Live container, so the host only needs
`make` and Podman (or Docker), and it ships editor integration, checks and a
GitHub Actions pipeline that publishes the PDF.

| English | Polish |
| --- | --- |
| ![English title page](preview/en-01-title.png) | ![Polish title page](preview/pl-01-title.png) |
| ![English summary](preview/en-02-summary.png) | ![Polish summary](preview/pl-02-summary.png) |
| ![English recommendations](preview/en-03-recommendations.png) | ![Polish recommendations](preview/pl-03-recommendations.png) |

Full renders: [`preview/example-en.pdf`](preview/example-en.pdf) and
[`preview/example-pl.pdf`](preview/example-pl.pdf).

## What you get

- **KOMA-Script `scrartcl`** with title page, summary, table of contents,
  numbered sections and a bibliography. No `geometry` or `titlesec`.
- **Language switch**: Babel, hyphenation, quotation marks (`csquotes`), PDF
  language metadata and the sample text all follow the `language` prompt.
- **Citations in footnotes**: BibLaTeX + Biber, `verbose-ibid` style. Every
  footnote ends with the entry's number in the bibliography, so a print
  reader can find the full address.
- **`keypoints` box** for theses and recommendations, splitting across pages
  only between items.
- **Sample chapters** showing the intended structure: problem and thesis,
  argument, counterarguments, recommendations. Replace the text, keep the
  skeleton.
- **Container build** (Fedora + TeX Live) behind `make`; the image is built
  automatically on first use.
- **`make test`**: build, ChkTeX, unresolved references, overfull boxes and
  missing hyphenation patterns fail the run, not only a missing PDF.
- **VS Code**: LaTeX Workshop builds through the container on save, SyncTeX
  works because paths are identical inside and outside the container.
- **GitHub Actions**: builds automatically only on `main` (rolling `latest`
  release) and `v*` tags (versioned release). Other branches, including pull
  requests, build on demand, to save Actions minutes.
- **Agent instructions**: `AGENTS.md` (shared rules for writing, sources and
  verification), with `CLAUDE.md` and Copilot instructions pointing to it.

## Usage

### 1. Install cookiecutter

```bash
uv tool install cookiecutter   # or: pipx install cookiecutter
```

### 2. Generate your document

```bash
cookiecutter gh:John15321/cookiecutter-latex-article
cd <project_slug>
make build        # first run builds the TeX Live image → build/main.pdf
make test         # build + ChkTeX + log checks
```

`uvx cookiecutter gh:John15321/cookiecutter-latex-article` works without
installing anything.

## Prompts

| Prompt | Purpose |
| --- | --- |
| `language` | `english` or `polish`: Babel setup, hyphenation, sample text, README and agent rules |
| `author_full_name` | Title page author |
| `author_affiliation` | Optional line under the author's name (empty hides it) |
| `document_title` | Title page title, README heading |
| `document_subtitle` | Title page subtitle |
| `document_type` | Line above the title, e.g. "Position paper" / "Stanowisko eksperckie" |
| `project_slug` | Directory, repository and container image name (lowercase, digits, hyphens) |
| `pdf_name` | File name of the published PDF, without `.pdf` |
| `github_owner` | GitHub user or organisation, used for the README download link |
| `license` | `MIT` adds a `LICENSE` file, `None` leaves it out |

The default `project_slug` is the title passed through cookiecutter's
`slugify` filter, which transliterates diacritics (`Tytuł` → `tytul`). The
pre-generation hook rejects a hand-typed slug that would break a path, image
tag or URL. LaTeX special characters in the title must be escaped (`\&`,
`\%`).

## After generation

```bash
make build        # → build/main.pdf
make watch        # rebuild on save
make preview      # build and open the PDF
make test         # what CI runs per document
make artifacts    # → artifacts/<pdf_name>.pdf
make help         # every target
```

Missing TeX packages go into `Containerfile`, followed by `make image`.
To build a pull request branch in CI, run the workflow on it from the Actions
tab or with `gh workflow run build.yaml --ref <branch>`.

## Origin

The setup comes from a Polish position paper and follows the build and
packaging approach of
[cookiecutter-latex-labs](https://github.com/John15321/cookiecutter-latex-labs),
[cookiecutter-marp-flatcar](https://github.com/flatcar/cookiecutter-marp-flatcar)
and [resume-template](https://github.com/John15321/resume-template).
The typography is a minimal layer on top of `scrartcl`; the class options are
documented in the
[KOMA-Script guide](https://mirrors.ctan.org/macros/latex/contrib/koma-script/doc/scrguide-en.pdf).
