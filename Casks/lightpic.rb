cask "lightpic" do
  version "1.0.0"
  sha256 "2a95198395c7752620a31b6284b6d24cc20c70159e9331a179f4b97606203846"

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
