cask "lightpic" do
  version "1.2.0"
  sha256 "d4edaac794fb774e648d1c87258d6a339eb0b27740c3a738c3f08db062908f80"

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
