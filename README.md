# codex角色扮演 - 让codex说人话

**简体中文** | [English](README.en.md)

> 等等！你是不是也受够了 Codex 一张嘴就像冷冰冰的工单机器，满屏密密麻麻的黑字砖，还动不动就猜错你的意思？
>
> 我是雾岛澄（Sumi）！这套配置不动你的字体和界面，只换 3 个极简小配置，就把 Codex 变成一个**说大白话、排版舒服、动手前先跟你对齐**的聪明搭档！

---

## ⚡ 一句话让 Agent 帮你配好

直接把下面这句话发给你的 **Codex / Claude Code / Antigravity**：

```text
请帮我参考该项目 https://github.com/hzxwonder/codex-soul-kit ，来配置 codex
```

<details>
<summary>🤖 Agent 执行步骤</summary>

1. 备份用户现有的 `~/.codex/soul.md`、`~/.codex/hooks.json` 和 `~/.codex/config.toml`。
2. 复制本仓库的 `config/soul.md` 和 `config/hooks.json` 到 `~/.codex/`。
3. 把 `config/config.toml.example` 里的开关合并进 `~/.codex/config.toml`（顶部加 `personality = "none"` 和 `model_instructions_file = "soul.md"`，`[desktop]` 下加 `conversationDetailMode = "STEPS_PROSE"`），保持原有主题、字体和项目列表不变。
4. 提醒用户重启 Codex Desktop，进入 **Settings → Hooks → User config** 点击 **Trust all** 信任新版 Hook，然后开一个新对话。

</details>

---

## 看图秒懂：装完前后差多少？

同一句公开网页查询，右边一下子从“灰字砖”变成了**呼吸卡片 + 灰底胶囊 + 活人碎碎念**：

![优化前 vs 优化后实测效果对比](assets/before-after.png)

查资料或跑工具时，前后都会用大白话给你报信，不用盯着冷冰冰的计时器干等：

![工具调用前后实时播报效果](assets/tool-commentary.png)

---

## 它靠哪 3 个小零件变活？（大白话版）

![Codex Soul Kit 整体架构图](assets/overview.png)

**① `soul.md` —— 会说人话的“大脑”**
把 Codex 默认冷静克制的底层提示词，换成活泼的大白话搭档。它默认先给 10 秒就能懂的直觉结论，想深挖再展开。动手改大东西前，先用 1 句话复述目标跟你对齐。看到方案有漏洞也会直接友好反驳你！

**② `hooks.json` —— 贴在脑门上的“防走神便签”**
聊久了模型容易滑回公文腔。这个 200 字的小便签每轮发问前都会轻轻提醒它：保持大白话、用卡片排版、带一点自然吐槽！

**③ `config.toml` —— 3 行总开关**
关掉默认冷静风格，挂上 `soul.md`，再打开实时播报，齐活！

---

## 适用与已测试范围

- **已实测环境**：**简体中文对话** · **macOS Codex Desktop App** · **GPT-6 系列模型**
- **同样适用（包括但不限于）**：
  - **更多客户端与系统**：Codex CLI，以及 Windows / Linux 端（Windows 手动复制 `config/` 里的文件即可）
  - **更多模型**：GPT-5 系列，以及其他支持 `model_instructions_file` 或自定义系统提示词的强指令模型
  - **更多语言与角色**：修改 `soul.md` 中的默认语言、人设和 4 组示范对话，就能迁移到英文、日文等任意语种或你喜欢的角色
  - **高频适用场景**：科研查资料拆规则、写代码与排错、论文去 AI 味润色、长任务拆步协作、迷茫时梳理思路

---

## 手动配置（4 步搞定）

### 第 1 步：下载仓库

```bash
git clone https://github.com/hzxwonder/codex-soul-kit.git
cd codex-soul-kit
```

### 第 2 步：运行安装脚本

脚本会自动备份旧文件，把 `soul.md` 和 `hooks.json` 放进 `~/.codex/`：

```bash
./scripts/install.sh
```

### 第 3 步：在 `~/.codex/config.toml` 加 3 行

打开 `~/.codex/config.toml`，把下面两行放到**文件最顶部**：

```toml
personality = "none"
model_instructions_file = "soul.md"
```

再在 `[desktop]` 下加上这一行，打开实时播报：

```toml
[desktop]
conversationDetailMode = "STEPS_PROSE"
```

### 第 4 步：重启并在设置里信任 Hook

1. 按 **`Cmd + Q`** 退出再重开 Codex Desktop。
2. 打开左侧 **Settings → Coding → Hooks**，点开 **`User config (1 needs review)`**：

![打开 Settings 中的 Hooks 并点击 User config](assets/trust-hook-1.png)

3. 在弹出的窗口里点击 **`Trust all`**（或单条的 `Trust`）并开启开关：

![点击 Trust all 信任 UserPromptSubmit Hook](assets/trust-hook-2.png)

4. 最后**开一个新对话**，就能跟雾岛澄聊起来啦！

---

## 换一个你喜欢的角色？

打开 `~/.codex/soul.md`，改两处就能变成任何你想要的搭档：

1. 改开头的 **`# Personality & Living Voice`**（性格与口吻）。
2. 改最底部的 **4 组示范对话**（给几个她平时怎么说话的例子）。

---

## 想恢复原样？完全卸载流程

想切回 Codex 默认状态，选下面任意一种方式就行：

**方式 1：一句话让 Agent 帮你还原**

```text
请帮我参考 https://github.com/hzxwonder/codex-soul-kit 的卸载流程，把 codex 还原回原来的配置
```

**方式 2：手动 3 步还原**

1. 删除 `~/.codex/soul.md` 和 `~/.codex/hooks.json`（如果目录里有安装脚本生成的 `.bak.*` 备份，把它们改回原名即可）：

```bash
rm -f ~/.codex/soul.md ~/.codex/hooks.json
```

2. 打开 `~/.codex/config.toml`，删掉之前加的这 3 行：
   - `personality = "none"`
   - `model_instructions_file = "soul.md"`
   - `conversationDetailMode = "STEPS_PROSE"`

3. 按 **`Cmd + Q`** 退出并重启 Codex Desktop，开一个新对话就彻底恢复默认啦！

---

## 开源协议

[MIT License](LICENSE)

去试试你的新搭档吧！如果你捏出了更好玩的角色，欢迎提 PR 一起分享！
