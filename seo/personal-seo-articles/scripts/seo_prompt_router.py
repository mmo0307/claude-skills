#!/usr/bin/env python3
"""UserPromptSubmit-хук: если запрос про написание или оптимизацию SEO-контента,
добавляет в контекст напоминание о процессе скилла personal-seo-articles. Иначе молчит.
Отключение: SEO_LINT_DISABLE=1 или SEO_ROUTER_DISABLE=1."""
import json
import os
import re
import sys

PATTERNS = [
    # «seo/сео» рядом с контентом
    r"\b(seo|сео)\b.{0,60}(стать|текст|пост|контент|блог|лонгрид|копирайт|мета|title|тайтл|заголов|description|описани|article|blog|post|content|copy)",
    r"(стать|текст|пост|контент|блог|лонгрид|article|blog|post|content).{0,60}\b(seo|сео)\b",
    # «напиши статью / лонгрид / пост для блога»
    r"(напиш|написа|созда|подготов|сгенерир|сделай|составь|write|draft|create).{0,40}(стать|лонгрид|пост[а-я]* (для|в) блог|blog post|article)",
    # оптимизация под запрос / ключ
    r"(оптимизир|optimi[sz]).{0,40}(стать|текст|контент|article|blog post|content)",
    r"под\s+(поисков\w+\s+)?(запрос|ключ)",
    # бриф, ТЗ копирайтеру, структура статьи
    r"(бриф|тз|техническ\w+ задани\w+).{0,30}(стать|копирайт|текст)",
    r"(структур|план|outline).{0,20}(стать|article|blog post)",
    r"(мета.?тег|meta.?tag|meta description|мета.?описани)",
]
RX = re.compile("|".join(f"(?:{p})" for p in PATTERNS), re.I | re.S)

MSG = (
    "[hook: personal-seo-articles] Задача похожа на SEO-контент. Используй скилл `personal-seo-articles`: "
    "интент и топ-10 → бриф → структура по типу статьи (references/article-structures.md) → "
    "текст people-first (прямой ответ в начале, information gain, Who/How/Why) → мета "
    "(title 50–60, description 120–160, slug латиницей) → JSON-LD → проверка "
    "`python3 ~/.claude/skills/personal-seo-articles/scripts/seo_lint.py <файл> --keyword \"…\"`. "
    "Не выдумывай факты, цифры, цитаты, отзывы и личный опыт: ставь [ДАННЫЕ: …]. "
    "Соблюдай Google spam policies (нет keyword stuffing, doorway, scaled content, скрытого текста)."
)


def main() -> int:
    if os.environ.get("SEO_LINT_DISABLE") == "1" or os.environ.get("SEO_ROUTER_DISABLE") == "1":
        return 0
    try:
        ev = json.load(sys.stdin)
    except Exception:
        return 0
    prompt = (ev.get("prompt") or "")[:4000]
    if prompt.lstrip().startswith("/personal-seo-articles"):
        return 0  # скилл уже вызван явно
    if RX.search(prompt):
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                 "additionalContext": MSG}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
