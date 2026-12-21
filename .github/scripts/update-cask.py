"""只接受公开仓库最新正式版，并在更新前比对 DMG、GitHub 摘要和校验清单。"""

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory


def update(release, cask):
    tag = release['tag_name']
    if release['draft'] or release['prerelease'] or not re.fullmatch(r'v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}', tag):
        raise ValueError('只允许正式版本标签')
    version = tag[1:]
    text = cask.read_text()
    current, = re.findall(r'^  version "([0-9]+\.[0-9]+\.[0-9]+)"$', text, re.M)
    old_hash, = re.findall(r'^  sha256 "([a-f0-9]{64})"$', text, re.M)
    if tuple(map(int, version.split('.'))) < tuple(map(int, current.split('.'))):
        raise ValueError('拒绝降级')

    dmg = f'LightPic_{version}_aarch64.dmg'
    asset, = [a for a in release['assets'] if a['name'] == dmg and a['size'] > 0]
    base = f'https://github.com/bannerxu/lightpic-releases/releases/download/{tag}/'
    with TemporaryDirectory() as tmp:
        for name in (dmg, 'SHA256SUMS.txt'):
            subprocess.run(['curl', '-fsSL', '--retry', '3', '--max-time', '180',
                            '-o', name, base + name], cwd=tmp, check=True)
        data = (Path(tmp) / dmg).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        checksums = (Path(tmp) / 'SHA256SUMS.txt').read_text().splitlines()
    if (len(data) != asset['size'] or asset['digest'] != f'sha256:{digest}'
            or f'{digest}  {dmg}' not in checksums):
        raise ValueError('安装包大小或 SHA-256 校验失败')
    if version == current and digest != old_hash:
        raise ValueError('同一版本的安装包发生变化，请人工核对')
    cask.write_text(text.replace(f'version "{current}"', f'version "{version}"')
                    .replace(old_hash, digest))
    print(f'LightPic {tag}: {digest}')


if __name__ == '__main__':
    update(json.load(sys.stdin), Path('Casks/lightpic.rb'))
