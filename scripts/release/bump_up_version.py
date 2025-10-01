"""Bump up version for all projects in the workspace."""

import logging
import re
import subprocess
from argparse import Namespace
from pathlib import Path

import packaging.version
import tomli

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.addHandler(logging.StreamHandler())

ROOT_PATH = subprocess.run(
    ["git", "rev-parse", "--show-toplevel"], check=True, capture_output=True, text=True
).stdout.strip()


def parse_args() -> Namespace:
    """Parse arguments."""
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--major", action="store_true", help="Bump up major version")
    parser.add_argument("--minor", action="store_true", help="Bump up minor version")
    parser.add_argument("--micro", action="store_true", help="Bump up micro version")
    parser.add_argument("--additional-tag", type=str, help="Additional tag")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--release-branch", action="store_true", help="Create release branch")

    return parser.parse_args()


def check_git_status():
    """Check if git working directory is clean."""
    git_status = subprocess.run(
        ["git", "status", "--porcelain"], check=True, capture_output=True, text=True
    ).stdout.strip()
    if git_status:
        logger.error("Git working directory is not clean. Please commit or stash your changes.")
        exit(1)


def bump_up_version(
    version: str, major: bool = False, minor: bool = False, micro: bool = False, additional_tag: str = ""
) -> str:
    """Bump up version.

    Args:
        version(str): Current version
        major(bool): Whether to bump up major version
        minor(bool): Whether to bump up minor version
        micro(bool): Whether to bump up micro version
        additional_tag(str): Additional tag
    Returns:
        str: New version
    """
    current_version = packaging.version.parse(version)

    # Extract current version components
    current_major = current_version.major
    current_minor = current_version.minor
    current_micro = current_version.micro

    # Calculate new version numbers
    if major:
        new_major = current_major + 1
        new_minor = 0
        new_micro = 0
    elif minor:
        new_major = current_major
        new_minor = current_minor + 1
        new_micro = 0
    elif micro:
        new_major = current_major
        new_minor = current_minor
        new_micro = current_micro + 1
    else:
        new_major = current_major
        new_minor = current_minor
        new_micro = current_micro

    tag_str = f"{new_major}.{new_minor}.{new_micro}"
    if additional_tag:
        tag_str += f"{additional_tag}"

    parsed_version = packaging.version.parse(tag_str)
    logger.info(f"Parsed version: {parsed_version}")
    logger.info(
        f"Base version: {parsed_version.base_version}, Pre: {parsed_version.pre}, Post: {parsed_version.post}, Local: {parsed_version.local}, Dev: {parsed_version.dev}"
    )
    return tag_str


def release_branch(version: str):
    """Release branch.

    Args:
        version(str): Version of monorepo.
    """
    tag_str = f"v{version}"
    release_branch_name = f"release/{tag_str}"

    subprocess.run(["git", "checkout", "-b", release_branch_name], check=True)

    subprocess.run(["git", "add", "pyproject.toml"], check=True)
    subprocess.run(["git", "commit", "--allow-empty", "-m", f"Bump up version to {version} for release"], check=True)

    subprocess.run(["git", "push", "origin", release_branch_name], check=True)

    logger.info(f"Created release branch: {release_branch_name}")


if __name__ == "__main__":
    check_git_status()
    args = parse_args()
    # Only one of --major, --minor, --micro can be set
    if sum([args.major, args.minor, args.micro is not None]) > 1:
        logger.error("Only one of --major, --minor, --micro can be set")
        exit(1)

    pyproject_path = Path(ROOT_PATH) / "pyproject.toml"
    pyproject = tomli.load(pyproject_path.open("rb"))

    current_version = pyproject["project"]["version"]

    new_version = bump_up_version(current_version, args.major, args.minor, args.micro, args.additional_tag)
    new_parsed_version = packaging.version.parse(new_version)
    logger.info(f"{pyproject_path} {new_version}")

    # Read the original file as text to preserve formatting
    with open(pyproject_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Use regex to replace only the version field
    version_pattern = rf'(version\s*=\s*["\']){re.escape(current_version)}(["\'])'
    new_content = re.sub(version_pattern, rf"\g<1>{new_version}\g<2>", content)

    # Write back the modified content
    if not args.dry_run:
        with open(pyproject_path, "w", encoding="utf-8") as f:
            f.write(new_content)
    else:
        pass

    if not args.dry_run and args.release_branch:
        pyproject = tomli.load(pyproject_path.open("rb"))

        pyproject_new_version: str = pyproject["project"]["version"]

        release_branch(pyproject_new_version)
