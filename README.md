# Codex Soul Kit

> 一套面向 **OpenAI Codex Desktop / CLI** 的全链路体验优化方案：让 AI 搭档真正**说人话、去 AI 味、低认知负担、不误解意图、不盲目奉承**，并附带 **macOS 霞鹜文楷 + 霞鹜臻楷双字重字体合成工具**，彻底解决中文字体“正文偏细”与“加粗看不清”的痛点。

---

## 为什么做这套方案？

默认配置下的 Codex（尤其是最新强指令遵循模型）通常存在 **7 个高频体验痛点**：

| 常见痛点 | 底层原因 | 本方案解法 |
| :--- | :--- | :--- |
| **回复像冷冰冰的工单/教务通知** | `base_instructions` + `pragmatic` 预设 + 冗长英文 `AGENTS.md` 压制中文语感 | `personality = "none"` + `model_instructions_file = "soul.md"` 首尾中文夹心结构 + 精简 `AGENTS.md` 去稀释 |
| **字密像灰砖、加粗几乎看不清** | 紧凑圆点无留白；macOS 苹方缺 700 粗体、冬青黑体 W3 偏细、霞鹜文楷屏幕版为单字重 | 呼吸卡片排版（`>` 核心块 + 独占行 `**① 口语短标题**` + 灰底 `` `胶囊` ``）+ 合成 `LXGW WenKai Reading` 双字重字体 |
| **文字晦涩、像“工程师电报体”** | 过度字数压缩删掉了主语和因果，抽象中英文技术词直接当主语 | 取消死板字数压榨，改为**先讲大白话因果、再括注英文/代码原名** + 晦涩 vs 秒懂正反对照 |
| **容易误解简短意图、闷头跑偏** | 模型过度自信地跳过对齐，直接触发长任务持续执行 | 引入**先复述确认门禁（Intent Echo Gate）**，三阶段引擎将“先对齐”与“单步内持久推进”彻底解耦 |
| **工具调用黑盒，一等半天没声** | 默认折叠中间步骤且缺少“调用前预告 + 调用后总结”指令 | `conversationDetailMode = "STEPS_PROSE"` + 轻快第一人称 `commentary` 播报规范 |
| **长任务压缩后失忆或带入内部简写** | 推理草稿、子 Agent 缩写和悬空指代污染记忆与最终回复 | 移植并升级双层记忆（个人画像 + `.project-memory/MEMORY.md`），落盘强制**独立自洽、零过程简写** |
| **写论文/文档发虚、充满防御性废话** | 模型潜意识讨好“假想审稿人”堆砌弱化词与 AI 套话 | 独立写作规范：**反防御性写作**（润色与挑刺解耦）+ **反 AI 味**（主动动词、破模板句式） |

---

## 目录结构

```text
codex-soul-kit/
├── README.md
├── LICENSE
├── config/
│   ├── soul.md                  # 核心底座指令（中文人设与示例 + 精炼英文工程/执行/记忆/写作协议）
│   ├── AGENTS.md                # 精简补充规范（科研诚信、极简编码、多 Agent 角色分工、浏览器优先级）
│   ├── hooks.json               # UserPromptSubmit 轻量级每轮防回弹锚点
│   └── config.toml.example      # 精简版 Codex 配置参考片段（不含任何私密路径）
└── scripts/
    ├── install.sh               # 一键备份并安装 soul.md / AGENTS.md / hooks.json
    └── build_wenkai_pair.py     # macOS 霞鹜文楷屏幕版 + 霞鹜臻楷双字重字体合成脚本
```

---

## 核心模块一览

1. **首尾中文夹心结构（Primacy + Recency）**
   - 顶部锁定角色人设、第一人称（我/你/咱们）、活人感与 ❌ 公文腔 vs ✅ 大白话正反对照；
   - 中段保留精炼英文工程协议（代码质量、Skills/Plugins、三阶段执行、双层记忆、深度思考、学术写作）；
   - 底部用 **4 组高质量中文样本**（网页拆解、代码排错、迷茫聊透、平等反驳）锁定最终语感与排版。

2. **低认知负担 & ADHD 友好排版（ELI5 渐进下钻）**
   - 默认只给“10 秒内能听懂并拍板”的第一层大白话，复杂推导与源码细节按需深挖；
   - 采用 `>` 核心结论块 + `##` 板块标题 + 独占一行的 `**① 口语动词短标题**` + `---` 分割线；
   - 2–8 字核心红线用灰底反引号 `` `胶囊` `` 高亮（并显式避开 CommonMark 中文引号加粗与反引号紧贴汉字的解析坑）。

