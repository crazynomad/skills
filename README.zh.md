# Green Train Skills

[English](./README.md) | 中文

[绿皮火车](https://www.youtube.com/channel/UCJhUtNsR5pvU_gWWkxxUXUQ)出品的 Agent 技能合集，涵盖媒体处理、文件管理和本地 AI。通过简单的 AI 指令即可完成复杂操作。

## 视频教程

| 视频 | 涉及技能 | 时长 |
|------|----------|------|
| [0 基础 AI 挑战：4000+ 份 PPT 变身个人知识库](https://youtu.be/lGRbMZw23ic) | disk-cleaner, file-organizer, doc-mindmap | 17:30 |
| [Vibe Coding 极限挑战：两句话写出播客下载 Skills](https://youtu.be/zaj9ouF7VFQ) | podcast-downloader | 10:55 |

## 前置要求

- Python 3.10+ 环境
- `disk-cleaner`、`file-organizer`、`file-master` 仅限 macOS

## 安装

### 快速安装（推荐）

```bash
npx skills add crazynomad/skills
```

### 注册插件市场

在 Claude Code 中运行：

```bash
/plugin marketplace add crazynomad/skills
```

### 安装技能

**方式一：通过浏览界面**

1. 选择 **Browse and install plugins**
2. 选择 **greentrain-skills**
3. 选择要安装的插件
4. 选择 **Install now**

**方式二：直接安装**

```bash
# 安装指定插件
/plugin install greentrain-media@greentrain-skills
/plugin install greentrain-files@greentrain-skills
/plugin install greentrain-planning@greentrain-skills
/plugin install greentrain-dev@greentrain-skills
```

**方式三：告诉 Agent**

直接告诉 Claude Code：

> 请帮我安装 github.com/crazynomad/skills 中的 Skills

### 可用插件

| 插件 | 说明 | 包含技能 |
|------|------|----------|
| **greentrain-media** | 视频生成/下载、播客下载、PDF 转换、标题生成、语音合成/识别、视觉化 PPT 生成 | [atlas-video](#atlas-video), [pdf-to-images](#pdf-to-images), [podcast-downloader](#podcast-downloader), [srt-title-generator](#srt-title-generator), [tts](#tts), [twitter-downloader](#twitter-downloader), [visual-deck](#visual-deck), [visual-slides](#visual-slides), [youtube-downloader](#youtube-downloader) |
| **greentrain-files** | macOS 磁盘清理、文件整理、文档智能 | [file-master](#file-master), [disk-cleaner](#disk-cleaner), [file-organizer](#file-organizer), [doc-mindmap](#doc-mindmap) |
| **greentrain-planning** | PPT 方法论：先想清楚再开 PowerPoint。PPT 分类、研究型立论、故事线评审 | [ppt-classify](#ppt-classify), [ppt-research-setup](#ppt-research-setup), [ppt-narrative-review](#ppt-narrative-review) |
| **greentrain-perspectives** | 人物思维框架顾问，由女娲造人（nuwa-skill）蒸馏 | [jordan-peterson-perspective](#jordan-peterson-perspective) |
| **greentrain-dev** | GitHub backlog 治理：issue 分诊、ready 队列、看板漂移修复 | [backlog-manager](#backlog-manager) |

更多详情请访问 **https://skills.sh/docs**。

## 可用技能

技能分为五大类：

### 文件管理（macOS）

#### file-master

Mac 文件管理大师 - 纯提示编排技能，将 disk-cleaner、file-organizer、doc-mindmap 串成 **「清 → 理 → 知」** 三阶段工作流，一次搞定 Mac 文件管理。实测释放 120GB 磁盘空间、整理 1600+ 文件、将 4000+ 份 PPT 转为可检索知识库。（[观看完整演示](https://youtu.be/lGRbMZw23ic)）

三个阶段：
| 阶段 | 名称 | 说明 |
|------|------|------|
| 阶段一 | 清 | 使用 disk-cleaner 清理磁盘 |
| 阶段二 | 理 | 使用 file-organizer 整理文件 |
| 阶段三 | 知 | 使用 doc-mindmap 分析文档 |

> 仅在用户需要多阶段组合操作时触发，单一任务请直接使用对应技能。

#### disk-cleaner

Mac 智能磁盘清理助手，基于 [Mole](https://github.com/tw93/Mole) 打造。支持三档清理策略、白名单保护、分类报告和成就页面。实测清理浏览器缓存、应用缓存、系统日志、包管理器等，释放超过 106GB 磁盘空间。

```bash
# 检查环境
python disk-cleaner/scripts/mole_cleaner.py --check

# 预览可清理项目
python disk-cleaner/scripts/mole_cleaner.py --preview

# 带 HTML 报告的预览
python disk-cleaner/scripts/mole_cleaner.py --preview --html

# 选择档位清理（air/pro/max）
python disk-cleaner/scripts/mole_cleaner.py --clean --tier air --confirm
python disk-cleaner/scripts/mole_cleaner.py --clean --tier pro --confirm
python disk-cleaner/scripts/mole_cleaner.py --clean --tier max --confirm

# 管理白名单
python disk-cleaner/scripts/mole_cleaner.py --whitelist --show
python disk-cleaner/scripts/mole_cleaner.py --whitelist --preset office
```

**清理档位**：
| 档位 | 说明 |
|------|------|
| `air` | 保守 - 仅系统缓存 |
| `pro` | 均衡 - 缓存 + 日志 + 临时文件 |
| `max` | 激进 - 所有可清理项 |

**依赖**：[Mole](https://github.com/tw93/Mole)（`brew install tw93/tap/mole`）

#### file-organizer

Mac 智能文件整理助手，专注整理下载文件夹中的办公文档。支持手动模式（智能文件夹）和自动模式（按类型分类），与 disk-cleaner 白名单联动。基于 macOS 原生能力（Finder 智能文件夹 + Spotlight），文件原地不动、无厂商锁定。实测整理 1600+ 文件。

```bash
# 手动模式 - 创建智能文件夹
python file-organizer/scripts/file_organizer.py --manual

# 自动模式 - 按类别整理
python file-organizer/scripts/file_organizer.py --auto

# 预览不移动
python file-organizer/scripts/file_organizer.py --auto --dry-run

# 查看/整理截图
python file-organizer/scripts/file_organizer.py --screenshots

# 查找大文件（默认 >100MB）
python file-organizer/scripts/file_organizer.py --large-files
python file-organizer/scripts/file_organizer.py --large-files --min-size 500
```

**模式**：
| 模式 | 说明 |
|------|------|
| `--manual` | 创建智能文件夹供手动整理 |
| `--auto` | 按类别自动整理文件 |
| `--screenshots` | 查看和整理截图 |
| `--large-files` | 查找超过阈值的大文件 |

**依赖**：macOS，Python 3.8+

#### doc-mindmap

文档智能整理助手 - 批量转换办公文档为 Markdown，通过本地 Ollama 模型生成摘要，三维度软链接分类（主题/用途/客户），零额外磁盘占用。所有 AI 处理通过 Ollama 在本地运行，文档不会离开你的电脑。实测处理 4000+ 份 PPT 和 14000+ 份 PDF。

```bash
# 预览文档 + 重复检测
python doc-mindmap/scripts/doc_converter.py ~/Documents/reports --preview

# 批量转换为 Markdown
python doc-mindmap/scripts/doc_converter.py ~/Documents/reports --convert --confirm

# 使用 Ollama 生成摘要
python doc-mindmap/scripts/doc_converter.py ~/Documents/reports --summarize

# 创建三维度软链接分类
python doc-mindmap/scripts/doc_converter.py ~/Documents/reports --organize

# 完整流程
python doc-mindmap/scripts/doc_converter.py ~/Documents/reports --convert --confirm --summarize --organize
```

**支持格式**：PDF、PPTX、DOCX、XLSX、XLS、CSV、HTML、EPUB、JSON、XML

**依赖**：
- [markitdown](https://github.com/microsoft/markitdown)：`pip install 'markitdown[all]'`
- [Ollama](https://ollama.com/)（可选，用于摘要）：`brew install ollama`

### 媒体处理

#### atlas-video

通过 Atlas Cloud 按需进行文生视频。标准库客户端只提交一次计费请求，使用有界 GET
重试轮询状态，验证 MP4 后下载到本地；现有 Google Flow 订阅工作流保持不变。

```bash
ATLASCLOUD_API_KEY=... python3 atlas-video/scripts/atlas_video.py \
  "电影感纸船漂过雨后水洼" \
  --duration 4 --resolution 480p --output ./out/boat.mp4
```

#### pdf-to-images

使用 ImageMagick 将 PDF 文件转换为高质量图片（PNG/JPG），适合提取幻灯片或生成预览图。

```bash
# 基础转换
python pdf-to-images/scripts/pdf_to_images.py "presentation.pdf"

# 指定输出目录
python pdf-to-images/scripts/pdf_to_images.py "document.pdf" -o ./output-images

# 高分辨率（300 DPI）
python pdf-to-images/scripts/pdf_to_images.py "document.pdf" -d 300

# JPEG 输出并设置质量
python pdf-to-images/scripts/pdf_to_images.py "document.pdf" -f jpg -q 90
```

**选项**：
| 选项 | 说明 | 默认值 |
|------|------|--------|
| `-o, --output` | 输出目录 | 同目录加 `-slides` 后缀 |
| `-d, --dpi` | 分辨率 DPI | 150 |
| `-f, --format` | png、jpg、tiff | png |
| `-q, --quality` | JPEG 质量 1-100 | 85 |
| `-p, --prefix` | 输出文件名前缀 | slide |

**依赖**：[ImageMagick](https://imagemagick.org/)（`brew install imagemagick`）

#### podcast-downloader

高效下载 Apple Podcasts 播客节目。支持 iTunes API 快速查询，内置 RSS 回退机制和元数据提取。诞生于一场 [Vibe Coding 挑战](https://youtu.be/zaj9ouF7VFQ) — 通过 Claude、Gemini、NotebookLM 三回合 AI 协作，逆向工程 Apple 播客 API 而成。

```bash
# 下载单集
python podcast-downloader/scripts/download_podcast.py "https://podcasts.apple.com/cn/podcast/id1711052890?i=1000744375610"

# 下载最新 5 集
python podcast-downloader/scripts/download_podcast.py "https://podcasts.apple.com/cn/podcast/id1711052890" -n 5

# 指定输出目录
python podcast-downloader/scripts/download_podcast.py "PODCAST_URL" -n 10 -o ./podcasts
```

**选项**：
| 选项 | 说明 | 默认值 |
|------|------|--------|
| `url` | Apple Podcast URL（必填） | - |
| `-n, --count` | 下载最新几集 | 全部（最多 200） |
| `-o, --output` | 输出目录 | 当前目录 |

**依赖**：`pip install requests feedparser`

#### srt-title-generator

分析 SRT 字幕文件，生成有吸引力的爆款视频标题。针对 YouTube、B 站、小红书等平台优化。

**工作流程**：读取 SRT 文件 > 提取文本 > 分析内容 > 生成平台专属标题

**输出格式**：为多个平台生成结构化标题：
| 平台 | 字数限制 |
|------|----------|
| YouTube | 最多 60 字符 |
| 小红书 | 最多 20 字符 |
| B 站 | 最多 80 字符 |
| 抖音 | 最多 55 字符 |

**依赖**：无（纯提示技能）

#### tts

Apple Silicon 本地语音合成（TTS）、语音识别（STT）和声音克隆工具，基于 [Vox CLI](https://github.com/3Craft/tts)（Qwen3-TTS + MLX）。所有处理完全在设备上运行，数据不会离开你的电脑。

```bash
# 文字转语音
python tts/scripts/vox_tts.py speak "你好，世界" --voice Chelsie -o ./output

# 带情感/风格指令
python tts/scripts/vox_tts.py speak "太不可思议了！" --instruct "excited" -o ./output

# 生成后立即播放
python tts/scripts/vox_tts.py speak "你好世界" --play

# 语音转文字
python tts/scripts/vox_tts.py transcribe recording.wav -o ./output

# 转录并生成 SRT 字幕
python tts/scripts/vox_tts.py transcribe recording.wav --subtitle srt -o ./output

# 从样本克隆声音
python tts/scripts/vox_tts.py clone "用克隆声音朗读" --ref sample.wav -o ./output

# 注册克隆声音以重复使用
python tts/scripts/vox_tts.py clone --ref sample.wav --register my-voice

# 用自然语言描述设计声音
python tts/scripts/vox_tts.py design "你好" --desc "温暖友好的女性声音" -o ./output

# 批量转换
python tts/scripts/vox_tts.py batch texts.txt --voice Chelsie -o ./output

# 列出可用声音
python tts/scripts/vox_tts.py voices
```

**选项（speak）**：
| 选项 | 说明 | 默认值 |
|------|------|--------|
| `-o, --output` | 输出目录 | 当前目录 |
| `-v, --voice` | 声音名称 | Chelsie |
| `-m, --model` | small、large、large-hq | small |
| `-s, --speed` | 语速倍率 | 1.0 |
| `-i, --instruct` | 情感/风格指令 | - |
| `--play` | 生成后播放 | - |
| `--subtitle` | 生成 srt 或 vtt 字幕 | - |

**依赖**：
- Apple Silicon Mac（M1/M2/M3/M4），macOS 13+
- [Vox CLI](https://github.com/3Craft/tts)：`pipx install /path/to/tts`

#### twitter-downloader

基于 `twmd` 的 X / Twitter 视频下载工具，无需 API Key，下载单条推文中的视频。

```bash
# 下载推文视频
python twitter-downloader/scripts/download_tweet.py "https://x.com/username/status/1234567890"

# 指定输出目录
python twitter-downloader/scripts/download_tweet.py "URL" -o ~/Downloads/twitter

# 只打印视频 URL（不下载）
python twitter-downloader/scripts/download_tweet.py "URL" --url-only
```

**选项**：
| 选项 | 说明 | 默认值 |
|------|------|--------|
| `url` | X/Twitter 帖子 URL（必填） | - |
| `-o, --output` | 输出目录 | 当前目录 |
| `-q, --quality` | 视频质量：best、1080、720、480 | best |
| `--url-only` | 只打印视频 URL，不下载 | - |
| `--cookies` | Cookies 文件路径（私密内容） | - |

**依赖**：[yt-dlp](https://github.com/yt-dlp/yt-dlp)：`pip install yt-dlp`

#### visual-deck

**v1.0 (2026-05-14)** — 绿皮火车的 deck 设计系统,落在 [open-slide](https://github.com/1weiho/open-slide) React 框架之上。包含两套频道主题(`dark-teal` 技术章节冷色 / `dark-coral` 人文章节暖色)、四个核心版式词汇(`hero-cover` / `chapter-cover` / `takeaway` / `thesis`)、V2 四段式 Nano Banana image prompt 规范、以及安全区/溢出/字号不缩的编辑纪律。v1.0 输出静态 HTML 站点或 PDF,**不出 `.pptx`**。

```bash
# 启动 open-slide 项目 + 套上绿皮火车主题
npx @open-slide/cli@latest init my-deck --use-pnpm --locale zh-CN --no-git
cd my-deck
cp ~/Github/skills/visual-deck/themes/dark-teal.* themes/
pnpm dev   # → http://localhost:5173
# 然后看 visual-deck/layouts/*.md 复制粘贴 JSX 模板到 slides/<id>/index.tsx
```

完整 v1.0 契约和 v0.x → v1.0 迁移指南见 `visual-deck/SKILL.md`。

**依赖**: Node.js 18+、pnpm、`npx @open-slide/cli` 拉的 open-slide framework。

**Roadmap**: `.pptx` 输出计划作为 open-slide 上游 contribution(把 v0.x 的 pptxgenjs 管线封装成 export 命令)。无固定时间表。

#### visual-slides (已弃用 · 仅窄场景保留)

**2026-05-14 起弃用**。通过 [`gws` CLI](https://github.com/googleworkspace/cli) 把内容批量注入**已经手工做好的** Google Slides 母板。只剩一种用途:Drive 上有一份精心维护的母板 + 需要把 N 套内容填进去(月报、多客户方案变体)。所有"做视觉化 deck"的通用场景请用 `visual-deck`。

```bash
# 旧管线仍能跑(窄场景):
python visual-slides/scripts/validate_plan.py content-plan.json
python visual-slides/scripts/inject.py content-plan.json --dry-run
python visual-slides/scripts/inject.py content-plan.json
```

**依赖**: `gws` CLI + `gws auth login`、Python 3.10+ 装 `Pillow`。

#### youtube-downloader

基于 `yt-dlp` 的强大视频下载工具，支持从 YouTube 及 1000+ 网站下载视频、播放列表、字幕和元数据。

```bash
# 下载视频
python youtube-downloader/scripts/download_video.py "https://www.youtube.com/watch?v=VIDEO_ID"

# 指定分辨率
python youtube-downloader/scripts/download_video.py "URL" -f 1080

# 仅提取音频（MP3）
python youtube-downloader/scripts/download_video.py "URL" --audio-only

# 下载字幕
python youtube-downloader/scripts/download_video.py "URL" --subtitles

# 下载播放列表
python youtube-downloader/scripts/download_video.py "PLAYLIST_URL" --playlist -n 5

# 指定输出目录
python youtube-downloader/scripts/download_video.py "URL" -o ./videos
```

**选项**：
| 选项 | 说明 | 默认值 |
|------|------|--------|
| `-o, --output` | 输出目录 | 当前目录 |
| `-f, --format` | best、1080、720、480、360 | best |
| `--audio-only` | 仅提取音频（MP3） | - |
| `--subtitles` | 下载字幕 | - |
| `--sub-lang` | 字幕语言 | en,zh-Hans |
| `--playlist` | 启用播放列表模式 | - |
| `-n, --count` | 从播放列表下载几个视频 | - |
| `--metadata` | 保存视频元数据 JSON | true |
| `--thumbnail` | 下载缩略图 | - |
| `--cookies` | Cookies 文件路径 | - |

**依赖**：
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)：`pip install yt-dlp`
- [FFmpeg](https://ffmpeg.org/)（用于音频提取）：`brew install ffmpeg`

### PPT 方法论

"先想清楚再开 PowerPoint"的 PPT 工具箱。配合 `visual-deck` 形成完整的 **分类 → 立论 → 评审 → 生成** 管线。提炼自绿皮火车 EP10《AI 做 PPT》的实验过程。

#### ppt-classify

把 PPT 需求归到四类之一 —— **Pitch / Research / Teaching / Narrative**，并路由到对应的立论 skill。不同类型的 PPT 立论方式完全不同：研究型不是 pitch，pitch 不是叙事。用错类型的结构是做 PPT 最大的错误。

**何时使用**：做 PPT 的最开始，**在写任何一页之前**。特别适合用户说"帮我做一份 xxx 的 PPT"但还没想好如何切入的场景。

**工作流**：Q1-Q3 诊断链（是否驱动决策？→ 是否有能力目标？→ 事件经过 vs 抽象论证？）→ 输出类型判定 + 推荐下一 skill + 一句话立论框架预览。

**依赖**：无（纯提示词 skill）

#### ppt-research-setup

用**三段式框架**+**六问 specificity 诊断**把研究型 PPT 的立论做扎实。方法论提炼自 Dylan Patel、Dwarkesh × Jensen、硅谷101 GTC 2026 等研究型内容的开场模式。

**三段式框架**：
1. **反共识悖论**（研究动机）—— 一个大家以为答案已定、实际没那么确定的问题
2. **结构化拆解框架**（研究边界）—— 3-5 个分析维度
3. **3-4 条调查路径**（硬核子议题）—— 每条独立可验证、有层次（直观 → 反推 → 盲区）

**六问 specificity 诊断**（挪用 YC forcing questions 到研究语境）：
最硬证据 / 业内默认解 / 点名到位 / 最锐子题 / 反共识观察 / 3 年生存。

核心原则：*Specificity is the only currency. Vague answers get pushed.*

**依赖**：无（纯提示词 skill）

#### ppt-narrative-review

从**结构合身度**、**起承转合**、**关键锚点**三个维度评审故事线。**Type-aware** —— 研究型、pitch 型、教学型、叙事型故事线各有独立的合身结构，能在动笔做视觉前拦下结构级错配（如研究型却用了 pitch 开场）。

**四种合身故事线**：
| 类型 | 结构 |
|------|------|
| Research | 悖论 → 框架 → 调查路径 → 综合判断 |
| Pitch | 结论前置 → 痛点 → 论据递进 → 反方反驳 → CTA |
| Teaching | 痛点 → 能力承诺 → 步骤 → 陷阱 → 进阶 |
| Narrative | 主角 → 激励事件 → 挣扎 → 转折 → 新状态 |

**输出**：结构匹配度打分、逐页评审（✅ 核心 / 🔶 支撑 / ❌ 冗余）、关键锚点建议。

**依赖**：无（纯提示词 skill）

### 人物视角

用[女娲造人（nuwa-skill）](https://github.com/alchaincyf/nuwa-skill)蒸馏的「人物思维操作系统」：多 Agent 深度调研 → 心智模型提炼 → 可运行的人物 SKILL.md。

#### jordan-peterson-perspective

乔丹·彼得森（「龙虾教授」）思维顾问。基于 6 个维度 216 个来源（著作、辩论/访谈逐字稿、X 发帖、外部批评、决策记录、完整时间线，一手占比约 50%）蒸馏。包含 6 个心智模型（秩序—混沌、神话即心理技术、等级结构、责任先于权利、行为即信念、意识形态即附身）、8 条决策启发式、完整表达 DNA 及中文输出适配。

**使用时机**：意义危机、责任与成长、地位焦虑、文化争议分析——「用彼得森的视角…」「整理好你的房间」「龙虾教授」。

**内置护栏**：被外部驳斥过的主张带失效模式标注（如龙虾-血清素强主张）；涉及自伤或用药话题时跳出角色——这是思维框架 skill，不是心理治疗。

**依赖**：无（纯提示词；事实型问题会调用 WebSearch）

### 开发工作流

#### backlog-manager

把 GitHub backlog 治理做成 manager loop。给 open issue 分诊（类型标签 + 路由标签 `agent:ready` / `needs:human`）、给单薄的 issue 描述**末尾追加**结构化补全区块（绝不改动你写的原文）、在 GitHub Projects 看板上维护 Todo ≤ 5 的 ready 队列、修复看板漂移（issue 已关闭但卡片还在"进行中"等）。已在真实仓库实战：30 个 issue 全量分诊 + `/loop` 驱动 10+ 轮零漂移巡检。

配置驱动：读取目标仓库的 `.claude/backlog-manager.yaml`（仓库、看板 ID、标签集、项目特例规则），缺配置时走引导式 init 流程生成。**默认 DRY-RUN**——只输出拟执行动作清单，传 `apply` 才真正落盘。硬红线：不关 issue、不改标题、不动用户原文、不碰代码。

**使用时机**：「整理 backlog」「issue 分诊」「维护看板」——周期性 backlog 治理，与 `/loop` 搭配最佳。

**依赖**：GitHub CLI（`gh`），需 `repo` + `project` 权限

## 目录结构

每个技能独立一个目录，通过 `SKILL.md` 定义接口、用法和依赖。

```
skills/
├── .claude-plugin/marketplace.json
├── file-master/
├── disk-cleaner/
├── file-organizer/
├── doc-mindmap/
├── pdf-to-images/
├── podcast-downloader/
├── srt-title-generator/
├── tts/
├── twitter-downloader/
├── visual-deck/
├── youtube-downloader/
├── ppt-classify/
├── ppt-research-setup/
├── ppt-narrative-review/
├── jordan-peterson-perspective/
├── backlog-manager/
└── README.md
```

## 致谢

这些技能离不开以下优秀的开源项目：

- **[Mole](https://github.com/tw93/Mole)** - macOS 系统清理核心引擎
- **[markitdown](https://github.com/microsoft/markitdown)** - 微软出品的文档转 Markdown 工具
- **[Ollama](https://ollama.com/)** - 本地大模型运行框架，用于文档摘要和分类
- **[Vox CLI](https://github.com/3Craft/tts)** - Apple Silicon 本地语音合成/识别引擎，基于 Qwen3-TTS + MLX
- **[yt-dlp](https://github.com/yt-dlp/yt-dlp)** - 视频下载核心引擎
- **[ImageMagick](https://imagemagick.org/)** - PDF 转图片的基础
- **[FFmpeg](https://ffmpeg.org/)** - 音频提取和视频处理必备工具
- **[Requests](https://requests.readthedocs.io/)** & **[Feedparser](https://github.com/kurtmckee/feedparser)** - API 请求和 RSS 解析

感谢这些项目的维护者和贡献者对开源软件的付出。

## 许可证

MIT
