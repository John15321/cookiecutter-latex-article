IMAGE ?= localhost/{{ cookiecutter.project_slug }}:latest
ENGINE ?= $(shell command -v podman >/dev/null 2>&1 && echo podman || (command -v docker >/dev/null 2>&1 && echo docker))
VOLUME_LABEL := $(if $(filter Linux,$(shell uname -s)),:z)
USER_FLAGS = $(if $(filter podman,$(notdir $(ENGINE))),--userns=keep-id,--user $(shell id -u):$(shell id -g))
# SyncTeX needs the same source paths inside the container and in the editor.
RUN = $(ENGINE) run --rm $(USER_FLAGS) --env HOME=/tmp --env TEXMFVAR=/tmp/texmf-var --volume "$(CURDIR):$(CURDIR)$(VOLUME_LABEL)" --workdir "$(CURDIR)"
LATEXMK = latexmk

.DEFAULT_GOAL := build
.PHONY: build pdf setup image image-rebuild ensure-image require-engine watch preview \
        shell clean artifacts lint test ci-build ci-artifacts help \
        native-build native-watch native-preview native-clean native-artifacts \
        native-lint native-test

## Build the document PDF in a container, creating the image if needed.
build: ensure-image
	$(RUN) "$(IMAGE)" $(MAKE) --no-print-directory native-build

pdf: build

## Build or update the LaTeX toolchain image.
image: require-engine
	$(ENGINE) build --tag "$(IMAGE)" --file Containerfile .

setup: image

## Rebuild the toolchain without cached layers.
image-rebuild: require-engine
	$(ENGINE) build --no-cache --pull --tag "$(IMAGE)" --file Containerfile .

require-engine:
	@test -n "$(ENGINE)" || { echo "error: Podman or Docker is required." >&2; exit 1; }
	@$(ENGINE) info >/dev/null

ensure-image: require-engine
	@$(ENGINE) image inspect "$(IMAGE)" >/dev/null 2>&1 || $(MAKE) --no-print-directory image

## Rebuild on save; open the PDF in a viewer that reloads it.
watch: ensure-image
	$(RUN) --init "$(IMAGE)" $(MAKE) --no-print-directory native-watch

## Open the built PDF in the default viewer.
preview: build
	xdg-open build/main.pdf

## Open an interactive shell in the build container.
shell: ensure-image
	$(RUN) -it "$(IMAGE)" bash

## Remove generated build and distribution outputs.
clean:
	$(MAKE) --no-print-directory native-clean

## Build, verify and copy the PDF for distribution.
artifacts: ensure-image
	$(RUN) "$(IMAGE)" $(MAKE) --no-print-directory native-artifacts

## Check LaTeX sources with ChkTeX.
lint: ensure-image
	$(RUN) "$(IMAGE)" $(MAKE) --no-print-directory native-lint

## Build, lint and verify the document.
test: ensure-image
	$(RUN) "$(IMAGE)" $(MAKE) --no-print-directory native-test

## Run a clean build and verification.
ci-build:
	$(MAKE) --no-print-directory clean
	$(MAKE) --no-print-directory test

## Run the CI checks and gather the PDF.
ci-artifacts: ci-build
	$(MAKE) --no-print-directory artifacts

## Build with a locally installed TeX Live and latexmk.
native-build:
	$(LATEXMK) main.tex

## Rebuild on save using the local TeX installation.
native-watch:
	$(LATEXMK) -pvc -view=none main.tex

native-preview: native-build
	xdg-open build/main.pdf

native-clean:
	$(RM) -r -- build artifacts

native-artifacts: native-test
	mkdir -p artifacts
	cp build/main.pdf artifacts/{{ cookiecutter.pdf_name }}.pdf

native-lint:
	chktex -q -n 1 main.tex

native-test: native-build native-lint
	test -s build/main.pdf
	pdfinfo build/main.pdf >/dev/null
	@if grep -E '(^!|undefined|There were multiply-defined labels|Overfull|No hyphenation patterns|Rerun to get)' build/main.log; then \
		echo "error: unresolved references or typesetting errors in build/main.log" >&2; \
		exit 1; \
	fi

## List available targets.
help:
	@awk 'BEGIN {FS = ":.*"} /^## / {help = substr($$0, 4)} /^[a-zA-Z0-9_-]+:/ && help {printf "  %-18s %s\n", $$1, help; help = ""}' $(MAKEFILE_LIST)
