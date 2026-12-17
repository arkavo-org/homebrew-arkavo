#!/usr/bin/env python3
"""Write a certark release's version and archive sums into Formula/certark.rb.

usage: update_certark_formula.py FORMULA VERSION SHA256SUMS
       update_certark_formula.py --current FORMULA

The first form fails, changing nothing, unless the version is bare semver,
SHA256SUMS has exactly one sum for each of the three archives, and the
formula has exactly one URL and sum for each. The second prints the version
the formula's URLs name.
"""

import re
import sys

TARGETS = (
    "aarch64-apple-darwin",
    "x86_64-unknown-linux-gnu",
    "aarch64-unknown-linux-gnu",
)
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
SUM_LINE = re.compile(r"([0-9a-f]{64}) [ *](\S+)")


def archive(version, target):
    return f"certark-{version}-{target}.tar.gz"


def sums_for(version, sums_text):
    """The sum of each archive, keyed by target."""
    found = {target: [] for target in TARGETS}
    for line in sums_text.splitlines():
        match = SUM_LINE.fullmatch(line)
        if not match:
            raise SystemExit(f"SHA256SUMS has a line that is not a sum: {line!r}")
        digest, name = match.groups()
        for target in TARGETS:
            if name == archive(version, target):
                found[target].append(digest)
    sums = {}
    for target, digests in found.items():
        if len(digests) != 1:
            raise SystemExit(
                f"SHA256SUMS has {len(digests)} sums for {archive(version, target)}, expected 1"
            )
        sums[target] = digests[0]
    return sums


def places(formula):
    """For each target, the match of its URL line and the sum line under it."""
    # Homebrew takes the last `url` and the last `sha256` it reads, so there
    # must be no others than the three pairs found below.
    for directive in ("url", "sha256"):
        count = len(re.findall(rf"^\s*{directive}[\s(]", formula, re.MULTILINE))
        if count != len(TARGETS):
            raise SystemExit(
                f"the formula has {count} `{directive}` lines, expected {len(TARGETS)}"
            )
    found = {}
    for target in TARGETS:
        pattern = re.compile(
            r'^(\s+url "https://github\.com/arkavo-org/registration-authority/releases/download/)'
            r"(?P<tag>[0-9.]+)(/certark-)(?P<name>[0-9.]+)(-"
            + re.escape(target)
            + r'\.tar\.gz"\n\s+sha256 ")(?P<sum>[0-9a-f]{64})(")$',
            re.MULTILINE,
        )
        matches = list(pattern.finditer(formula))
        if len(matches) != 1:
            raise SystemExit(
                f"the formula has {len(matches)} places for {target}, expected 1"
            )
        found[target] = matches[0]
    return found


def current_version(formula):
    """The one version the formula's URLs name."""
    versions = set()
    for match in places(formula).values():
        versions.update((match["tag"], match["name"]))
    if len(versions) != 1:
        raise SystemExit(f"the formula's URLs name more than one version: {sorted(versions)}")
    version = versions.pop()
    if not VERSION.fullmatch(version):
        raise SystemExit(f"the formula's version {version!r} is not MAJOR.MINOR.PATCH")
    return version


def rewrite(formula, version, sums):
    """The formula text with the version and the three sums replaced."""
    current_version(formula)
    # From the end, so earlier positions stay where they were found.
    for target, match in sorted(
        places(formula).items(), key=lambda item: item[1].start(), reverse=True
    ):
        replacement = (
            match.group(1) + version + match.group(3) + version + match.group(5)
            + sums[target] + match.group(7)
        )
        formula = formula[: match.start()] + replacement + formula[match.end() :]
    return formula


def main(argv):
    if len(argv) == 3 and argv[1] == "--current":
        with open(argv[2], encoding="utf-8") as handle:
            print(current_version(handle.read()))
        return
    if len(argv) != 4:
        raise SystemExit(__doc__)
    path, version, sums_path = argv[1:]
    if not VERSION.fullmatch(version):
        raise SystemExit(f"{version!r} is not a bare MAJOR.MINOR.PATCH version")
    with open(sums_path, encoding="ascii") as handle:
        sums = sums_for(version, handle.read())
    with open(path, encoding="utf-8") as handle:
        formula = handle.read()
    updated = rewrite(formula, version, sums)
    if current_version(updated) != version:
        raise SystemExit("the rewritten formula does not name the new version")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(updated)
    print(f"{path}: certark {version}")
    for target in TARGETS:
        print(f"  {target}  {sums[target]}")


if __name__ == "__main__":
    main(sys.argv)
