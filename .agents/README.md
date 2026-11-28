# Локальні налаштування агентів

Каталог `.agents/` є канонічним розташуванням skills і вихідних файлів custom
agents цього репозиторію.

- Додавайте навички до [`skills/`](skills/) як `<назва>/SKILL.md`. GitHub Copilot
  підтримує цей каталог без окремої копії в `.github/skills/`.
- Створюйте профілі агентів у [`agents/`](agents/) як `<назва>.agent.md`.
  [`.github/agents`](../.github/agents) — символьне посилання на цей самий каталог,
  а не друге місце для редагування.
- [SOURCES.md](SOURCES.md) фіксує першоджерела, версії та спосіб встановлення.

Серед правил репозиторію найвищий пріоритет має [конституція](../.github/constitution.md).
Дотримуйтеся [загальних інструкцій Copilot](../.github/copilot-instructions.md),
а під час редагування визначень — також [вимог до профілів і навичок](../.github/instructions/agent-definitions.instructions.md).
