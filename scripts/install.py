"""Install this checkout's four Collection Skills into the calling agent's client."""
import argparse
import errno
import os
from pathlib import Path
import shutil
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
NAMES = tuple("notion-collection-" + role for role in ("setup", "add", "taste", "pick"))


def present(path):
    return path.exists() or path.is_symlink()


def install_unit(destination, files):
    """Publish a complete directory. A repeated or concurrent run checks the winner."""
    action = "Already installed"
    if not present(destination):
        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".collection-install-") as temp:
            staged = Path(temp) / "payload"
            for relative, source in files.items():
                target = staged / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
            try:
                staged.rename(destination)
            except OSError as error:
                if error.errno not in (errno.EEXIST, errno.ENOTEMPTY) or not present(destination):
                    raise
            else:
                action = "Installed"

    if destination.is_dir() and not destination.is_symlink():
        if all((destination / rel).is_file() and (destination / rel).read_bytes() == src.read_bytes()
               for rel, src in files.items()):
            print(action + ":", destination)
            return True
    print("Preserved differing or linked installation:", destination)
    return False


def install(client, home, env):
    skills = {}
    for name in NAMES:
        folder = ROOT / "skills" / name
        if not (folder / "SKILL.md").is_file():
            raise FileNotFoundError(folder / "SKILL.md")
        skills[name] = {f.relative_to(folder): f for f in folder.rglob("*") if f.is_file()}

    if client == "antigravity":
        manifest = Path(".antigravity-plugin/plugin.json")
        files = {manifest: ROOT / manifest}
        for name, payload in skills.items():
            files.update({Path("skills") / name / rel: src for rel, src in payload.items()})
        return install_unit(home / ".gemini/config/plugins/collection-skills", files)

    if client == "codex":
        current = home / ".agents/skills"
        legacy = Path(env.get("CODEX_HOME") or home / ".codex") / "skills"
        roots = list(dict.fromkeys((current.resolve(), legacy.resolve())))
        # Keep an existing setup together, including v0.14.0 and a custom Codex home.
        root = next((r for r in roots if any(present(r / n) for n in NAMES)), current)
    else:
        root = Path(env.get("CLAUDE_CONFIG_DIR") or home / ".claude") / "skills"
        roots = [root]

    ok = True
    for name, files in skills.items():
        existing = [r / name for r in roots if present(r / name)]
        if len(existing) > 1:
            print("Multiple installations to reconcile:", *existing)
            ok = False
            continue
        if not install_unit(existing[0] if existing else root / name, files):
            ok = False
    return ok


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", choices=("codex", "claude", "antigravity"))
    try:
        success = install(parser.parse_args().client, Path.home(), os.environ)
    except OSError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
    sys.exit(0 if success else 1)
