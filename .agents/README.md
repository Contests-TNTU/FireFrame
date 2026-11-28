# Локальні налаштування агентів

Каталог `.agents/` є канонічним розташуванням skills і вихідних файлів custom
agents цього репозиторію.

- `.agents/skills/` автоматично виявляється GitHub Copilot як проєктні skills.
- `.agents/agents/` містить вихідні файли custom agents.
- `.github/agents` є символьним посиланням на `.agents/agents`, оскільки VS Code
  виявляє custom agents лише за цим стандартним шляхом.
- [SOURCES.md](SOURCES.md) фіксує першоджерела, версії та спосіб встановлення.

Правила репозиторію залишаються в [`.github/`](../.github/): конституція має
найвищий пріоритет, а `copilot-instructions.md` і модульні інструкції є
обов'язковими для агентів і skills.
