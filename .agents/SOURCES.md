# Джерела skills і агентів

Коли додаєте зовнішній skill чи агента, запишіть його локальний шлях, посилання на
першоджерело, версію (тег або SHA коміту) та спосіб встановлення.

| Локальний шлях | Першоджерело | Версія | Ліцензія | Спосіб встановлення |
| --- | --- | --- | --- | --- |
| [`skills/pptx/`](skills/pptx/SKILL.md) | [anthropics/skills — `skills/pptx`](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/pptx) | `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` | Apache-2.0 ([`LICENSE.txt`](skills/pptx/LICENSE.txt)) | Копія каталогу без змін |
| [`skills/pdf/`](skills/pdf/SKILL.md) | [anthropics/skills — `skills/pdf`](https://github.com/anthropics/skills/tree/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/pdf) | `e4bb5d960d87126ff3b3a8af1a104b7db67560ba` | Apache-2.0 ([`LICENSE.txt`](skills/pdf/LICENSE.txt)) | Копія каталогу без змін |
| [`skills/screen-recording/`](skills/screen-recording/SKILL.md) | [github/awesome-copilot — `skills/screen-recording`](https://github.com/github/awesome-copilot/tree/93fc8b9ee3ef56b9b5e7261e6ce92d314cb2c1cf/skills/screen-recording) | `93fc8b9ee3ef56b9b5e7261e6ce92d314cb2c1cf` | MIT ([`LICENSE`](skills/screen-recording/LICENSE)) | Копія каталогу; додано кореневий `LICENSE` репозиторію |

Довіреними вважаються офіційні репозиторії організацій Anthropic і GitHub із явною
ліцензією, що дозволяє розповсюдження. `anthropics/skills/doc-coauthoring` не
додано: каталог не має власної ліцензії, а репозиторій — загальної.

## Призначення для pitch CASSINI Hackathon

| Skill | Задача | Зв'язок із хакатоном |
| --- | --- | --- |
| `pptx` | Створення та редагування колоди `.pptx`, нотатки доповідача, візуальна перевірка слайдів, експорт у PDF. | Наступні версії презентації ([робоча чернетка](../pitch/MVP_Presentation.md), [версія 0.1.0](../pitch/media/MVP_Presentation_0.1.0.md)); фінальний pitch англійською. |
| `pdf` | Витяг тексту, таблиць і зображень із PDF, рендер сторінок, об'єднання та створення PDF. | Робота з [`MVP_Presentation_0.1.0.pdf`](../pitch/media/MVP_Presentation_0.1.0.pdf) і коротким описом проєкту (до 2 сторінок). |
| `screen-recording` | Анімовані GIF-демо з анотаціями через Playwright (браузер) або `mss` (робочий стіл). | Слайд 7 «Demo» та пункт 4 пакета подання — відео або запис екрана прототипу. |

Вимоги до пакета подання та критерії оцінювання описано в
[правилах](../.knowledge/hackathon/rules.md#submission-package) і
[критеріях](../.knowledge/hackathon/evaluation.md) бази знань.

## Відтворення та перевірка

```sh
tmp=$(mktemp -d)
git clone -q --filter=blob:none --no-checkout https://github.com/anthropics/skills.git "$tmp/anthropics"
git -C "$tmp/anthropics" sparse-checkout set --no-cone /skills/pptx/ /skills/pdf/
git -C "$tmp/anthropics" checkout -q e4bb5d960d87126ff3b3a8af1a104b7db67560ba
git clone -q --filter=blob:none --no-checkout https://github.com/github/awesome-copilot.git "$tmp/awesome-copilot"
git -C "$tmp/awesome-copilot" sparse-checkout set --no-cone /skills/screen-recording/ /LICENSE
git -C "$tmp/awesome-copilot" checkout -q 93fc8b9ee3ef56b9b5e7261e6ce92d314cb2c1cf

diff -r "$tmp/anthropics/skills/pptx" .agents/skills/pptx
diff -r "$tmp/anthropics/skills/pdf" .agents/skills/pdf
diff -r -x LICENSE "$tmp/awesome-copilot/skills/screen-recording" .agents/skills/screen-recording
cmp "$tmp/awesome-copilot/LICENSE" .agents/skills/screen-recording/LICENSE
```

Щоб оновити skill, повторіть ці кроки з новим SHA, скопіюйте каталог повністю та
змініть версію в таблиці.

## Залежності та застереження

- `pptx`: `python-pptx`, `Pillow`, `defusedxml`, `lxml`; `pptxgenjs` (npm) для нових
  колод; LibreOffice (`soffice`) і Poppler (`pdftoppm`) для рендеру. Upstream-текст
  стверджує, що `pptxgenjs` «preinstalled» — це стосується середовища Anthropic, не
  цього репозиторію.
- `pdf`: `pypdf`, `pdfplumber`, `reportlab`; для OCR — `pytesseract` і `pdf2image`;
  CLI — `pdftotext`, `qpdf`.
- `screen-recording`: `playwright`, `Pillow`, `imageio`, `numpy`, `scipy`, `mss` і
  `playwright install chromium`. Запис вікна посилається на `find_window()` зі skill
  `ui-screenshots`, який не встановлено; для запису області екрана він не потрібен.
  GIF не має звуку; для демо з озвученням потрібне MP4.
- `pptx/scripts/office/soffice.py`: якщо сокети `AF_UNIX` заблоковано (пісочниця),
  скрипт компілює та підключає через `LD_PRELOAD` бібліотеку
  `$TMPDIR/lo_socket_shim.so`, повторно використовуючи наявний файл без перевірки.
  На спільній машині задайте приватний `TMPDIR` перед запуском.
