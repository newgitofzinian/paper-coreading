# 论文协读 · paper-coreading

一个可安装到 Codex、WorkBuddy 和 DeepSeek Harness 的论文协读技能。给它一篇你能访问全文的论文，它会先给出简明的全文地图和核心结论，再由你选择要深入的章节、图表或问题。深入协读的关键解释附必要的原文短摘、目标语言译文和原文位置。默认使用简体中文，也可为协读或单项产物指定其他语言。

适合阅读方法论文、综述和知识体系化（SoK）论文。你也可以直接指定问题，例如某个消融实验能否支撑作者的结论。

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

也可以在 GitHub 选择 **Code → Download ZIP**。解压后把含有 `SKILL.md` 的目录改名为 `paper-coreading`，再整个放入选好的技能父目录。通过 Git 安装的用户可在已安装的 `paper-coreading/` 中运行 `git pull` 更新；如果已有同名安装，先确认其来源再更新。

安装后新建对话。在 Codex 中使用 `$paper-coreading`，在 WorkBuddy 或 DeepSeek Harness 中直接说“请用 paper-coreading 协读这篇论文”。如果客户端未识别新技能，可以重启后再试。

### 只在当前对话使用

如果已把仓库克隆或解压到本地，也可以把仓库目录和论文路径一起交给助手，要求它读取仓库根目录的 `SKILL.md` 并按其中流程协读。这种方式适合先试用。PDF 读取、脚本执行和译图取决于客户端的工具与权限。

## 快速开始

在助手能读取论文的工作区中，把下面的 `论文.pdf` 换成实际路径，或者直接附上 PDF。使用 WorkBuddy 或 DeepSeek Harness 时，可以把 `$paper-coreading` 写作 `paper-coreading`。

> 请用 $paper-coreading 协读「论文.pdf」。先给我全文地图、核心结论和原文位置，再列出三个值得深入的问题。这次只读，保留 PDF 原位，也不写笔记。

方法论文的全文地图从具体问题切入，先单独展示一张串起输入、关键步骤和输出的流程图，随后解释作者做了什么，再简述作者采用的性能指标、本文和基线的结果，以及两者相差多少。读完地图后，可回复选读编号，也可以直接追问。

| 我想读懂什么 | 可以这样问 |
| --- | --- |
| 方法如何运作 | 请讲第 3 节。沿着算法的输入、中间结果和输出走一遍，先给专业解释，再用一个例子说明，并附原文依据。 |
| 实验验证了什么 | 请核对表 4 的消融。每个配置改了什么？该比较能否隔离这个模块的作用？ |
| 综述或 SoK 如何组织领域 | 请用文中一个案例解释分类依据，并指出核心判断来自综述转述、作者自己的实验，还是本次协读的分析。 |
| 如何指定输出语言 | 请用英文给全文地图和协读笔记。也可以用中文协读，只把图 2 翻成日文。 |
| 哪些图值得读 | 先挑几张能解释主线的图，列出 PDF 页码和选读理由，等我选好再翻译。 |
| 我的笔记哪里读偏了 | 对照这篇论文检查我的笔记，指出有误或需要收紧的地方，附原文位置。只指出，不修改。 |
| 复现要准备什么 | 以复现表 4 为目标，核对数据、代码版本和评估协议，分别说明工程跑通、方法重现和数值对齐还缺哪些条件。 |

只有摘要或部分正文时，协读会说明材料覆盖范围。图表结论以原页的图注、坐标和正文解释为依据，位置以所用论文版本为准。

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

## 仓库结构

| 路径 | 内容 |
| --- | --- |
| [`SKILL.md`](SKILL.md) | 协读入口、首轮阅读流程和证据要求 |
| [`references/`](references/) | 综述、SoK、笔记核查、持续记录及复现准备指南 |
| [`scripts/figure_candidates.py`](scripts/figure_candidates.py) | PDF 图表标题和正文提及页的候选定位 |
| [`agents/openai.yaml`](agents/openai.yaml) | 技能显示名称、简述和调用示例 |
