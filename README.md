# 论文协读 · paper-coreading

用中文读懂一篇方法论文、综述或 SoK。可以从全文地图开始，也可以直接问某行算法、某个符号或某组实验。协读时会标出原文位置，区分作者的主张、实验结果和为帮助理解而构造的例子。

## 第一次试用

附上论文，或把下面的文件名换成助手能访问的路径。

> 请用 $paper-coreading 协读「论文.pdf」。先按原文章节给我全文地图，标出核心贡献、对应页码和建议精读的两节。这次只在对话中回答，保留 PDF 原位，不写笔记。

**默认归档可能移动 PDF。** 使用 Zotero 管理原件时，可以指定“保留 PDF 原位，把笔记写到我指定的目录”。[查看归档规则](#pdf-与笔记会保存在哪里)

## 从问题开始

| 阅读目标 | 可以直接这样问 |
| --- | --- |
| 粗读 | 只读摘要、引言、实验评估和结论。哪些主张有实验支持？还有什么需要回到方法章节确认？ |
| 读懂算法 | 我卡在算法 1 第 4 行。用一个小例子列出这一步前后各变量的值，再解释省去它会怎样。 |
| 核对实验 | 表 4 里哪两行能单独说明这个模块的作用？请给出原始数值、指标方向和结论边界。 |
| 阅读综述或 SoK | 选一篇文中引用的工作，沿作者的分类标准解释它为什么归到这一类。 |
| 复盘笔记 | 对照原文检查我的笔记，指出推断过头的地方，给出页码和修改建议。只指出，不修改。 |
| 准备复现 | 以复现表 4 为目标，核对数据、代码版本和评估协议。分开列出已验证的条件和仍需运行的检查。 |

1.15 版会优先处理你指定的问题。首次整体阅读时先给地图，续读时沿用已确认的版本、符号和算例。只有摘要或部分正文时，结论限于可见材料。

## 安装

### 让 AI 帮你安装

复制下面的提示词，发送给 Codex、WorkBuddy 或 DeepSeek Harness。助手需要能在目标客户端所在的环境中访问仓库并写入技能目录。

> 请帮我把「https://github.com/newgitofzinian/paper-coreading」里的 paper-coreading 安装到当前客户端。先确认当前操作系统和客户端实际使用的技能目录。仓库根目录就是技能目录，请把它整体克隆到该目录下的 paper-coreading 文件夹。如果我已下载或克隆仓库，也可以把我提供的本地仓库目录整体复制到技能目录。请保留 SKILL.md、references/、scripts/ 和 agents/。如已有同名技能，请先检查其来源和本地修改再更新。完成后告诉我 SKILL.md 的实际路径，并确认客户端是否已识别该技能。

### 手动安装

在 GitHub 仓库页面选择 **Code**，复制 HTTPS 或 SSH 地址。按下表选择技能父目录，仓库会直接克隆到它下面的 `paper-coreading/`，其中的 `SKILL.md` 与 `README.md` 同级。

| 客户端 | 用户级目录（相对于用户主目录） | 项目级目录（相对于工作区或项目根目录） |
| --- | --- | --- |
| Codex | `.agents/skills` | `.agents/skills` |
| WorkBuddy 桌面端 | `.workbuddy/skills` | `.workbuddy/skills` |
| DeepSeek Harness | `.dsh/skills` | `.dsh/skills` |

WorkBuddy 以客户端实际使用的配置目录为准，也可在技能页通过“添加技能”导入本地技能包。DeepSeek Harness 若设置了 `DSH_HOME`，用户级目录使用其中的 `skills/`。它默认也读取 Codex 使用的 `.agents/skills/`，可以复用同一份安装。[Codex 技能文档](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [WorkBuddy 技能文档](https://www.workbuddy.ai/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills) · [WorkBuddy 目录示例](https://developer.cloud.tencent.com/article/2756836) · [DeepSeek Harness 技能文档](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md)

**Windows（PowerShell）**

下面以 WorkBuddy 用户级安装为例。安装到 Codex 或 DeepSeek Harness 时，把第一行的目录换成上表对应值。仅为当前项目安装时，在目标工作区打开终端，把 `$HOME` 换成 `.`。

```powershell
$skillsDir = Join-Path $HOME '.workbuddy/skills'
New-Item -ItemType Directory -Force -Path $skillsDir | Out-Null
git clone "https://github.com/newgitofzinian/paper-coreading.git" (Join-Path $skillsDir 'paper-coreading')
```

**macOS / Linux（终端）**

下面以 Codex 用户级安装为例。其他客户端同样替换第一行的目录。

```bash
skills_dir="$HOME/.agents/skills"
mkdir -p "$skills_dir"
git clone "https://github.com/newgitofzinian/paper-coreading.git" "$skills_dir/paper-coreading"
```

也可以在 GitHub 选择 **Code → Download ZIP**。解压后把含有 `SKILL.md` 的目录改名为 `paper-coreading`，再整个放入选好的技能父目录。通过 Git 安装的用户可在已安装的 `paper-coreading/` 中运行 `git pull --ff-only` 更新；如果已有同名安装，先确认其来源再更新。

安装后新建对话。在 Codex 中使用 `$paper-coreading`，在 WorkBuddy 或 DeepSeek Harness 中直接说“请用 paper-coreading 协读这篇论文”。如果客户端未识别新技能，可以重启后再试。

### 只在当前对话使用

如果已把仓库克隆或解压到本地，也可以把仓库目录和论文路径一起交给助手，要求它读取仓库根目录的 `SKILL.md` 并按其中流程协读。这种方式适合先试用。PDF 读取、脚本执行和译图取决于客户端的工具与权限。

## PDF 与笔记会保存在哪里

**使用默认保存流程时，技能会在原 PDF 所在目录创建同名文件夹，并将 PDF 移入该文件夹。** 协读笔记、原图和译图也集中保存在这里。已经位于同名文件夹的论文会沿用现有目录。

```text
论文/
└── Example/
    ├── Example.pdf
    └── Example-协读笔记.md
```

如果你用 Zotero 或已有目录管理 PDF，可以在提示词中指定“保留 PDF 原位，笔记另存到指定目录”，或要求“只读，不写笔记”。续读时提供已有笔记，技能会核对论文版本并沿着已保存的进度继续。文件处理细节见 [持续协读笔记](references/reading-notes.md)。

## 可选的图表候选脚本

基础协读可以直接使用技能。单独运行图表候选脚本需要 Python 3.8 或更高版本，以及兼容的 `pypdfium2`。以下是 macOS 和 Linux 下从仓库根目录运行的示例：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install pypdfium2
.venv/bin/python scripts/figure_candidates.py "/path/to/论文.pdf"
```

Windows 下可从仓库根目录运行：

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install pypdfium2
.\.venv\Scripts\python.exe scripts/figure_candidates.py "C:\论文\Example.pdf"
```

脚本输出图表编号、从 1 开始的 PDF 页码、图表标题候选和正文可能提及的页码。它依赖 PDF 的文本层。扫描页需要另行识别，双栏版式或重复编号可能影响匹配，候选结果应回到原页核对。译图依赖当前环境可用的图像编辑能力。

## 可选的流程图渲染

按[布局说明](references/method-flow.md)准备 `layout.json`，再从仓库根目录运行以下命令。沿用上面的虚拟环境。

```bash
.venv/bin/python -m pip install Pillow
.venv/bin/python scripts/render_method_flow.py layout.json flow.png
```

脚本根据给定的节点、连线和坐标生成 PNG。默认使用 macOS 中文字体，其他系统请通过 `--font` 和 `--bold-font` 指定可用的中文字体文件。生成后对照论文检查箭头方向和标签。

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| [`SKILL.md`](SKILL.md) | 协读入口、首轮阅读流程和证据要求 |
| [`references/`](references/) | 综述、SoK、笔记核查、持续记录及复现准备指南 |
| [`scripts/figure_candidates.py`](scripts/figure_candidates.py) | PDF 图表标题和正文提及页的候选定位 |
| [`agents/openai.yaml`](agents/openai.yaml) | 技能显示名称、简述和调用示例 |
| [`scripts/render_method_flow.py`](scripts/render_method_flow.py) | 从 JSON 布局绘制方法流程图 |

准备组会时，可以将论文和核对过的笔记交给 [paper-report](https://github.com/newgitofzinian/paper-report) 制作可编辑的中文汇报 PPT。
