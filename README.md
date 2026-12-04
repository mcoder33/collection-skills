# Collection Skills

**English** · [Русский](README.ru.md)

Keep track of what you want to **watch, play, and read** in Notion. Four skills let you manage your collections from a chat. A note about what you loved in one book, game, or film can help you find the next one.

## Give this to your agent

Paste this message into your Codex, Claude Code, or Antigravity chat.

```text
Install Collection Skills from https://github.com/mcoder33/collection-skills for this client and set up my private Notion collections. Follow the repository’s INSTALL.md and run the steps for me.
```

Your agent installs the four skills and checks your Notion connection. If sign-in is needed, you choose the workspace and grant access in Notion. [Open the agent instructions](INSTALL.md)

![A film reel, a handheld console, and an open book sharing a shelf](docs/images/collection-skills-cover.webp)

[Download the latest release](https://github.com/mcoder33/collection-skills/releases/latest) · [Install in Codex](#install-in-codex) · [Get started](#get-started) · [All four skills](#all-four-skills)

## How it works

> Pick three short books for the weekend. I like it when different characters tell their own versions of the same story.

The assistant suggests three books and explains what might appeal to you in each. Reply **“Add the second one.”** It checks the whole catalog for a duplicate, then adds a Notion card with a short description and a cover if one is available.

| In Notion | What you can do |
| --- | --- |
| **Inbox** | Browse large covers, read descriptions, and assign a priority from 1 to 10. The card then leaves the inbox and stays in your queue. You can also say “Add the second one with priority 3” to set it straight away. |
| **In progress** | See the show you’re watching, the game you’re playing, and the book you’re reading on one page. |
| **My reviews** | When you finish a book, select **Finished reading**, choose a single rating, and jot down what you liked or found tedious. **Save** returns you to the reading queue. Films and games follow the same pattern. |

<a name="установка-в-codex"></a>

## Install in Codex

1. Unpack the [latest release](https://github.com/mcoder33/collection-skills/releases/latest) and open a terminal in the extracted folder.
2. Run the installer for Codex (Python 3, no extra packages). It installs all four skills and preserves existing local edits.

   ```sh
   python3 scripts/install.py codex
   ```

3. Connect your Notion workspace, then send the setup request below. The agent guide covers installation checks, sign-in, and resuming setup. [Agent installation guide](INSTALL.md) · [Notion MCP](https://developers.notion.com/guides/mcp/get-started-with-mcp)

<a name="первый-запуск"></a>

## Get started

The skills are written in Russian. You can use them in English and choose English labels for your workspace.

```text
$notion-collection-setup Set up my Notion collections for films and TV, Nintendo Switch games, and books. Use English names for the pages, views, and buttons.
```

Open **My Collections** in Notion. Each catalog has a queue, views for items in progress and finished items, and an **All** table. If you already have a title in mind, send its name or a link. If you’re looking for something new, ask for a shortlist.

<a name="четыре-навыка"></a>

## All four skills

| When to use it | Example request |
| --- | --- |
| [Set up collections](skills/notion-collection-setup/SKILL.md) | `$notion-collection-setup` Add a books section to my existing collections. |
| [Add a title](skills/notion-collection-add/SKILL.md) | `$notion-collection-add` Add the novel from this publisher’s link to my reading queue. |
| [Explore your taste](skills/notion-collection-taste/SKILL.md) | `$notion-collection-taste` Help me figure out what I enjoy in games. |
| [Get recommendations](skills/notion-collection-pick/SKILL.md) | `$notion-collection-pick` Use my reviews to suggest three films for the weekend. |

### Starting with an empty collection

One familiar title is enough. Mention a moment that stayed with you, something you’d like to experience again, or why you stopped halfway through. You can also name several favorites, ask for a prompt, or go straight to recommendations.

If you want future chats to take your reactions into account, say **“Remember my preferences as we discuss my collections.”** You can read and correct what the assistant has learned on your private **My Preferences** page. Adding a title records your interest. You can rate it after you’ve watched, played, or read it. [How preference memory works (in Russian)](skills/notion-collection-taste/references/collection-memory.md)

<details>
<summary><strong>Claude Code and Antigravity</strong></summary>

For Claude Code run `python3 scripts/install.py claude`; for Antigravity run `python3 scripts/install.py antigravity`. Use the same extracted release. [Client paths and verification](INSTALL.md#1-install-the-four-skills)

</details>

<details>
<summary><strong>Updates and migration from agent-skills</strong></summary>

The first standalone release, `v0.14.0`, contains the same four skills as [agent-skills v0.14.0](https://github.com/mcoder33/agent-skills/releases/tag/v0.14.0). If you already installed that version, get future updates here. Your existing commands and Notion pages still work.

Before updating, back up your installed folders and any local edits. Replace all four folders from a single release, including `references/` and `agents/`, then open a new chat. Restore your backups to roll back.

</details>

<details>
<summary><strong>Check the package</strong></summary>

From the repository root, run these commands in a Python 3.12 environment.

```sh
python -m pip install -r tests/requirements.txt
python -m unittest discover -s tests -v
```

[Behavioral test cases (in Russian)](tests/scenarios/notion-collections.md) · [Catalogs, views, and buttons (in Russian)](skills/notion-collection-setup/references/collections.md)

This project does not currently specify a license.

</details>
