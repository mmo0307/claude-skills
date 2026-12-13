#!/usr/bin/env python3
"""seo_lint.py: SEO-линтер статей (Markdown / MDX / HTML). Только стандартная библиотека.

CLI:
  python3 seo_lint.py FILE [--keyword "основной запрос"] [--json] [--domain example.com]
Хук Claude Code (PostToolUse, Write|Edit|MultiEdit):
  python3 seo_lint.py --hook        # читает JSON события из stdin

Переменные окружения:
  SEO_LINT_DISABLE=1      отключить хук
  SEO_LINT_ALL=1          проверять любые .md/.mdx/.html (не только «похожие на статью»)
  SEO_SITE_DOMAIN=site.com  абсолютные ссылки на этот домен считать внутренними
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import re
import sys
from html.parser import HTMLParser

MD_EXT = {".md", ".mdx", ".markdown"}
HTML_EXT = {".html", ".htm"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "coverage",
             "vendor", ".venv", "venv", "__pycache__", ".turbo", ".cache", ".claude"}
SKIP_NAMES = re.compile(r"^(readme|changelog|claude|agents|skill|license|contributing|"
                        r"code_of_conduct|security|todo|notes?)(\.|$)", re.I)
ARTICLE_PATH = re.compile(r"(^|/)(blog|posts?|articles?|content|news|guides?|insights|"
                          r"статьи|блог|stati|journal|learn|knowledge|wiki)(/|$)", re.I)

STOP = set("""и в во не что он на я с со как а то все она так его но да ты к у же вы за бы по
только ее мне было вот от меня еще нет о из ему теперь когда даже ну вдруг ли если уже или ни
быть был него до вас нибудь опять уж вам ведь там потом себя ничего ей может они тут где есть
надо ней для мы тебя их чем была сам чтоб без будто чего раз тоже себе под будет ж тогда кто
этот того потому этого какой совсем ним здесь этом один почти мой тем чтобы нее сейчас были куда
зачем всех никогда можно при наконец два об другой хоть после над больше тот через эти нас про
всего них какая много разве три эту моя впрочем хорошо свою этой перед иногда лучше чуть том нельзя
такой им более всегда конечно всю между это как the a an and or of to in for on with by at from is
are be as it this that how what why your you vs""".split())

CLICHES_RU = ["в современном мире", "в наше время", "в эпоху цифров", "в современных реалиях",
              "давайте разберемся", "давайте рассмотрим", "давайте погрузимся", "погрузимся в",
              "окунемся в", "стоит отметить", "важно отметить", "следует отметить",
              "стоит подчеркнуть", "не секрет, что", "ни для кого не секрет",
              "играет ключевую роль", "играет важную роль", "неотъемлемой частью",
              "в заключение", "подводя итог", "в этой статье мы расскажем", "в данной статье",
              "открывает новые возможности", "это не просто", "все, что нужно знать",
              "в мире, где", "без лишних слов"]
CLICHES_EN = ["in today's fast-paced", "in today's digital", "ever-evolving landscape",
              "in the realm of", "delve into", "let's delve", "it's important to note",
              "it is important to note", "it's worth noting", "in conclusion", "to sum up",
              "at the end of the day", "unlock the power", "game-changer", "game changer",
              "navigate the complexities", "a testament to", "whether you're a",
              "look no further", "embark on", "tapestry", "seamless", "leverage", "robust",
              "elevate your"]
BAD_ANCHORS = {"тут", "здесь", "по ссылке", "подробнее", "читать далее", "читать",
               "ссылка", "перейти", "click here", "here", "read more", "link", "this", "more"}
FAQ_RE = re.compile(r"(faq|частые вопросы|часто задаваемые|вопросы и ответы|"
                    r"frequently asked|questions)", re.I)
PLACEHOLDER_RE = re.compile(r"(\[ДАННЫЕ|\[DATA|\[ВСТАВ|\bTODO\b|lorem ipsum|XX ?%|\[TBD)", re.I)
HIDDEN_RE = re.compile(r"(display\s*:\s*none|visibility\s*:\s*hidden|font-size\s*:\s*0(px)?\b|"
                       r"opacity\s*:\s*0(\.0+)?\s*[;\"']|text-indent\s*:\s*-\d{3,}|"
                       r"left\s*:\s*-\d{4,}px)", re.I)
WORD_RE = re.compile(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*", re.U)
YEAR_RE = re.compile(r"\b(20[1-3]\d)\b")


# ----------------------------------------------------------------- helpers
def norm(s: str) -> str:
    return (s or "").lower().replace("ё", "е").replace("’", "'")


def words(s: str) -> list[str]:
    return WORD_RE.findall(norm(s))


def stem(w: str) -> str:
    """Грубый «стеммер» по префиксу: хватает для морфологии в проверках присутствия."""
    return w if len(w) <= 4 else w[:max(4, len(w) - 2)]


def stems(s: str) -> list[str]:
    return [stem(w) for w in words(s)]


def kw_stems(kw: str) -> list[str]:
    return [stem(w) for w in words(kw) if w not in STOP] or [stem(w) for w in words(kw)]


def covers(text: str, kw: str, ratio: float = 1.0) -> bool:
    ks = kw_stems(kw)
    if not ks:
        return False
    ts = stems(text)
    hit = sum(1 for k in ks if any(t.startswith(k) or k.startswith(t) and len(t) >= 4 for t in ts))
    return hit >= max(1, round(len(ks) * ratio))


def phrase_hits(tokens: list[str], kw: str) -> int:
    ks = kw_stems(kw)
    if not ks:
        return 0
    toks = [stem(t) for t in tokens if t not in STOP]
    n, hits = len(ks), 0
    for i in range(len(toks) - n + 1):
        if all(toks[i + j].startswith(ks[j]) for j in range(n)):
            hits += 1
    return hits


def is_cyr(s: str) -> bool:
    letters = [c for c in s if c.isalpha()]
    return bool(letters) and sum(1 for c in letters if "а" <= c.lower() <= "я" or c in "ёЁіїєґІЇЄҐ") / len(letters) > 0.5


# ----------------------------------------------------------------- frontmatter
def parse_frontmatter(text: str) -> tuple[dict, str, bool]:
    m = re.match(r"^﻿?---\s*\n(.*?)\n---\s*\n?", text, re.S)
    if not m:
        return {}, text, False
    data: dict = {}
    parent = None
    last_key = None
    for raw in m.group(1).splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip())
        line = raw.strip()
        if line.startswith("- "):
            key = last_key
            if key:
                cur = data.get(key)
                if not isinstance(cur, list):
                    cur = []
                cur.append(line[2:].strip().strip("'\""))
                data[key] = cur
            continue
        km = re.match(r"^([\w.-]+)\s*:\s*(.*)$", line)
        if not km:
            continue
        k, v = km.group(1), km.group(2).strip()
        if indent == 0:
            parent = k if v == "" else None
            full = k
        else:
            full = f"{parent}.{k}" if parent else k
        if v.startswith("[") and v.endswith("]"):
            v = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
        elif v and v[0] in "'\"" and v[-1:] == v[0]:
            v = v[1:-1]
        data[full] = v
        last_key = full
    return data, text[m.end():], True


def fm_get(fm: dict, *keys: str):
    for k in keys:
        for kk in (k, f"seo.{k}", f"meta.{k}"):
            if kk in fm and fm[kk] not in ("", [], None):
                return fm[kk]
    return None


# ----------------------------------------------------------------- HTML parser
class PageHTML(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.meta: dict[str, str] = {}
        self.headings: list[tuple[int, str]] = []
        self.imgs: list[dict] = []
        self.links: list[tuple[str, str]] = []
        self.lang = None
        self.canonical = None
        self.jsonld = 0
        self.has_article = False
        self.text_parts: list[str] = []
        self._stack: list[str] = []
        self._cur_h = None
        self._cur_a = None
        self._in_title = False
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta[key] = a.get("content", "")
        elif tag == "link" and "canonical" in a.get("rel", "").lower():
            self.canonical = a.get("href")
        elif tag == "script":
            self._skip += 1
            if "ld+json" in a.get("type", ""):
                self.jsonld += 1
        elif tag in ("style", "noscript"):
            self._skip += 1
        elif tag == "article":
            self.has_article = True
        elif re.fullmatch(r"h[1-6]", tag):
            self._cur_h = [int(tag[1]), ""]
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "a":
            self._cur_a = [a.get("href", ""), ""]

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag in ("script", "style", "noscript"):
            self._skip = max(0, self._skip - 1)
        elif re.fullmatch(r"h[1-6]", tag) and self._cur_h:
            self.headings.append((self._cur_h[0], self._cur_h[1].strip()))
            self._cur_h = None
        elif tag == "a" and self._cur_a:
            self.links.append((self._cur_a[1].strip(), self._cur_a[0]))
            self._cur_a = None
        elif tag in ("p", "div", "li", "br", "section", "article"):
            self.text_parts.append("\n\n")

    def handle_data(self, data):
        if self._skip:
            return
        if self._in_title:
            self.title += data
            return
        if self._cur_h is not None:
            self._cur_h[1] += data
        if self._cur_a is not None:
            self._cur_a[1] += data
        self.text_parts.append(data)


# ----------------------------------------------------------------- markdown extraction
def md_extract(body: str):
    lines = body.splitlines()
    out, headings, in_code = [], [], False
    for ln in lines:
        if re.match(r"^\s*(```|~~~)", ln):
            in_code = not in_code
            continue
        if in_code:
            continue
        if re.match(r"^\s*(import|export)\s", ln):
            continue
        hm = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", ln)
        if hm:
            headings.append((len(hm.group(1)), hm.group(2).strip()))
        out.append(ln)
    clean = "\n".join(out)
    for hm in re.finditer(r"<h([1-6])[^>]*>(.*?)</h\1>", clean, re.S | re.I):
        headings.append((int(hm.group(1)), re.sub(r"<[^>]+>", "", hm.group(2)).strip()))
    imgs = [{"alt": m.group(1), "src": m.group(2)} for m in re.finditer(r"!\[([^\]]*)\]\(([^)\s]+)[^)]*\)", clean)]
    for m in re.finditer(r"<img\b[^>]*>", clean, re.I):
        tag = m.group(0)
        am = re.search(r"\balt\s*=\s*(\{[^}]*\}|\"[^\"]*\"|'[^']*')", tag)
        imgs.append({"alt": am.group(1).strip("{}\"'") if am else None, "src": tag[:60], "html": True})
    links = [(m.group(1), m.group(2)) for m in re.finditer(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)[^)]*\)", clean)]
    links += [(re.sub(r"<[^>]+>", "", m.group(2)).strip(), m.group(1))
              for m in re.finditer(r"<a\b[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", clean, re.S | re.I)]
    # plain text
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", clean)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"`[^`]*`", " ", t)
    t = re.sub(r"^\s*#{1,6}\s+", "", t, flags=re.M)
    t = re.sub(r"[*_~>|]", " ", t)
    return t, headings, imgs, links, clean


def paragraphs_md(clean: str) -> list[str]:
    res = []
    for block in re.split(r"\n\s*\n", clean):
        b = block.strip()
        if not b or re.match(r"^(#|\||[-*+]\s|\d+[.)]\s|<|>|!\[|```)", b):
            continue
        res.append(re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", b))
    return res


# ----------------------------------------------------------------- lint
def lint(path: str, keyword: str | None = None, domain: str | None = None) -> dict:
    with open(path, encoding="utf-8", errors="replace") as f:
        raw = f.read()
    ext = os.path.splitext(path)[1].lower()
    errors, warns, infos = [], [], []
    E, W, I = errors.append, warns.append, infos.append
    domain = (domain or os.environ.get("SEO_SITE_DOMAIN") or "").lower().removeprefix("www.")
    year_now = _dt.date.today().year

    fm, has_fm, profile = {}, False, "article"
    if ext in HTML_EXT:
        p = PageHTML()
        p.feed(raw)
        title = p.title.strip()
        desc = p.meta.get("description", "").strip()
        headings, imgs, links = p.headings, p.imgs, p.links
        text = "".join(p.text_parts)
        paras = [x.strip() for x in re.split(r"\n\s*\n", text) if len(x.split()) > 5]
        profile = "article" if p.has_article else "page"
        slug = None
        author = p.meta.get("author") or ("author" if re.search(r'rel=["\']author|class=["\'][^"\']*author', raw) else None)
        date = p.meta.get("article:published_time") or ("date" if "<time" in raw else None)
        updated = p.meta.get("article:modified_time")
        if not p.lang:
            W("Нет атрибута <html lang> (язык страницы).")
        if "viewport" not in p.meta:
            W("Нет <meta name=\"viewport\"> (mobile-first indexing).")
        if "noindex" in p.meta.get("robots", "").lower() or "noindex" in p.meta.get("googlebot", "").lower():
            W("Страница закрыта meta robots noindex, в индекс она не попадёт. Так задумано?")
        if not p.canonical:
            I("Нет <link rel=\"canonical\">.")
        if not p.meta.get("og:title") or not p.meta.get("og:description"):
            I("Нет OG-тегов (og:title / og:description / og:image).")
        if not p.jsonld:
            I("Нет JSON-LD разметки (Article/BlogPosting + BreadcrumbList).")
        if "keywords" in p.meta:
            I("meta keywords Google не использует, тег можно убрать.")
        if HIDDEN_RE.search(raw):
            W("Найдены стили скрытия (display:none / font-size:0 / opacity:0…). Скрытый текст запрещён spam policies; "
              "аккордеоны, табы и меню допустимы.")
        if not keyword:
            keyword = None
    else:
        fm, body, has_fm = parse_frontmatter(raw)
        title = str(fm_get(fm, "title", "metaTitle", "meta_title", "seoTitle") or "").strip()
        desc = str(fm_get(fm, "description", "metaDescription", "meta_description") or "").strip()
        slug = fm_get(fm, "slug", "permalink")
        author = fm_get(fm, "author", "authors")
        date = fm_get(fm, "date", "published", "publishDate", "pubDate", "datePublished", "created")
        updated = fm_get(fm, "updated", "lastmod", "modified", "dateModified", "updatedDate", "lastUpdated")
        text, headings, imgs, links, clean = md_extract(body)
        paras = paragraphs_md(clean)
        if not keyword:
            kw = fm_get(fm, "keyword", "focus_keyword", "focusKeyword", "primary_keyword", "primaryKeyword")
            keyword = kw if isinstance(kw, str) else (kw[0] if isinstance(kw, list) and kw else None)
        if HIDDEN_RE.search(clean):
            W("Найдены стили скрытия (display:none / font-size:0 / opacity:0…). Скрытый текст запрещён spam policies; "
              "аккордеоны и табы допустимы.")

    tokens = words(text)
    wc = len(tokens)
    ru = is_cyr(text)
    stats = {"words": wc, "lang": "ru" if ru else "en", "profile": profile, "keyword": keyword}
    sev_meta = E if (has_fm or ext in HTML_EXT) else W  # без frontmatter мета, возможно, в коде страницы

    # --- title
    if not title:
        sev_meta("Нет title (frontmatter `title` / <title>).")
    else:
        tl = len(title)
        stats["title_len"] = tl
        if tl < 30:
            W(f"Title короткий: {tl} симв. (рекомендуется 50–60).")
        elif tl > 65:
            W(f"Title длинный: {tl} симв. Google обрежет его после ~60 (по ширине в пикселях).")
        ys = [int(y) for y in YEAR_RE.findall(title)]
        if ys and max(ys) < year_now:
            W(f"В title устаревший год {max(ys)}. Обновите контент и год или уберите год.")
        if desc and norm(title) == norm(desc):
            W("Title и description совпадают.")
    # --- description
    if not desc:
        sev_meta("Нет meta description (frontmatter `description` / <meta name=\"description\">).")
    else:
        dl = len(desc)
        stats["desc_len"] = dl
        if dl < 110:
            W(f"Description короткий: {dl} симв. (рекомендуется 120–160).")
        elif dl > 165:
            W(f"Description длинный: {dl} симв. Обрежется после ~160.")
    # --- slug
    if slug and isinstance(slug, str):
        s = slug.strip("/").split("/")[-1]
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", s):
            W(f"Slug «{s}»: используйте латиницу в нижнем регистре и дефисы.")
        elif len(s.split("-")) > 7 or len(s) > 75:
            W(f"Slug «{s}» длинный: оптимально 3–5 слов.")
        if YEAR_RE.search(s):
            I("В slug есть год. При обновлении статьи URL придётся менять, лучше без года.")

    # --- headings
    h1 = [h for lvl, h in headings if lvl == 1]
    if len(h1) > 1:
        E(f"Несколько H1 ({len(h1)}): оставьте один.")
    elif not h1:
        if title and ext not in HTML_EXT:
            I("H1 в тексте нет, обычно его выводит шаблон из title. Проверьте вёрстку.")
        else:
            E("Нет H1.")
    if h1 and title and not covers(h1[0], title, 0.3):
        W("H1 и title почти не пересекаются по смыслу. Пользователь должен узнать страницу из сниппета.")
    prev = 1
    for lvl, h in headings:
        if not h.strip():
            E("Пустой заголовок.")
        if lvl > prev + 1 and lvl != 1:
            W(f"Пропуск уровня заголовка: H{prev} → H{lvl} («{h[:50]}»).")
            break
        prev = lvl
    h2 = [h for lvl, h in headings if lvl == 2]
    stats["h2"] = len(h2)
    dups = {h for h in h2 if h2.count(h) > 1}
    if dups:
        W(f"Повторяющиеся H2: {', '.join(list(dups)[:3])}.")
    if profile == "article" and wc > 600 and len(h2) < 2:
        W(f"Мало H2 ({len(h2)}) для {wc} слов: разбейте текст на разделы-вопросы.")
    generic = [h for h in h2 if norm(h).strip(" .:") in {"введение", "заключение", "основная часть", "вывод",
                                                        "introduction", "conclusion"}]
    if generic:
        I(f"Безликие заголовки ({', '.join(generic)}): лучше назвать по смыслу.")

    # --- content
    if profile == "article":
        if wc < 300:
            W(f"Мало текста: {wc} слов. Проверьте, закрыт ли интент (риск thin content).")
        if paras:
            first = len(paras[0].split())
            if first > 120:
                W(f"Лид длинный ({first} слов). Прямой ответ должен уложиться в первые 2–3 предложения.")
        long_p = [p for p in paras if len(p.split()) > 120]
        if long_p:
            W(f"Длинные абзацы: {len(long_p)} шт. (>120 слов). Пример: «{long_p[0][:60]}…»")
        if not author:
            W("Не указан автор (E-E-A-T, «Who»). Добавьте `author`.")
        if not date:
            W("Нет даты публикации (`date`).")
        if date and updated and str(updated) < str(date):
            W("Дата обновления раньше даты публикации.")
        if wc > 800 and not any(FAQ_RE.search(h) for _, h in headings):
            I("Нет блока FAQ. Вопросы из «Похожих вопросов» добавят длинный хвост.")
        if wc > 1000 and not imgs:
            I("В длинной статье нет изображений (схемы, скриншоты, фото).")
    ph = PLACEHOLDER_RE.findall(raw)
    if ph:
        W(f"Незаполненные плейсхолдеры: {len(ph)} шт. (например, «{ph[0]}…»). Нужны данные от автора.")

    # --- clichés
    low = norm(text)
    found = [c for c in (CLICHES_RU + CLICHES_EN) if c in low]
    if found:
        W(f"ИИ-клише: {', '.join(found[:6])}{' …' if len(found) > 6 else ''}.")
    if not ru and wc > 200:
        dashes = text.count("—")
        if dashes / max(wc, 1) * 1000 > 4:
            W(f"Много длинных тире ({dashes}): в английском тексте это маркер ИИ.")

    # --- keyword
    if keyword:
        lead = " ".join(tokens[:100])
        if title and not covers(title, keyword):
            W(f"Основного запроса «{keyword}» нет в title.")
        if h1 and not covers(h1[0], keyword):
            W(f"Основного запроса нет в H1.")
        elif not h1 and title and not covers(title, keyword):
            pass
        if desc and not covers(desc, keyword, 0.6):
            W("Основного запроса нет в description.")
        if not covers(lead, keyword, 0.8):
            W("Основного запроса нет в первых 100 словах.")
        if h2 and not any(covers(h, keyword, 0.5) for h in h2):
            I("Ни один H2 не содержит основной запрос или его часть.")
        hits = phrase_hits(tokens, keyword)
        dens = hits * max(1, len(kw_stems(keyword))) / max(wc, 1) * 100
        stats["keyword_hits"], stats["keyword_density"] = hits, round(dens, 2)
        if dens > 4 and hits >= 4:
            E(f"Переспам запроса: плотность {dens:.1f}% ({hits} вхожд.). Это keyword stuffing, снизьте до ≤3%.")
        elif dens > 3 and hits >= 3:
            W(f"Высокая плотность запроса: {dens:.1f}% ({hits} вхожд.). Замените часть синонимами.")
        if slug and isinstance(slug, str) and not ru and not covers(slug.replace("-", " "), keyword, 0.5):
            I("Slug не отражает основной запрос.")
    elif profile == "article":
        I("Основной запрос не задан (`keyword` во frontmatter или --keyword), проверка ключа пропущена.")

    # общий перекос частот (возможный stuffing без заданного ключа)
    if wc > 300:
        freq: dict[str, int] = {}
        for t in tokens:
            if t not in STOP and len(t) > 3:
                s = stem(t)
                freq[s] = freq.get(s, 0) + 1
        if freq:
            top, cnt = max(freq.items(), key=lambda x: x[1])
            if cnt >= 15 and cnt / wc > 0.05:
                W(f"Слово «{top}…» встречается {cnt} раз ({cnt / wc:.0%} текста). Проверьте на переспам.")

    # --- images
    missing = [i for i in imgs if i.get("alt") is None]
    empty = [i for i in imgs if i.get("alt") is not None and not str(i.get("alt")).strip()]
    if missing:
        E(f"Изображения без alt: {len(missing)} шт.")
    if empty and ext in MD_EXT:
        E(f"Изображения с пустым alt в Markdown: {len(empty)} шт. Опишите, что на картинке.")
    elif empty:
        I(f"Пустой alt=\"\" у {len(empty)} изображ. Это нормально только для декоративных.")
    bad_alt = [i for i in imgs if i.get("alt") and re.search(r"(\.(jpe?g|png|webp|gif)$|^(image|img|картинка|изображение|фото)\s*\d*$)",
                                                        str(i["alt"]).strip(), re.I)]
    if bad_alt:
        W(f"Неинформативный alt (имя файла или «картинка»): {len(bad_alt)} шт.")

    # --- links
    internal, external, toc, bad = 0, 0, 0, []
    for anchor, href in links:
        h = href.strip().lower()
        if h.startswith("#"):
            toc += 1
            continue
        if h.startswith(("mailto:", "tel:", "javascript:")):
            continue
        if re.match(r"^(https?:)?//", h):
            host = re.sub(r"^(https?:)?//(www\.)?", "", h).split("/")[0]
            if domain and (host == domain or host.endswith("." + domain)):
                internal += 1
            else:
                external += 1
        else:
            internal += 1
        if norm(anchor).strip(" .!:»«\"") in BAD_ANCHORS:
            bad.append(anchor)
    stats.update(internal_links=internal, external_links=external, images=len(imgs))
    if profile == "article":
        if internal == 0:
            W("Нет внутренних ссылок. Добавьте 3–8 ссылок на статьи кластера и родительскую страницу.")
        elif wc > 1000 and internal < 3:
            W(f"Мало внутренних ссылок ({internal}) для {wc} слов.")
        if wc > 800 and external == 0:
            I("Нет ссылок на внешние первоисточники (Trust, цитируемость ИИ).")
    if bad:
        W(f"Неинформативные анкоры: {', '.join(repr(b) for b in bad[:4])}.")

    score = max(0, 100 - 15 * len(errors) - 5 * len(warns))
    return {"file": path, "score": score, "errors": errors, "warnings": warns, "info": infos, "stats": stats}


# ----------------------------------------------------------------- output
def render(r: dict) -> str:
    s = r["stats"]
    head = (f"SEO-линт: {os.path.basename(r['file'])}: {r['score']}/100 · {s.get('words', 0)} слов · "
            f"H2: {s.get('h2', 0)} · внутр. ссылок: {s.get('internal_links', 0)} · внешн.: {s.get('external_links', 0)}")
    if s.get("keyword"):
        head += f" · запрос «{s['keyword']}»: {s.get('keyword_hits', 0)} вхожд. ({s.get('keyword_density', 0)}%)"
    out = [head]
    out += [f"❌ {x}" for x in r["errors"]]
    out += [f"⚠️ {x}" for x in r["warnings"]]
    out += [f"ℹ️ {x}" for x in r["info"]]
    if not (r["errors"] or r["warnings"]):
        out.append("✅ Критичных замечаний нет.")
    return "\n".join(out)


def looks_like_article(path: str, raw: str) -> bool:
    ext = os.path.splitext(path)[1].lower()
    if ext in HTML_EXT:
        return bool(re.search(r"<article\b|<meta[^>]+name=[\"']description", raw, re.I))
    fm, _, has_fm = parse_frontmatter(raw)
    if has_fm and fm_get(fm, "title") and (fm_get(fm, "description", "keyword", "keywords", "focus_keyword")):
        return True
    return bool(ARTICLE_PATH.search(path.replace("\\", "/"))) and (has_fm or re.search(r"^#\s", raw, re.M))


def hook() -> int:
    if os.environ.get("SEO_LINT_DISABLE") == "1":
        return 0
    try:
        ev = json.load(sys.stdin)
    except Exception:
        return 0
    ti = ev.get("tool_input") or {}
    path = ti.get("file_path") or ti.get("path") or ""
    if not path:
        return 0
    if not os.path.isabs(path):
        path = os.path.join(ev.get("cwd") or os.getcwd(), path)
    ext = os.path.splitext(path)[1].lower()
    if ext not in MD_EXT | HTML_EXT or not os.path.isfile(path):
        return 0
    parts = set(path.replace("\\", "/").split("/"))
    if parts & SKIP_DIRS or SKIP_NAMES.match(os.path.basename(path)):
        return 0
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            raw = f.read()
        if os.environ.get("SEO_LINT_ALL") != "1" and not looks_like_article(path, raw):
            return 0
        r = lint(path)
    except Exception:
        return 0
    if not (r["errors"] or r["warnings"]):
        return 0
    report = render(r)
    if r["errors"]:
        out = {"decision": "block",
               "reason": report + "\n\nИсправь ❌ ошибки. ⚠️ предупреждения исправь или объясни, почему они допустимы. "
                                  "Не выдумывай факты, вместо них ставь [ДАННЫЕ: …]."}
    else:
        out = {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                      "additionalContext": report + "\n(Предупреждения SEO-линтера: учти их перед завершением.)"}}
    print(json.dumps(out, ensure_ascii=False))
    return 0


def main(argv: list[str]) -> int:
    if "--hook" in argv:
        return hook()
    import argparse
    ap = argparse.ArgumentParser(description="SEO-линтер статей (md/mdx/html)")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--keyword", "-k")
    ap.add_argument("--domain", "-d")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    results, rc = [], 0
    for fp in a.files:
        if not os.path.isfile(fp):
            print(f"Файл не найден: {fp}", file=sys.stderr)
            rc = 2
            continue
        r = lint(fp, a.keyword, a.domain)
        results.append(r)
        if r["errors"]:
            rc = max(rc, 1)
        if not a.json:
            print(render(r) + "\n")
    if a.json:
        print(json.dumps(results if len(results) != 1 else results[0], ensure_ascii=False, indent=2))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
