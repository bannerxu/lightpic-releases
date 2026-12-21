cask "lightpic" do
  version "0.6.2"
  sha256 "56120b882468c0ae51157f2348d53c950952686350125dd56a73f606773c5f03"

  url "https://github.com/bannerxu/lightpic-releases/releases/download/v#{version}/LightPic_#{version}_aarch64.dmg"
  name "LightPic"
  desc "Batch image compressor, converter and resizer with before-and-after previews"
  homepage "https://github.com/bannerxu/lightpic-releases/"

  depends_on arch: :arm64

  app "LightPic.app"

  caveats <<~EOS
    LightPic uses an ad hoc signature and is not notarized by Apple.
    macOS may block the first launch.
  EOS
end
