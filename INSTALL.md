# Install Collection Skills for the user

Use this guide when the user asks you to install or set up [Collection Skills](https://github.com/mcoder33/collection-skills). Run the steps in the client where the user wants the skills. A request to install the skills covers the local package. If the user also asks to set up their Notion collections, continue through the workspace step.

## 1. Install the four skills

Use the user's machine or its persistent agent environment. Choose the client you are running in: `codex`, `claude` (Claude Code), or `antigravity`. If the user named a different target, use that target. If your terminal runs in an ephemeral remote sandbox, first find out whether you can act in the intended installation environment.

From an extracted release **v0.15.0 or later**, run `python3 scripts/install.py CLIENT`, substituting the chosen client. The installer uses only the Python standard library. Starting with just the repository URL, you can obtain the latest stable release and run the same installer as follows. Set the first line to the client you selected.

```sh
client=codex
set -eu
stage=$(mktemp -d)
tag=$(python3 -c 'import json, urllib.request; url="https://api.github.com/repos/mcoder33/collection-skills/releases/latest"; print(json.load(urllib.request.urlopen(url, timeout=30))["tag_name"])')
git clone --quiet --depth 1 --branch "$tag" https://github.com/mcoder33/collection-skills.git "$stage/collection-skills"
python3 "$stage/collection-skills/scripts/install.py" "$client"
```

On a system without Git, download the package and `SHA256SUMS` from the [same release](https://github.com/mcoder33/collection-skills/releases/latest), verify the archive, extract it, and run the installer. On Windows use a temporary directory and the platform's Python 3 launcher.

| Client | Installation target |
| --- | --- |
| Codex | On a fresh install, `~/.agents/skills/`. An existing set in `$CODEX_HOME/skills/` (normally `~/.codex/skills/`) is reused. |
| Claude Code | `$CLAUDE_CONFIG_DIR/skills/` or `~/.claude/skills/`. |
| Antigravity | `~/.gemini/config/plugins/collection-skills/`, with the plugin manifest and the four skill directories. |

The installer reports the paths it installed or found up to date. On a conflict it preserves the existing copy, reports the affected path, and exits with an error. For an update, back up local edits before replacing a differing copy. For Antigravity, also run `agy plugin validate --strict ~/.gemini/config/plugins/collection-skills` and check that it reports four skills.

## 2. Check the Notion connection

For workspace setup, first look for an existing Notion connector and make a read-only call in the intended workspace. A working connection under any name is sufficient. When it is missing, use the client's Notion connection flow. The official remote MCP endpoint is `https://mcp.notion.com/mcp`. For a CLI client with no existing Notion connection, use its command below.

| Client | Connect |
| --- | --- |
| Codex CLI | `codex mcp add notion --url https://mcp.notion.com/mcp`. If prompted to authenticate, complete the browser flow; use `codex mcp login notion` if authentication is still pending. |
| Claude Code | `claude mcp add --transport http --scope user notion https://mcp.notion.com/mcp`, then open `/mcp` in Claude Code to authenticate. |
| Antigravity CLI | `agy mcp add --type http notion https://mcp.notion.com/mcp`, then follow the client's sign-in flow. |

Let the owner sign in and grant access to the intended workspace in Notion. Resume after authorization and verify that the client can read the workspace. [Notion's connection guide](https://developers.notion.com/guides/mcp/get-started-with-mcp)

## 3. Set up the collections and verify

For a request that includes workspace setup, run [notion-collection-setup](skills/notion-collection-setup/SKILL.md) in the user's language. Use its [catalog and button instructions](skills/notion-collection-setup/references/collections.md) and reuse existing collections. If the current chat has Notion tools but has not discovered the new skills yet, read the installed instructions and carry out the setup in this chat. If the client requires a reload to expose new tools, report the installed paths and the exact step that must resume after reload.

Give the user the installation result and a link to the verified collections page when it exists. If authorization, edit access, or the button editor is unavailable, identify the exact remaining action. The optional preference memory is enabled separately at the user's request.
