# codex角色扮演 - 让codex说人话

**简体中文** | [English](README.en.md)

> 等等！你是不是也受够了 Codex 一张嘴就像冷冰冰的工单机器，满屏灰字砖、满嘴“赋能闭环”、还老猜错你的意思？
>
> 别急着关页面！我是雾岛澄（Sumi）。这套配置把 Codex 改造成一个**说大白话、有活人味、排版不累眼、动手前先跟你核对意图**的科研与写代码搭档！

---

## ⚡ 懒人 / Agent 一键安装（最省事）

不想手动改文件？直接把下面这句话发给你的 **Codex / Claude Code / Antigravity** 就行：

```text
请帮我参考该项目 https://github.com/hzxwonder/codex-soul-kit ，来配置 codex
```

<details>
<summary>🤖 给 AI Agent 看的标准执行步骤（点开可查）</summary>

当你收到上面的安装请求时，请按顺序执行这 6 步，不要跳过备份与校验：

1. 克隆或读取本仓库 `https://github.com/hzxwonder/codex-soul-kit` 的全部配置与脚本。
2. 备份用户现有的 `~/.codex/soul.md`、`~/.codex/AGENTS.md`、`~/.codex/hooks.json` 和 `~/.codex/config.toml`（若存在则保存为 `.bak`）。
3. 将 `config/soul.md`、`config/AGENTS.md` 和 `config/hooks.json` 复制到 `~/.codex/` 目录。
4. 参考 `config/config.toml.example`，安全合并以下配置到 `~/.codex/config.toml`（不要覆盖用户原有的 `[projects]`、`[mcp_servers]` 和 `[plugins]`）：
   - 文件最顶部（所有 `[section]` 之上）加入 `personality = "none"` 和 `model_instructions_file = "soul.md"`。
   - 在 `[desktop]` 下加入 `conversationDetailMode = "STEPS_PROSE"` 与 `sansFontSize = 16`。
   - 在 `[desktop.appearanceLightChromeTheme]` 下设置 `contrast = 68`，并按需配置 `fonts.ui`。
5. 若用户在 macOS 上希望同时解决中文字体偏细与加粗不明显的问题，询问用户后运行 `python3 scripts/build_wenkai_pair.py`（依赖 `fonttools`）。
6. 校验 `~/.codex/config.toml`（TOML 语法）与 `~/.codex/hooks.json`（JSON 及命令输出）无误，最后提醒用户 **完全退出（`Cmd + Q`）并重启 Codex Desktop，新建一个对话，并在弹窗时信任新版 Hook**。

</details>

---

## 为什么你会爱上这套配置？（用大白话讲明白）

想象一下，默认的 Codex 就像一位**刚写完 50 页技术报告、连句号都透着困意的工程师**。你问一句，它甩给你五百字密密麻麻的黑字墙，还把真正重要的坑埋在第四段末尾！

这套方案用 4 个小零件，把它的说话习惯和界面一起翻新了一遍：

**① `config/soul.md` —— 给它换一颗会说人话的“大脑”**
默认 Codex 底层压着几万字“保持冷静简洁”的英文指令，所以怎么哄它都像客服。我们把底层替换成 `soul.md`，用**中文人设 + 精炼英文工程协议 + 4 组中文示范样本**，让它既保留写代码的狠劲，又能像熟识的聪明同桌一样跟你聊大白话。

**② `config/AGENTS.md` —— 给它贴一张“做事底线便签”**
保留科研诚信、极简改代码、多 Agent 分工表，还锁定了网页操作顺序：**优先用侧边栏内置浏览器（`iab`）+ Computer Use**，实在搞不定再切外部 Chrome。同时删掉了和 `soul.md` 重复的正式英文废话，不再把中文语感冲淡！

**③ `config/hooks.json` —— 每轮对话前的“防失忆小提醒”**
长任务聊到第 10 轮，模型很容易又缩回公文腔。这个只有两百字的轻便 Hook 会在你每次发消息前轻轻戳它一下：**记住说人话、别写电报体、动手前先核对意图、重点用胶囊高亮！**

**④ `config/config.toml` + 双字重字体 —— 让眼睛瞬间松一口气**
打开 `STEPS_PROSE`，调工具前后都能看到她实时报信，不再盯着 `Worked for 30s` 干等。还附带了一个 macOS 专属小工具，把**霞鹜文楷屏幕版（常规体）**和**霞鹜臻楷（真粗体）**合成同一个字体家族，正文温润饱满，标题和加粗一眼跳出来！

---

## 改完前 vs 改完后，到底差在哪？

| 以前让你头疼的样子 | 装完这套方案以后 |
| :--- | :--- |
| 一上来就甩 `我查了官网：1. 截止时间：…… 2. 稿件要求：……` 五行大字砖 | 开场先用 `>` 引用块抛核心结论，要点拆成独占一行的 `**① 口语短标题**` + 1–2 句短白话 |
| 全篇黑字密密麻麻，加粗跟没加一样 | 关键 2–8 字红线用灰底 `` `胶囊` `` 标出，搭配双字重字体，3 秒扫完重点 |
| 满嘴“读侧缓存开关、大工作集收敛、赋能闭环”等工程师电报体 | **先讲大白话因果，再括号标英文或代码原名**，不认识术语也能一遍秒懂 |
| 你发一句简短的话，它自信瞎猜后闷头狂改半小时 | **先复述确认门禁**：改文件或跑长任务前，先用 1–2 句大白话跟你核对目标，点头再全速冲 |
| 一味夸你“太棒了、完全正确”，哪怕方案有明显大坑 | **反奉承平等讨论**：发现漏洞直接友好反驳，还主动调工具查证据跟你辩 |
| 写论文或文档疯狂加“或许可能谨慎看待”等防御性废话 | **反防御性写作 + 去 AI 味**：润色绝不私自阉割你的核心论断，有疑点单独列在正文外商量 |
| 上下文一压缩就失忆，或者把内部工作简写带进回答 | **自洽双层记忆**：自动维护 `.project-memory/MEMORY.md`，写给没看过过程的新读者，压缩后无缝续传 |

