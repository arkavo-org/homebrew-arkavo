# Homebrew Arkavo

Homebrew tap for [Arkavo Edge](https://github.com/arkavo-org/arkavo-edge).

## Installation

```bash
brew tap arkavo-org/homebrew-arkavo
brew install arkavo
```

## Updating

This formula is automatically updated when new releases are published to the main repository.

To manually update to the latest version:
```bash
brew update
brew upgrade arkavo
```

## Manual Formula Update

The formula is automatically updated via GitHub Actions when a new release is published. However, if you need to manually trigger an update:

1. Go to the [Actions tab](https://github.com/arkavo-org/homebrew-arkavo/actions)
2. Select "Update Formula" workflow
3. Click "Run workflow"
4. Enter the version number (e.g., "0.25.9")
5. Click "Run workflow"

## certark

[certark](https://github.com/arkavo-org/registration-authority#certark-acme-client-for-merkle-tree-certificates) is an ACME client for Merkle Tree Certificates, for macOS 27 or later on Apple silicon and for Linux on x86_64 and arm64 with glibc 2.36 or later (Debian 12, Ubuntu 24.04). The release build guarantees that floor; the binaries built so far need only 2.34.

The formula holds a placeholder (version 0.0.0) until the first release that contains `certark`; the installs below work after the "Update certark formula" workflow has written that release into it.

In one step, with the full name. Homebrew adds the tap and trusts this one formula:

```bash
brew install arkavo-org/arkavo/certark
certark --version
```

Or add the tap and trust it, after which the short name works for `certark` and for everything else in the tap:

```bash
brew tap arkavo-org/arkavo
brew trust arkavo-org/arkavo
brew install certark
```

With Homebrew 7.0 (tried with 7.0.21), adding a tap is not enough for the short name: without `brew trust`, `brew install certark` answers "Refusing to load formula ... from untrusted tap".

`Formula/certark.rb` installs the prebuilt binary from a release of [arkavo-org/registration-authority](https://github.com/arkavo-org/registration-authority). The "Update certark formula" workflow asks for that repository's latest release every six hours. It changes the formula only for an immutable, bare `MAJOR.MINOR.PATCH` release that is neither a draft nor a prerelease, after `gh attestation verify` has accepted `SHA256SUMS` and each of the three archives as built for that tag, from the commit the tag names, by the revision of the release workflow that commit pins, and after each archive matches its one line in `SHA256SUMS`. It needs no secret: the release pipeline holds no credential for this repository. To update by hand, run the workflow from the Actions tab, with a version or with none for the latest release.

## License

Apache-2.0
EOF < /dev/null