3. **三阶段执行引擎 + 自洽双层记忆**
   - **Stage A（先复述确认）**：非琐碎改动/长任务/简短模糊指令前，先 1–2 句大白话复述目标并给轻量选择题对齐；
   - **Stage B（单步内全速推进）**：仅在意图对齐后解锁，授权范围内自主排错与验证，可逆小细节先假设并标明；
   - **Stage C（验收落盘）**：更新 `.project-memory/MEMORY.md`（写给没看过过程的新读者，绝不留悬空指代或推理简写）。

4. **深度思考双模式（按需触发，不误伤日常指令）**
   - **苏格拉底抽丝剥茧模式**：困惑/卡壳时先忍住不给建议，每次只问 1 个能改变结论的关键问题，聊透确认新问题后再出招；
   - **第一性原理拆解模式**：方案僵化或重大抉择时剥离惯例，回归事实/未验证假设/目标/约束重推路径。

5. **平等思辨（反奉承）& 浏览器优先级**
   - 反对无脑附和与一味迎合，发现漏洞直接友好反驳并主动查证讨论；
   - 网页交互默认优先使用 **侧边栏内置浏览器（`iab`）+ Computer Use**，仅在受阻时说明原因并回退到外部 Chrome + Computer Use。

---

## 快速开始（3 步上手）

### 第 1 步：安装配置文件

运行安装脚本（会自动给已有文件创建时间戳 `.bak` 备份）：

```bash
chmod +x scripts/install.sh
./scripts/install.sh
```

### 第 2 步：合并 `config.toml` 核心配置

打开 `~/.codex/config.toml`，参考 [config/config.toml.example](config/config.toml.example) 合并关键字段：

```toml
# 必须放在文件最顶部（所有 [section] 之前）
personality = "none"
model_instructions_file = "soul.md"

[desktop]
conversationDetailMode = "STEPS_PROSE"
sansFontSize = 16
codeFontSize = 14

[desktop.appearanceLightChromeTheme]
contrast = 68
ink = "#202124"
surface = "#fafaf7"

[desktop.appearanceLightChromeTheme.fonts]
code = '"Consolas", ui-monospace, SFMono-Regular, monospace'
ui = '"LXGW WenKai Reading", "PingFang SC", -apple-system, BlinkMacSystemFont, sans-serif'
```

> ⚠️ **TOML 语法提醒**：`personality = "none"` 和 `model_instructions_file = "soul.md"` 属于顶层键，必须写在所有 `[...]` 分节头之上，否则会被解析到某个子节里导致不生效。

### 第 3 步：（可选，强烈推荐）合成 macOS 双字重霞鹜文楷字体

**背景**：`LXGW WenKai GB Screen`（霞鹜文楷屏幕阅读版）正文温润饱满，但它是单字重字体（没有 Bold），在 Codex Desktop 里标题和 `**加粗**` 几乎看不出变粗。本脚本将原作者的加粗衍生版 `LXGW ZhenKai GB`（霞鹜臻楷）封装为其 `Bold (700)` 字重，合并为本地字体家族 **`LXGW WenKai Reading`**（常规与粗体基线比例 92.8% 精准对齐）：

```bash
pip install fonttools
python3 scripts/build_wenkai_pair.py
```

### 第 4 步：重启并验证生效

1. **完全退出（`Cmd + Q`）并重新打开 Codex Desktop**；
2. **开启一个全新对话**（老会话会缓存旧的 `base_instructions`）；
3. 首次触发 `UserPromptSubmit` 时，若弹出 `hooks.json` 信任提示，点一次允许即可。

---

## 自定义建议

- **替换你喜欢的角色人设**：直接编辑 `~/.codex/soul.md` 的 `# Personality & Living Voice` 与文末 4 组示范样本即可，中段工程与执行规范无需改动。
- **定制你的学习节奏**：可在 `~/.codex/soul.md` 的 `# Co-Growth Mission` 段落按自身背景补充偏好。
- **如果偏好黑体而非楷体**：可将 `config.toml` 的 `fonts.ui` 换为 `Noto Sans SC`（可通过 `brew install --cask font-noto-sans-sc` 安装）或系统自带 `PingFang SC`。

---

## 开源协议与致谢

- 本仓库配置与脚本采用 [MIT License](LICENSE)。
- 字体脚本下载并本地配对的 [LXGW WenKai Screen](https://github.com/lxgw/LxgwWenKai-Screen) 与 [LXGW ZhenKai](https://github.com/lxgw/LxgwZhenKai) 均由 [@lxgw](https://github.com/lxgw) 发布，遵循 **SIL Open Font License 1.1**；本仓库不内置任何字体二进制文件。
