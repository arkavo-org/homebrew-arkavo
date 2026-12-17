class Certark < Formula
  desc "ACME client for Merkle Tree Certificates"
  homepage "https://github.com/arkavo-org/registration-authority"
  license "Apache-2.0"

  # Placeholder until the first release that contains certark: version 0.0.0
  # and the zero sums below are replaced by .github/workflows/update-certark.yml,
  # which writes the version into the three URLs and the sum under each.

  on_macos do
    # The release binary has a minimum of macOS 27. There is no build for Intel
    # Macs, so there is no URL for one and Homebrew refuses the formula there.
    depends_on macos: :golden_gate

    on_arm do
      url "https://github.com/arkavo-org/registration-authority/releases/download/0.0.0/certark-0.0.0-aarch64-apple-darwin.tar.gz"
      sha256 "0000000000000000000000000000000000000000000000000000000000000000"
    end
  end

  on_linux do
    on_intel do
      url "https://github.com/arkavo-org/registration-authority/releases/download/0.0.0/certark-0.0.0-x86_64-unknown-linux-gnu.tar.gz"
      sha256 "0000000000000000000000000000000000000000000000000000000000000000"
    end
    on_arm do
      url "https://github.com/arkavo-org/registration-authority/releases/download/0.0.0/certark-0.0.0-aarch64-unknown-linux-gnu.tar.gz"
      sha256 "0000000000000000000000000000000000000000000000000000000000000000"
    end
  end

  def install
    bin.install "certark"
  end

  test do
    assert_match "certark #{version}", shell_output("#{bin}/certark --version")
  end
end
