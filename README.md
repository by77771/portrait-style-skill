# Portrait Style Skill

![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-A63A2E?style=flat-square)
![Version](https://img.shields.io/badge/version-0.2.1-E8825A?style=flat-square)
![Language](https://img.shields.io/badge/docs-中文%20%2F%20English-E3B44C?style=flat-square)
![Commercial license](https://img.shields.io/badge/商用-需授权-555555?style=flat-square)

一个面向成年男士写真的引导式 Codex Skill。你只需要给一张自拍，它会一步一步带你完成照片检查、风格选择、皮肤与发型设置、方案确认、成片生成和返修。

你不需要会写提示词，也不需要懂摄影参数。Skill 会自动处理身份锁定、痘印与斑点清理、发型重做、头身比例、抠图白边、姿势、手部和光影融合。

> 想先看效果：打开 [21 种风格样式库](https://by77771.github.io/portrait-style-skill/gallery.html)，每张卡片都附完整提示词，点一下就能复制。

## 第一次使用：跟着这 6 步做

### 第 1 步：安装 Skill

有两种方式，任选一种。

#### 方式 A：下载 ZIP，双击安装

1. 在 GitHub 页面打开 **Releases**。
2. 下载 `portrait-style-skill.zip`。
3. 解压文件。
4. macOS 双击 `install-macos.command`。
5. Windows 双击 `install-windows.bat`。
6. 安装完成后退出 Codex，再重新打开。

重新打开后新建对话，输入 `$portrait-style-skill`。如果看到 `第 1/6 步｜准备原图`，说明安装成功。Codex 没有识别 Skill 时先完全退出再打开一次，仍然无效就改用 ZIP 双击安装。

如果你下载的是仓库源码，不在 Releases 里，解压后进入 `installers/`，双击对应系统的安装文件。

#### 方式 B：Codex 插件市场

仓库发布后，复制下面两条命令执行：

```bash
codex plugin marketplace add by77771/portrait-style-skill
codex plugin add portrait-style-skill@portrait-style
```

安装完成后，Codex 插件列表会显示 **Portrait Style**。

### 第 2 步：准备一张自拍

照片只负责锁定“你是谁”。发型、衣服、姿势、场景和光线都可以重新生成。

尽量满足：

- 正脸看镜头。
- 光线均匀，不逆光。
- 没有帽子、口罩、手或其他物体遮脸。
- 不使用明显瘦脸、磨皮、假睫毛或换脸滤镜。
- 画面清楚，脸不要因为广角自拍而严重变形。
- 有轻微侧脸也可以，但两只眼睛和完整轮廓要看得清。

照片不够好时，Skill 会告诉你具体怎么补拍，不会直接套一张模板脸。

### 第 3 步：开始一次新对话

在 Codex 中新建对话，点图片按钮上传自拍，然后输入：

```text
使用 $portrait-style-skill
```

Skill 会一次只问一个问题，并在每条消息开头显示当前进度，例如：

```text
第 1/6 步｜准备原图
```

### 第 4 步：选择你想要的输出

Skill 会先问你想要哪一种：

1. 直接生成成片。
2. 只反推详细提示词。
3. 先看提示词，再生成成片。

新手建议选择第 1 种。想学习别人如何复现时选择第 3 种。

### 第 5 步：选择风格与精修

没有指定风格时，Skill 会给出 7 个常用入口：

1. 正式头肩。
2. 暗黑西装。
3. 黑白桌边。
4. 冷蓝车库。
5. 红椅撞色。
6. 蓝调海边。
7. 都市夜景。

直接回复编号即可。想要其他风格时，可以说名称、描述，或者再附一张参考图。

随后 Skill 会默认采用：

- 商业写真级精修。
- 明显清理痘印、斑点和泛红。
- 保留毛孔、骨骼阴影和本人脸型。
- 根据风格重新设计发型。
- 自然成人头肩与头身比例。
- 没有大头小肩、抠图白边、错误手指和悬浮人物。

系统只会先问一个简单问题：“发型可以按这个风格重新设计吗？”想保留原发型时回复“保留原发型”。想要更自然或更强美化时主动说“自然精修”或“更强美化”。

### 第 6 步：确认方案、生成、返修

Skill 会先用几行文字说明：

- 服装和场景。
- 姿势和画幅。
- 光线和色调。
- 皮肤与发型规则。

确认后输入“生成”即可。

看到成片后，你可以选择继续修改：

```text
皮肤再干净一点，但保留毛孔。
```

```text
头再小一点，多带一点肩膀和上身。
```

```text
发型换成三七侧分，别改脸。
```

```text
人物边缘像抠图，重新融合头发、肩线和环境光。
```

Skill 会一次只修最主要的问题，避免每轮把脸和构图全部重做。

## 完整对话示例

```text
你：［上传清晰自拍］
你：使用 $portrait-style-skill

Skill：第 1/6 步｜准备原图
        这张照片是正脸，五官清楚，可以继续。

Skill：第 2/6 步｜选择输出
        要直接生成、只给提示词，还是先看提示词再生成？

你：直接生成

Skill：第 3/6 步｜选择风格
        1 正式头肩，2 暗黑西装，3 黑白桌边，4 冷蓝车库，
        5 红椅撞色，6 蓝调海边，7 都市夜景。回复编号即可。

你：4

Skill：第 4/6 步｜美化与发型
        默认做商业写真级精修，明显清理痘印和斑点，
        根据冷蓝车库风格更换精神发型。需要指定吗？

你：就用默认

Skill：第 5/6 步｜方案确认
        黑色西装、车库全身、冷蓝光、自然头身比例。
        按这个方案生成吗？

你：生成

Skill：第 6/6 步｜成片
        ［生成结果］
        要再修皮肤、发型、头身比例、姿势，还是保留这一张？
```

## 使用参考图的正确方式

同时上传两张图，并说清楚哪张是本人：

```text
第一张是我本人，第二张是风格参考。
使用 $portrait-style-skill，把第二张的服装、姿势、场景和光线
应用到我身上。保留我的五官，不要复制第二张人物的脸。
```

参考图负责“怎么拍”，自拍负责“这个人是谁”。

## 只想要提示词

上传自拍后输入：

```text
使用 $portrait-style-skill，只反推一组可以直接放进生图工具的中文提示词，
风格是黑白桌边。皮肤要明显干净，发型可以换，头身比例要自然。
```

Skill 会交付完整提示词，并说明要把提示词和本人自拍一起提交给支持参考图编辑的工具。

## 21 类实测风格

| ID | 风格 | 特征 |
| --- | --- | --- |
| `noir` | 暗黑西装 | 黑灰电影肖像 |
| `curtain` | 窗帘侧光 | 黑白桌边肖像 |
| `cyber` | 冷蓝车库 | 全身电影镜头 |
| `avant` | 前卫时装 | 高反差黑白编辑大片 |
| `bluefire` | 蓝调海边 | 火光电影人像 |
| `snowturtleneck` | 雪点高领 | 低光静默肖像 |
| `umbrella` | 黑衣持伞 | 影棚全身构图 |
| `armchair` | 暗调主人位 | 椅中坐姿肖像 |
| `formal` | 正式头肩 | 西装白衬衫大片 |
| `vintage` | 复古胶片 | 雕塑感衬衫肖像 |
| `redchair` | 红椅撞色 | 杂志编辑感 |
| `rain` | 雨夜长街 | 伞下电影主角 |
| `cafe` | 咖啡馆桌边 | 黑白叙事大片 |
| `shadow` | 硬光投影 | 水泥墙留白 |
| `sunlight` | 百叶日光 | 暖阴影室内时尚 |
| `neon` | 霓虹双色 | 赛博夜场肖像 |
| `bluewall` | 纯蓝棚拍 | 广告感时装背景 |
| `denim` | 浅蓝牛仔 | 清爽生活方式 |
| `urban` | 都市夜景 | 黑车街拍与电影光源 |
| `close` | 黑白近景 | 手部造型特写 |
| `multi` | 多套造型 | 一次自拍生成连续大片 |

完整场景、服装、镜头、光线、后期和实测提示词在 [`references/styles.json`](codex/skills/portrait-style-skill/references/styles.json)。

样式库网页里每一类都有成片和可直接复制的提示词，不想翻 JSON 就直接看网页。

## 常见问题

**成片不像本人怎么办？**  
回复“脸不像，加强眼型眼距、鼻唇和下颌的本人特征”，Skill 会优先修身份，不再改变服装和场景。

**皮肤还是不够干净怎么办？**  
回复“明显清理痘印、斑点和泛红，但保留毛孔和真实脸型”，不要只说“磨皮”，否则容易变成塑料脸。

**发型一直和自拍一样怎么办？**  
明确说出分线、刘海、长度和轮廓，例如“两侧剪短，顶部蓬松，三七侧分，额头露出”。

**头还是很大怎么办？**  
回复“镜头后退，带更多肩膀和上身，肩宽约两个半头宽，正常成人头身比例”。

**边缘像抠图怎么办？**  
回复“让头发、肩线和服装边缘接受同一方向的环境光，补充接触阴影和背景色反射，去掉白边”。

**想要同一个人的另一套风格怎么办？**  
在同一对话中回复“沿用这张脸和身份锚点，换第 5 套红椅撞色”。

## 维护者：发布到 GitHub

不需要改代码：

1. 在 GitHub 新建仓库，名称填 `portrait-style-skill`，选择 Public。
2. 上传本文件夹内的全部内容，保持 `.agents`、`.github` 和 `codex` 目录结构。
3. 进入 **Releases**，选择 **Draft a new release**。
4. 标签填 `v0.2.1`，发布。
5. GitHub Actions 会自动验证并生成 `portrait-style-skill.zip` 附件。

如果网页上传时看不到点开头的隐藏文件夹，使用 GitHub Desktop 上传整个项目目录，或者把仓库地址和本目录路径交给 Codex 代为推送。

如果使用其他 GitHub 用户名或仓库名，把 `codex/.codex-plugin/plugin.json` 里的链接和 README 中的安装命令替换成实际地址。

## 项目结构

```text
.agents/plugins/marketplace.json     Codex 插件市场清单
codex/.codex-plugin/plugin.json      插件信息
codex/skills/portrait-style-skill/   可独立安装的引导式 Skill
gallery.html                         21 种风格样式库，可直接复制提示词
installers/                          macOS / Windows 双击安装器
scripts/                             验证与打包脚本
dist/portrait-style-skill.zip        可直接下载的 Skill 包
```

## 本地检查

```bash
python3 scripts/validate_repository.py
python3 scripts/package_skill.py
```

## 许可与图片

提示词、文档、图片、脚本和安装器使用 [CC BY-NC 4.0](LICENSE)（署名—非商业性使用 4.0 国际）：个人、学习、研究和其他非营利用途免费，使用请署名「赛博菩萨」并注明仓库地址；商业用途需要单独授权，见 [COMMERCIAL.md](COMMERCIAL.md)。人物照片及其肖像权由上传者自行处理。除 `gallery.html` 演示页外，仓库不包含开发阶段的测试自拍、生成成片或第三方参考作品。

