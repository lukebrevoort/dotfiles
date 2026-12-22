# Portable agent skills

Ten personal workflow skills, with their supporting files, live in [`.agents/skills/`](../.agents/skills/). These are the public, portable copies of the personal workflow bundle, not a mirror of agent configuration or chat history.

## Use on a remote worker

Check out the revision you want on the worker. Start a fresh Codex session in this checkout to use its project-local skills. For a different project, copy the entire directories (not only `SKILL.md`) from this checkout into that project's `.agents/skills/`. Review changes before replacing an existing skill. [Codex skill locations](https://developers.openai.com/api/reference/cli#use-the-cli-from-a-coding-agent)

Example from the **target project**, with `SKILL_REPO` set to the absolute path of this checked-out repository:

```sh
: "${SKILL_REPO:?Set SKILL_REPO to the dotfiles checkout}"
test -d "$SKILL_REPO/.agents/skills" || exit 1
mkdir -p .agents/skills
for skill in "$SKILL_REPO"/.agents/skills/*/; do
  test -f "$skill/SKILL.md" || continue
  name=${skill%/}; name=${name##*/}
  if [ -e ".agents/skills/$name" ] || [ -L ".agents/skills/$name" ]; then
    printf 'Already present; left unchanged: %s\n' "$name"
    continue
  fi
  cp -R "$skill" ".agents/skills/$name" || exit 1
done
```

In other clients, use the client's documented project skill directory. No installation is run automatically by dotfiles; nothing changes your global agent configuration. If this bundle is still on a review branch, check out that branch rather than `main`.

## Included

- [design-lineage](../.agents/skills/design-lineage/SKILL.md)
- [explore-design](../.agents/skills/explore-design/SKILL.md)
- [frontend-design](../.agents/skills/frontend-design/SKILL.md)
- [interaction-polish](../.agents/skills/interaction-polish/SKILL.md)
- [luke-art-direction](../.agents/skills/luke-art-direction/SKILL.md)
- [project-hillclimb](../.agents/skills/project-hillclimb/SKILL.md)
- [project-skill-audit](../.agents/skills/project-skill-audit/SKILL.md)
- [skill-evaluation](../.agents/skills/skill-evaluation/SKILL.md)
- [verify-evidence](../.agents/skills/verify-evidence/SKILL.md)
- [workflow-preflight](../.agents/skills/workflow-preflight/SKILL.md)

These workflows do not grant tool or account access. Private project settings, references and evidence stay in their separately authorized locations. Project examples are illustrative, not a live queue or approval. Shell helpers in this bundle are invoked explicitly, not on discovery.

## Upstream packages

Bundled product skills, third-party packages, and unmanaged copies are not republished. [Upstream registry](upstream.md) records the verified source for locally installed Cloudflare skills. Install those separately from their documented source if a remote worker needs them; do not assume an unknown local copy can be republished.
