# Collection Skills

[Русский](README.md) · **English**

Keep track of what you want to **watch, play, and read** in Notion. Four skills let you manage your collections from a chat. A note about what you loved in one book, game, or film can help you find the next one.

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

## Install in Codex

1. Connect Notion to Codex and choose the workspace where you want to keep your collections. Creating catalogs and adding cards requires write access. To configure the buttons, use the connector’s action editor or the Notion app. [Connect to Notion MCP](https://developers.notion.com/guides/mcp/get-started-with-mcp)
2. Download and unpack the [latest release](https://github.com/mcoder33/collection-skills/releases/latest). Open a terminal in the folder containing `README.md` and `skills/`. This command copies the four skills and their supporting files, skipping any you already have.

   ```sh
   skills_dir="${CODEX_HOME:-$HOME/.codex}/skills"
   mkdir -p "$skills_dir"
   for src in skills/notion-collection-*; do
     dest="$skills_dir/${src##*/}"
     if [ -e "$dest" ] || [ -L "$dest" ]; then
       printf 'Already installed: %s\n' "$dest"
     else
       cp -R "$src" "$dest"
     fi
   done
   ```

3. Open a new Codex chat and send the setup request below.

## Get started

The skills are written in Russian. You can use them in English and choose English labels for your workspace.

```text
$notion-collection-setup Set up my Notion collections for films and TV, Nintendo Switch games, and books. Use English names for the pages, views, and buttons.
```

Open **My Collections** in Notion. Each catalog has a queue, views for items in progress and finished items, and an **All** table. If you already have a title in mind, send its name or a link. If you’re looking for something new, ask for a shortlist.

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

To install these as personal Claude Code skills, use the same install command with `skills_dir="$HOME/.claude/skills"` as its first line.

For Antigravity, copy the `.antigravity-plugin/` and `skills/` folders into `~/.gemini/config/plugins/collection-skills/`. Then validate the plugin.

```sh
agy plugin validate --strict ~/.gemini/config/plugins/collection-skills
```

Keep one copy of each skill per client.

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
