<p align="center">
  <img src="assets/lightpic.png" width="76" height="76" alt="">
</p>
<h1 align="center">LightPic</h1>
<p align="center">
  <strong>先看画质，再批量压缩。</strong><br>
  在 macOS、Windows 和 Linux 上压缩图片、转换格式、调整尺寸。图片在本机处理，无需上传。
</p>
<p align="center">
  <a href="https://github.com/bannerxu/lightpic-releases/releases/latest"><strong>下载最新正式版</strong></a> ·
  <a href="https://lightpic.vercel.app/">产品官网</a> ·
  <a href="#快速上手">快速上手</a> ·
  <a href="https://github.com/bannerxu/lightpic-releases/releases">历史版本</a>
</p>

![LightPic 1.2.0 白灰工作台：按图片显示压缩结果和跳过原因](assets/queue.webp)

[到官网滑动对比压缩前后的画质](https://lightpic.vercel.app/#preview) · [Mac 图文安装指南](https://lightpic.vercel.app/mac-install/index.html)

## 1.2.0 更新

- 智能模式区分照片、图文混合、截图、渐变和透明图形，完整试压展示分类、置信度和实际编码策略。
- 工作台转格式后体积变大时默认跳过，显示原因与增幅，可单次选择「仍导出」。
- 支持单图参数、成品文件复制与拖出，App、独立 CLI、MCP 共用 JSON 配方。
- 文件夹监听支持绑定预设，多恢复点可分别续跑；静态 JPEG 输入上限为 8000 万像素，其余格式和输出仍有独立限制。
- 更新白灰界面、图片对比体验与安装指南，macOS 继续使用临时签名，未经 Apple 公证。

## 下载与安装

### Homebrew 安装（macOS · Apple 芯片）

首次安装时，添加 LightPic 的公开下载仓库作为软件源，再安装应用：

```sh
brew tap bannerxu/lightpic https://github.com/bannerxu/lightpic-releases.git
brew install --cask bannerxu/lightpic/lightpic
```

以后运行 `brew update && brew upgrade --cask lightpic` 更新，运行 `brew uninstall --cask lightpic` 卸载。

如果之前通过 DMG 手动安装，请先退出 LightPic，将「应用程序」中的 `LightPic.app` 移到废纸篓，再运行安装命令。不需要删除偏好设置。已通过 Homebrew 安装的用户直接升级即可。

### 手动安装

打开[最新正式版下载页](https://github.com/bannerxu/lightpic-releases/releases/latest)，在 **Assets** 中选择对应的文件。下表中的 `<版本>` 代表实际版本号。

| 系统 | 安装包 | 安装方式 |
| --- | --- | --- |
| macOS · Apple 芯片 | `LightPic_<版本>_aarch64.dmg` | 打开磁盘映像，将 LightPic 拖入「应用程序」 |
| Windows · x64 | `LightPic_<版本>_x64-setup.exe` | 双击安装包，按向导完成安装 |
| Ubuntu · amd64 | `LightPic_<版本>_amd64.deb` | 在下载目录运行 `sudo apt install ./LightPic_<版本>_amd64.deb`，请替换版本号 |

可使用同一版本的 `SHA256SUMS.txt` 核对手动下载的文件。Homebrew 会自动校验 DMG 的 SHA-256。两种方式使用同一份 macOS 安装包，尚未通过 Apple 公证，首次打开时系统可能拦截。

## 快速上手

1. **添加图片。** 拖入一张图片或整个文件夹。刚截完图？按 `⌘ V`（Windows / Linux 用 `Ctrl + V`）直接粘贴。
2. **先试压一张。** 初次使用默认开启「智能模式」。点击缩略图，等完整试压结束，再拖动分隔线，或切换到「并排」同步缩放。试压不会在输出目录生成文件。
3. **批量导出。** 在底栏确认保存位置，点击「开始压缩」。只想处理其中几张？勾选后点击「导出选中」即可。结果另存，不覆盖原图。

在队列里可以搜索文件名、筛选状态、按文件大小或节省率排序。处理到一半可以暂停、继续。完成后打开「批次详情」，查看节省了多少空间，或按原因重试未导出的图片。

## 按用途选择设置

打开底栏的「更多设置」，就能调整压缩模式、输出格式和尺寸。常用组合可以保存为预设，下次直接套用。

| 想做什么 | 怎么设置 |
| --- | --- |
| 一起压缩照片和截图 | 用「智能模式」。它会根据画面内容调整 JPEG 和 WebP 的编码方式，尽量保留截图中彩色文字和细线的边缘。PNG 不做有损降色。 |
| 手动控制画质和体积 | 选「均衡」拖动质量滑块，或选「极致」尝试进一步减小文件。需要无损编码时选「无损」，原格式 JPEG 会跳过。 |
| 把报名照压到 200 KB 以内 | 选「指定大小」→ `200 KB`。默认保留分辨率；如果允许缩图，可勾选「必要时等比缩小图片」。仍然超限的文件不会写入。 |
| 把手机照片转成网页配图 | 将 HEIC 照片转成 JPEG 或 WebP，在「尺寸与元数据」里把最长边设为 `1600 px`，批量等比缩小。 |
| 把透明图标放到白底上 | 选择「转为 JPEG」→「JPEG 透明区域」→「填充白色」。也能自定义底色。想保留透明度，改用 PNG 或 WebP。 |
| 分享照片前清理位置信息 | 在「EXIF 信息」里选「保留 EXIF，移除 GPS」。该选项只过滤标准 GPS 标签，敏感照片建议选「移除全部 EXIF」。 |
| 整理多层文件夹 | 勾选「保留导入文件夹结构」，在偏好设置里用 `{date}_{index}_{name}` 等模板统一命名。同名文件默认自动编号。 |

## 常见问题

<details>
<summary><strong>支持哪些图片格式？</strong></summary>

静态图片支持 JPEG、PNG、WebP、HEIC / HEIF、AVIF，可保留原格式或转为 JPEG、PNG、WebP、HEIC、AVIF。HEIC / HEIF 和 AVIF 按 8 位 sRGB 处理，不保留 HDR 信息。

GIF 可优化、缩放或转换为动态 WebP；动态 WebP 可压缩和缩放，APNG 可无损优化、缩放或转为动态 WebP。动图最多 2000 帧、累计 2.56 亿像素。

</details>

<details>
<summary><strong>导出的图片保存在哪里？</strong></summary>

单独导入图片后，压缩结果默认保存到原图旁的 `LightPic-output` 文件夹。粘贴的图片默认保存到系统「图片」目录下的 `LightPic-output`。可以在底栏更改保存位置，也可以在「更多设置」里点击「定位结果」。

只想把图片贴到聊天窗口或文档里？完成试压或导出后，点击「复制结果」即可。复制的是图片像素，动图只复制首帧。

</details>

<details>
<summary><strong>为什么有些图片显示「未导出」？</strong></summary>

保留原格式且未调整尺寸或元数据时，如果压缩后没有变小，LightPic 会跳过这张图。工作台转格式后体积变大时也会默认跳过，可查看原因和增幅，再决定是否单次「仍导出」。指定大小后仍超限、透明图转 JPEG 时未选择底色，需要按文件行的提示调整设置。

</details>
