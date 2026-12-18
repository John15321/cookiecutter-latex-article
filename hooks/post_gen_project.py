#!/usr/bin/env python3
"""Post-generation hook: drop unused files and print next steps."""

import os
import shutil


def remove_license_if_unwanted():
    if "{{ cookiecutter.license }}" == "None":
        os.remove("LICENSE")


def check_container_engine():
    for engine in ("podman", "docker"):
        if shutil.which(engine):
            print(f"✅ Found container engine: {engine}")
            return
    print(
        "⚠️  No container engine found. Install Podman "
        "(Fedora: sudo dnf install podman) or Docker to run 'make build', "
        "or use 'make native-build' with a local TeX Live."
    )


def main():
    remove_license_if_unwanted()
    check_container_engine()
    print("\n📋 Next steps:")
    print("  cd {{ cookiecutter.project_slug }}")
    print("  make build    # first run builds the TeX Live image, then build/main.pdf")
    print("  make test     # build, ChkTeX, unresolved references and overfull boxes")
    print("  make help     # every target")


if __name__ == "__main__":
    main()