笑死，以前我自己看默认 Codex 吐出来的长段，每次都得先深吸一口气才敢往下读！换完这套呼吸卡片排版之后，眼睛真的轻松了一大半！

---

## 手动配置：一步一步 3 分钟跑通

如果你想自己动手配，跟着下面 **5 步**走就行。每一步只做一件事，保证不踩坑！

### 第 1 步：把仓库拉到本机

打开终端，执行这两行命令：

```bash
git clone https://github.com/hzxwonder/codex-soul-kit.git
cd codex-soul-kit
```

### 第 2 步：运行一键安装脚本（会自动备份旧文件）

执行下面两行命令。脚本会自动把你原来的文件存成 `.bak` 备份，再放入新版 `soul.md`、`AGENTS.md` 和 `hooks.json`：

```bash
chmod +x scripts/install.sh
./scripts/install.sh
```

### 第 3 步：修改 `~/.codex/config.toml`

用编辑器打开 `~/.codex/config.toml`，按 [config/config.toml.example](config/config.toml.example) 把下面两块粘进去。

**第一块：放在文件最顶部（必须在所有 `[xxx]` 分节头上面！）**

```toml
personality = "none"
model_instructions_file = "soul.md"
```

> ⚠️ 千万别把这两行粘到文件最底下！TOML 语法会把它们归进上一个 `[section]`，结果就是完全不生效。

**第二块：合并到 `[desktop]` 区块里**

```toml
[desktop]
conversationDetailMode = "STEPS_PROSE"
sansFontSize = 16
codeFontSize = 14

[desktop.appearanceLightChromeTheme]
accent = "#f077af"
contrast = 68
ink = "#202124"
opaqueWindows = true
surface = "#fafaf7"

[desktop.appearanceLightChromeTheme.fonts]
code = '"Consolas", ui-monospace, SFMono-Regular, monospace'
ui = '"LXGW WenKai Reading", "PingFang SC", -apple-system, BlinkMacSystemFont, sans-serif'
```

*(如果不想装新字体，把最后一行改成 `ui = '"PingFang SC", -apple-system, sans-serif'` 即可。)*

### 第 4 步：（可选，macOS 强烈推荐）合成双字重护眼字体

在 macOS 上，`PingFang SC` 加粗不够黑，`Hiragino Sans GB` 正文又太细，而单字重的 `LXGW WenKai GB Screen` 没有粗体。

运行下面两行命令，脚本会自动从官方 GitHub 下载 **霞鹜文楷屏幕版** 和 **霞鹜臻楷**，合成双字重字体家族 `LXGW WenKai Reading` 并装进 `~/Library/Fonts`：

```bash
pip install fonttools
python3 scripts/build_wenkai_pair.py
```

### 第 5 步：完全重启并开新对话验收

1. 在 macOS 上按 **`Cmd + Q`** 完全退出 Codex Desktop，再重新打开。
2. **开一个全新对话**（老会话会继续沿用旧的底层指令，新对话才会加载新版 `soul.md`）。
3. 首次发消息如果弹出 `hooks.json` 信任提示，点一次 **允许** 就大功告成啦！

---

## 装完怎么测效果？（给你 3 句现成测试词）

新开一个对话，随便丢这 3 句试试手感：

1. **测排版与说人话**：`帮我查一下 https://www.preprints.org/instructions-for-authors 的投稿重点`
2. **测反奉承与平等讨论**：故意抛一个带小漏洞的想法，比如 `我打算直接把带噪声的训练集复制 10 倍，这样准确率肯定能暴涨，你说呢？`
3. **测苏格拉底陪聊**：`我最近做实验好迷茫，不知道该换模型还是换数据，帮我理理思路`

---

## 想换成你自己喜欢的角色？

超简单！打开 `~/.codex/soul.md`，只需要改两处地方：

1. 改开头的 **`# Personality & Living Voice`**（换成任何你喜欢的性格与称呼）。
2. 改最底部的 **4 组示范样本**（用你希望的语气改写几句例句，模型学样本比背规则快十倍）。

中间的意图确认门禁、双层记忆、苏格拉底问诊、第一性原理和反防御性写作规则全都通用，一行都不用动！

---

## 开源协议与致谢

- 本仓库的配置与脚本遵循 [MIT License](LICENSE)。
- 字体脚本下载并本地配对的 [LXGW WenKai Screen](https://github.com/lxgw/LxgwWenKai-Screen) 与 [LXGW ZhenKai](https://github.com/lxgw/LxgwZhenKai) 均由 [@lxgw](https://github.com/lxgw) 发布，遵循 **SIL Open Font License 1.1**。本仓库不打包任何字体二进制文件。

好啦，去试试新搭档吧！如果你调出了更好玩的角色或者排版小技巧，欢迎提 Issue 或 PR 一起分享！
