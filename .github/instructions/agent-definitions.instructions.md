---
applyTo: ".agents/agents/**/*.agent.md,.github/agents/**/*.agent.md,.agents/skills/**"
---

# Editing agent and skill definitions

- For a custom agent, use `.agents/agents/<name>.agent.md`. Give it a
  `description` in YAML frontmatter and describe its role in the body.
- For a skill, use `.agents/skills/<name>/SKILL.md`. Set the frontmatter
  `name` to the directory name and use `description` to say when to use it.
  Keep any supporting scripts or resources with the skill.
- For an imported definition, record its source, pinned version and installation
  method in the [source registry](../../.agents/SOURCES.md).
