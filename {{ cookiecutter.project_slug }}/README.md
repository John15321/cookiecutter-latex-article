{% if cookiecutter.language == 'polish' -%}
# {{ cookiecutter.document_title }}

{{ cookiecutter.document_subtitle }}. Dokument w LaTeX na bazie
[KOMA-Script `scrartcl`](https://ctan.org/pkg/scrartcl).

[Pobierz bieżący PDF](https://github.com/{{ cookiecutter.github_owner }}/{{ cookiecutter.project_slug }}/releases/download/latest/{{ cookiecutter.pdf_name }}.pdf).

## Pisanie

`main.tex` zawiera preambułę, metadane i kolejność rozdziałów. Treść jest
w `sources/`, ilustracje w `figures/`, a źródła w `references.bib`.

- Cytowania: `\autocite{klucz}`. Przypis kończy się numerem wpisu
  w bibliografii, a bibliografia pojawia się po pierwszym cytowaniu.
- Cytaty: `\enquote{...}` (polskie cudzysłowy).
- Odsyłacze: `\label{sec:...}` i `\ref{sec:...}` zamiast ręcznej numeracji.
- Ramki: środowisko `keypoints` z tytułem jako argumentem.
- Tabele: `booktabs` (`\toprule`, `\midrule`, `\bottomrule`).

Polskie znaki, dzielenie wyrazów i nazwy sekcji obsługują Babel i kodowanie
T1. Marginesy i nagłówki ustawia KOMA-Script, bez `geometry` i `titlesec`.
Znaki specjalne LaTeX w tytule i tekście zapisuj jako `\%`, `\&`, `\_`.

W VS Code zainstaluj zalecane rozszerzenie LaTeX Workshop. Zapis przebudowuje
dokument w kontenerze, a podgląd PDF działa w zakładce edytora.
Ctrl+Shift+B uruchamia zadanie **Build document**.

## Budowanie

Wymagane są Make i Podman (albo Docker). Lokalna instalacja TeX nie jest
potrzebna: obraz z TeX Live powstaje przy pierwszym budowaniu.
{%- else -%}
# {{ cookiecutter.document_title }}

{{ cookiecutter.document_subtitle }}. A LaTeX document based on
[KOMA-Script `scrartcl`](https://ctan.org/pkg/scrartcl).

[Download the current PDF](https://github.com/{{ cookiecutter.github_owner }}/{{ cookiecutter.project_slug }}/releases/download/latest/{{ cookiecutter.pdf_name }}.pdf).

## Writing

`main.tex` holds the preamble, metadata and chapter order. The text lives in
`sources/`, illustrations in `figures/`, and sources in `references.bib`.

- Citations: `\autocite{key}`. Each footnote ends with the entry's number in
  the bibliography, which appears once something is cited.
- Quotations: `\enquote{...}`.
- Cross-references: `\label{sec:...}` and `\ref{sec:...}` instead of
  hand-numbering.
- Boxes: the `keypoints` environment, with the title as its argument.
- Tables: `booktabs` (`\toprule`, `\midrule`, `\bottomrule`).

Babel and T1 encoding handle hyphenation and section names. KOMA-Script sets
margins and headers, without `geometry` or `titlesec`. Escape LaTeX special
characters in the title and text as `\%`, `\&`, `\_`.

In VS Code install the recommended LaTeX Workshop extension. Saving rebuilds
the document in the container, and the PDF preview opens in an editor tab.
Ctrl+Shift+B runs the **Build document** task.

## Building

You need Make and Podman (or Docker). No local TeX installation is required:
the TeX Live image is built on first use.
{%- endif %}

| Make target | |
| --- | --- |
| `build` | {{ 'Buduje PDF w kontenerze (`build/main.pdf`)' if cookiecutter.language == 'polish' else 'Builds the PDF in a container (`build/main.pdf`)' }} |
| `watch` | {{ 'Przebudowuje PDF po zmianie źródeł' if cookiecutter.language == 'polish' else 'Rebuilds the PDF when sources change' }} |
| `preview` | {{ 'Buduje i otwiera PDF w systemowym podglądzie' if cookiecutter.language == 'polish' else 'Builds and opens the PDF in the system viewer' }} |
| `test` | {{ 'Buduje, uruchamia ChkTeX i sprawdza PDF oraz log' if cookiecutter.language == 'polish' else 'Builds, runs ChkTeX and checks the PDF and log' }} |
| `artifacts` | {{ 'Weryfikuje i kopiuje PDF do `artifacts/`' if cookiecutter.language == 'polish' else 'Verifies and copies the PDF to `artifacts/`' }} |
| `image` | {{ 'Aktualizuje obraz po zmianie `Containerfile`' if cookiecutter.language == 'polish' else 'Updates the image after `Containerfile` changes' }} |
| `clean` | {{ 'Usuwa wygenerowane wyniki' if cookiecutter.language == 'polish' else 'Removes generated output' }} |
| `native-build` | {{ 'Buduje przy użyciu lokalnej instalacji TeX' if cookiecutter.language == 'polish' else 'Builds with a local TeX installation' }} |
| `help` | {{ 'Pokazuje wszystkie cele' if cookiecutter.language == 'polish' else 'Lists every target' }} |

{% if cookiecutter.language == 'polish' -%}
Silnik wskazuje zmienna `ENGINE`, nazwę obrazu zmienna `IMAGE`.

GitHub Actions buduje dokument automatycznie tylko po pushu na `main`
i publikuje go w wydaniu `latest`. Tag `v*` tworzy wydanie wersjonowane.
Inne gałęzie, np. z pull requestów, budujesz na żądanie przyciskiem
**Run workflow** w zakładce Actions albo `gh workflow run build.yaml --ref <gałąź>`.
{%- else -%}
Select the engine with the `ENGINE` variable and the image name with `IMAGE`.

GitHub Actions builds automatically only on pushes to `main`, publishing the
draft in the `latest` release. A `v*` tag creates a versioned release. Other
branches, such as pull request branches, build on demand with **Run workflow**
in the Actions tab or `gh workflow run build.yaml --ref <branch>`.
{%- endif %}

---

{{ 'Wygenerowano z' if cookiecutter.language == 'polish' else 'Generated from' }}
[cookiecutter-latex-article](https://github.com/John15321/cookiecutter-latex-article).
