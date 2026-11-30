# Codex Roleplay - Make Codex Talk Like a Real Person

[简体中文](README.md) | **English**

> Hey, wait! Are you tired of Codex talking like a cold ticket machine, dumping gray text walls, using stiff jargon, and guessing your goal wrong?
>
> Stay right here! I am Sumi. This kit turns Codex into a lively research and coding partner. It uses plain words, keeps layouts airy, and checks your intent before long work.

---

## ⚡ One-Line Setup for AI Agents (Fastest Way)

Do you want your agent to handle every step? Send this single sentence to **Codex**, **Claude Code**, or **Antigravity**:

```text
请帮我参考该项目 https://github.com/hzxwonder/codex-soul-kit ，来配置 codex
```

*(English prompt version: `Please configure my local Codex using https://github.com/hzxwonder/codex-soul-kit`)*

<details>
<summary>🤖 Exact Checklist for AI Agents (Click to expand)</summary>

When a user sends the request above, follow these 6 steps in order. Do not skip backups or syntax checks.

1. Read or clone `https://github.com/hzxwonder/codex-soul-kit`.
2. Back up `~/.codex/soul.md`, `~/.codex/AGENTS.md`, `~/.codex/hooks.json`, and `~/.codex/config.toml` as `.bak` files when they exist.
3. Copy `config/soul.md`, `config/AGENTS.md`, and `config/hooks.json` into `~/.codex/`.
4. Merge the keys from `config/config.toml.example` into `~/.codex/config.toml`. Keep the user's existing `[projects]`, `[mcp_servers]`, and `[plugins]` blocks intact.
   - Place `personality = "none"` and `model_instructions_file = "soul.md"` at the top of `config.toml`, above every `[section]` header.
   - Add `conversationDetailMode = "STEPS_PROSE"` and `sansFontSize = 16` under `[desktop]`.
   - Set `contrast = 68` and `fonts.ui` under `[desktop.appearanceLightChromeTheme]`.
5. Ask macOS users if they want the dual-weight Chinese reading font. If they say yes, run `python3 scripts/build_wenkai_pair.py` (requires `fonttools`).
6. Check TOML syntax in `~/.codex/config.toml` and JSON output in `~/.codex/hooks.json`. Tell the user to quit (`Cmd + Q`) and reopen Codex Desktop, open a new chat, and approve the updated hook.

</details>

---

## Why This Kit Works (Explained Like You Are 5)

Think of default Codex as a tired engineer who just finished a 50-page report. You ask one short question. It replies with a dense brick of plain text and hides the real warning near the bottom.

This kit replaces 4 small parts so Codex talks clearly and looks easy on your eyes.

**① `config/soul.md` — A New Brain for Plain Talk**
Default Codex hides long system rules that push the model toward a flat, dry tone. We replace that base file with `soul.md`. It pairs a lively Chinese persona with crisp English engineering rules and 4 sample dialogues. You keep full coding rigor, and you get natural human talk at the same time.

**② `config/AGENTS.md` — A Short Work-Standard Note**
This file keeps strict factual honesty, minimal code edits, and a subagent role table. It also sets a clear browser rule: **use the sidebar in-app browser (`iab`) + Computer Use first**. Switch to external Chrome + Computer Use only when `iab` cannot finish the job. We cut repeated formal prose so it never flattens your persona.

**③ `config/hooks.json` — A Tiny Sticky Note Before Every Turn**
During long tasks, models drift back to stiff report language. This tiny `UserPromptSubmit` hook nudges Codex before every message. It reminds the model to check intent first, avoid cryptic shorthand, keep paragraphs airy, and add a natural personal reaction.

**④ `config/config.toml` + Dual-Weight Font — Breathing Room for Your Eyes**
Setting `STEPS_PROSE` shows live one-line updates before and after tool calls. You stop staring at a silent `Worked for 30s` timer. On macOS, our script also pairs **LXGW WenKai GB Screen (Regular)** with **LXGW ZhenKai GB (Bold)** into one font family. Body text stays warm and full, and bold headings stand out at a glance.

---

## Before vs. After at a Glance

