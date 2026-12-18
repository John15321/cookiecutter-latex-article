#!/usr/bin/env python3
"""Pre-generation hook: reject names that break paths, image tags or URLs."""

import re
import sys

SAFE_NAME = re.compile(r"^[a-z][a-z0-9-]*$")


def require_safe_name(prompt, value):
    if SAFE_NAME.match(value):
        return
    print(
        f"❌ Error: {prompt} '{value}' must start with a lowercase letter and "
        "contain only lowercase letters, digits and hyphens. Titles with "
        "diacritics or punctuation need an explicit project_slug."
    )
    sys.exit(1)


def main():
    require_safe_name("project_slug", "{{ cookiecutter.project_slug }}")
    require_safe_name("pdf_name", "{{ cookiecutter.pdf_name }}")


if __name__ == "__main__":
    main()
