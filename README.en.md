# Codex Roleplay - Make Codex Talk Like a Real Person

[简体中文](README.md) | **English**

> Hey, wait! Are you tired of Codex talking like a cold ticket machine, dumping gray text walls, and guessing your goal wrong?
>
> I am Xiaoyi! This kit leaves your fonts and UI theme untouched. It uses 3 tiny config pieces to turn Codex into a lively partner that speaks plain words, keeps layouts airy, and checks your intent first.

---

## ⚡ One-Line Setup for AI Agents

Send this single sentence to **Codex**, **Claude Code**, or **Antigravity**:

```text
请帮我参考该项目 https://github.com/hzxwonder/codex-soul-kit ，来配置 codex
```

*(English prompt: `Please configure my Codex conversation style using https://github.com/hzxwonder/codex-soul-kit`)*

<details>
<summary>🤖 Steps for AI Agents</summary>

1. Back up `~/.codex/soul.md`, `~/.codex/hooks.json`, and `~/.codex/config.toml` when they exist.
2. Copy `config/soul.md` and `config/hooks.json` into `~/.codex/`.
3. Merge `config/config.toml.example` into `~/.codex/config.toml` (`personality = "none"` and `model_instructions_file = "soul.md"` at the top, `conversationDetailMode = "STEPS_PROSE"` under `[desktop]`). Keep existing themes, fonts, and projects untouched.
4. Tell the user to restart Codex Desktop, open **Settings -> Hooks -> User config**, click **Trust all**, and open a new chat.

</details>

---

## See the Difference in 5 Seconds

Same public webpage query, before and after this kit. Dense gray bullets become airy cards, highlight pills, and natural human talk:

![Before vs After real output comparison](assets/before-after.png)

With `STEPS_PROSE` on, Codex sends a quick update before each tool call and reports the result right after:

![Live before and after tool commentary](assets/tool-commentary.png)

---

## How 3 Small Parts Make Codex Feel Alive (ELI5)

![Codex Soul Kit architecture overview](assets/overview.png)

**① `soul.md` — A New Brain for Plain Talk**
Default Codex hides dry rules that make replies sound like official notices. Replacing it with `soul.md` gives you a bright partner who leads with a 10-second takeaway and goes deeper when you ask. It echoes your goal before big edits and pushes back kindly when it spots a flaw.

**② `hooks.json` — A Tiny Sticky Note Before Every Turn**
Models drift back to stiff phrasing during long chats. This short hook nudges Codex before every message to stay lively, avoid jargon, and keep paragraphs airy.

**③ `config.toml` — 3 Behavior Switches**
Disable the built-in cold style, load `soul.md`, and turn on live tool updates. Done!

---

## Tested Setup and Compatibility

- **Tested setup**: **Simplified Chinese chat** · **macOS Codex Desktop App** · **GPT-6 series models**
- **Also works well for (not limited to)**:
  - **Clients and OS**: Codex CLI, plus Windows and Linux setups (on Windows, copy the files from `config/` directly)
  - **Models**: GPT-5 series and other strong instruction-following models that support `model_instructions_file` or custom system prompts
  - **Languages and personas**: Edit the default language, persona, and 4 sample replies in `soul.md` to switch to English, Japanese, or any character you like
  - **Common tasks**: Research lookups, coding and debugging, paper editing without AI clichés, multi-step projects, and untangling unclear ideas

---

## Manual Setup (4 Quick Steps)

### Step 1: Clone the Repo

```bash
git clone https://github.com/hzxwonder/codex-soul-kit.git
cd codex-soul-kit
```

### Step 2: Run the Install Script

The script backs up old files and copies `soul.md` and `hooks.json` into `~/.codex/`:

```bash
./scripts/install.sh
```

### Step 3: Add 3 Lines to `~/.codex/config.toml`

Place these two lines at the **very top** of `~/.codex/config.toml`:

```toml
personality = "none"
model_instructions_file = "soul.md"
```

Add this line under `[desktop]` for live tool updates:

```toml
[desktop]
conversationDetailMode = "STEPS_PROSE"
```

### Step 4: Restart and Trust the Hook

1. Press **`Cmd + Q`** to quit and reopen Codex Desktop.
2. Open **Settings -> Coding -> Hooks**, then click **`User config (1 needs review)`**:

![Open Settings, go to Hooks, and click User config](assets/trust-hook-1.png)

3. Click **`Trust all`** (or click `Trust` on `UserPromptSubmit`):

![Click Trust all to approve UserPromptSubmit](assets/trust-hook-2.png)

4. Open a **new chat** and start talking!

---

## Want Your Own Character?

Open `~/.codex/soul.md` and edit only two places:

1. Change `# Personality & Living Voice` near the top.
2. Rewrite the 4 short sample replies at the bottom in your character's voice.

---

## Uninstall and Restore Your Original Setup

Pick either way to return Codex to its default behavior:

**Option 1: One-Line Restore for AI Agents**

```text
Please restore my Codex config by following the uninstall steps in https://github.com/hzxwonder/codex-soul-kit
```

**Option 2: Manual 3-Step Restore**

1. Remove `~/.codex/soul.md` and `~/.codex/hooks.json` (or rename your `.bak.*` backups back to their original names):

```bash
rm -f ~/.codex/soul.md ~/.codex/hooks.json
```

2. Open `~/.codex/config.toml` and remove these 3 lines:
   - `personality = "none"`
   - `model_instructions_file = "soul.md"`
   - `conversationDetailMode = "STEPS_PROSE"`

3. Press **`Cmd + Q`** to quit and reopen Codex Desktop. Open a new chat to return to the default setup.

---

## License

[MIT License](LICENSE)

Go try your upgraded partner! If you create a fun persona, open a Pull Request and share it!