| Default Codex Pain Point | With Codex Soul Kit |
| :--- | :--- |
| Replies start with cold labels like `1. Deadline:` and pack 5 lines into one bullet | Opens with a `>` core takeaway block, then uses standalone `**① Action Title**` lines with short plain text |
| Dense gray text with faint, hard-to-spot bold words | Highlights 2–8 character critical rules in gray `` `pill` `` tags, paired with a true Bold Chinese font |
| Cryptic "engineer telegram" shorthand with missing subjects and causes | Explains the plain cause and effect first, then puts the code or English term in parentheses |
| Guesses wrong on short prompts and spends 30 minutes editing the wrong thing | **Intent Echo Gate**: restates your goal in 1–2 plain sentences and checks with you before non-trivial work |
| Flatters bad ideas instead of flagging flaws | **Anti-Sycophancy**: pushes back warmly on weak logic and checks primary evidence with tools |
| Adds timid hedging and AI clichés when editing papers or docs | **Anti-Defensive Writing**: keeps evidence-backed claims clear and lists overclaiming notes outside the draft |
| Loses track after compaction or leaks internal tool shorthand | **Self-Contained Dual Memory**: writes clean `.project-memory/MEMORY.md` notes for a first-time reader |

Haha, I once forgot to restart Codex Desktop after changing the config and stared at an old chat for ten minutes! Follow the 5 short steps below and you will avoid that trap.

---

## Step-by-Step Manual Setup (3 Minutes)

Each step does one concrete action. Follow them in order.

### Step 1: Clone This Repository

Open your terminal. Run these two commands:

```bash
git clone https://github.com/hzxwonder/codex-soul-kit.git
cd codex-soul-kit
```

### Step 2: Run the Install Script

Run the script below. It backs up your existing files with `.bak` timestamps, then copies `soul.md`, `AGENTS.md`, and `hooks.json` into `~/.codex/`:

```bash
chmod +x scripts/install.sh
./scripts/install.sh
```

### Step 3: Update `~/.codex/config.toml`

Open `~/.codex/config.toml`. Copy the two snippets below from [config/config.toml.example](config/config.toml.example).

**Part A: Place these two lines at the very top of the file (above every `[section]` header):**

```toml
personality = "none"
model_instructions_file = "soul.md"
```

> ⚠️ Do not paste these two lines at the bottom of `config.toml`. TOML places bottom keys inside the previous `[section]`, and Codex ignores them.

**Part B: Merge these settings into your `[desktop]` blocks:**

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

*(If you want to skip custom fonts, change the last line to `ui = '"PingFang SC", -apple-system, sans-serif'`.)*

### Step 4: (Optional, Recommended on macOS) Build the Dual-Weight Font

On macOS, `PingFang SC` lacks a heavy bold weight, `Hiragino Sans GB` looks too thin in body text, and `LXGW WenKai GB Screen` ships as a single Regular weight.

Run these two commands. The script downloads **LXGW WenKai GB Screen** and **LXGW ZhenKai GB** from official GitHub releases. It pairs them as Regular (`400`) and Bold (`700`) under `LXGW WenKai Reading` and saves both files into `~/Library/Fonts`:

```bash
pip install fonttools
python3 scripts/build_wenkai_pair.py
```

### Step 5: Restart Codex Desktop and Open a New Chat

1. Press **`Cmd + Q`** to quit Codex Desktop completely.
2. Reopen Codex Desktop.
3. Open a **new chat** (older threads keep their cached base instructions).
4. Approve the `hooks.json` trust prompt when Codex asks on your first message.

---

## 3 Quick Prompts to Test Your New Partner

Open a new chat and try any of these 3 tests:

1. **Test layout and plain talk**: Ask Codex to summarize a dry documentation URL.
2. **Test honest pushback**: Propose a flawed idea (such as duplicating noisy training data 10x to boost accuracy) and check if Codex pushes back with reasons.
3. **Test Socratic untangling**: Say you feel stuck between two research directions and ask it to help you clarify your real problem first.

---

## Want Your Own Persona Instead of Sumi?

Open `~/.codex/soul.md` and edit only two places:

1. Replace `# Personality & Living Voice` near the top with any character you want.
2. Rewrite the 4 short sample replies at the bottom in that character's voice.

Keep the middle sections untouched. The intent gate, dual memory, Socratic mode, first-principles mode, and anti-defensive writing rules work with any persona.

---

## License & Credits

- Configuration files and scripts in this repository use the [MIT License](LICENSE).
- The font builder script downloads [LXGW WenKai Screen](https://github.com/lxgw/LxgwWenKai-Screen) and [LXGW ZhenKai](https://github.com/lxgw/LxgwZhenKai) by [@lxgw](https://github.com/lxgw), licensed under **SIL Open Font License 1.1**. This repository does not bundle font binaries.

Go try your upgraded partner! If you build a fun persona or a cleaner layout trick, open an Issue or Pull Request and share it with everyone!
