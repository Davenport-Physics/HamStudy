"""Full-text search over the lesson essentials, the in-depth chapters and the component gallery."""

from dataclasses import dataclass
import difflib
import re
import unicodedata

from lessons import LESSONS

MAX_HITS = 50
MIN_QUERY = 2  # a single character matches nearly every passage
EXCERPT_CHARS = 220

_ASCII_FOR = {
    "’": "'", "‘": "'", "“": '"', "”": '"',
    "–": "-", "—": "-", "−": "-", "‑": "-",
    "×": "x", "µ": "u", " ": " ",
}
_INLINE = re.compile(r"\*\*([^*]+)\*\*|\*([^*\n]+)\*")
_WORD = re.compile(r"[a-z][a-z'-]{2,}[a-z]")
_KIND_SCORE = {"title": 300, "heading": 200, "body": 100}
# Words of a question such as "what is the SWR of a dipole" that say nothing about its subject.
_FILLER = frozenset(
    "a an and are as at be by can do does for how i in is it my of on or the to what when "
    "which who why with you".split()
)


def fold(text: str) -> str:
    """Lower-case `text` and spell its typographic characters the way a keyboard does.

    Every character becomes exactly one character, so a position in the result is the same
    position in `text`.
    """
    out = []
    for ch in text:
        if not ch.isascii():
            ch = _ASCII_FOR.get(ch, ch)
            parts = unicodedata.normalize("NFD", ch)
            if len(parts) > 1 and unicodedata.combining(parts[1]):
                ch = parts[0]  # é -> e
        low = ch.lower()
        out.append(low if len(low) == 1 else ch)
    return "".join(out)


def plain_text(markup: str) -> tuple[str, tuple[tuple[int, int], ...]]:
    """Remove the **bold** and *italic* markers, and say where the bold text ended up."""
    out: list[str] = []
    strong: list[tuple[int, int]] = []
    length = cursor = 0
    for match in _INLINE.finditer(markup):
        before = markup[cursor:match.start()]
        bold, italic = match.groups()
        inner = bold if bold is not None else italic
        out += (before, inner)
        length += len(before)
        if bold is not None:
            strong.append((length, length + len(inner)))
        length += len(inner)
        cursor = match.end()
    out.append(markup[cursor:])
    return "".join(out), tuple(strong)


@dataclass(frozen=True)
class Passage:
    """One block of a page: a title, a heading, a paragraph, a bullet or a tip."""

    code: str  # "T9B", or the section code for a gallery page
    crumbs: tuple[str, ...]  # where the block is, outermost first
    group: str  # lesson to open
    family: int | None  # gallery family to open instead, when the block is in the gallery
    in_depth: bool  # the block is on the lesson's "Read in depth" page
    kind: str  # "title", "heading" or "body"
    key: str  # the text the page renders for this block, which is how the block is found again
    text: str
    folded: str
    strong: tuple[tuple[int, int], ...]
    order: int


@dataclass(frozen=True)
class Hit:
    passage: Passage
    spans: tuple[tuple[int, int], ...]  # the matched stretches of `passage.text`, in order
    score: int


@dataclass(frozen=True)
class Results:
    hits: list[Hit]  # best first, at most the limit
    total: int  # how many passages matched before the limit
    partial: bool  # no passage has every word, so these have only some of them
    suggestion: str | None  # the query with its unknown words respelled


def _blocks(lines: list[str]):
    """Yield (kind, key) for each line the page renders as text, as Document.render_lines does."""
    for line in lines:
        if not line or line.startswith(("= ", "@ ")):  # equations and links are not prose
            continue
        if line.startswith("## "):
            yield "heading", line[3:]
        elif line.startswith(("- ", "> ")):
            yield "body", line[2:]
        else:
            yield "body", line


def _merge(spans: list[tuple[int, int]]) -> tuple[tuple[int, int], ...]:
    merged: list[tuple[int, int]] = []
    for start, end in sorted(spans):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
        else:
            merged.append((start, end))
    return tuple(merged)


def excerpt(text: str, spans, width: int = EXCERPT_CHARS) -> list[tuple[str, bool]]:
    """Cut `text` down to about `width` characters around its first match.

    Returns the pieces in order, each with whether it is matched text.
    """
    start, end = 0, len(text)
    if end > width:
        first = spans[0][0] if spans else 0
        start = max(0, min(first - width // 3, end - width))
        if start:
            start = text.find(" ", start, first) + 1 or start
        end = min(len(text), start + width)
        if end < len(text):
            end = max(text.rfind(" ", start, end), spans[0][1] if spans else 0) or end
    pieces = [("… ", False)] if start else []
    cursor = start
    for a, b in spans:
        a, b = max(a, start), min(b, end)
        if a >= b:
            continue
        if a > cursor:
            pieces.append((text[cursor:a], False))
        pieces.append((text[a:b], True))
        cursor = b
    if cursor < end:
        pieces.append((text[cursor:end], False))
    if end < len(text):
        pieces.append((" …", False))
    return pieces


class LessonIndex:
    """Every passage of the study library, searchable by the words it contains."""

    def __init__(self, chapters: dict[str, list[str]], gallery: list[dict]):
        self.passages: list[Passage] = []
        self._vocabulary: list[str] | None = None
        for group, (title, body, _sources) in LESSONS.items():
            opening, *chapter = chapters[group]
            self._add(group, ("Lesson title",), "title", title, group=group)
            essentials = [opening, *body.splitlines()]
            self._add_page(group, (title, "Essentials"), essentials, group=group)
            self._add_page(group, (title, "In depth"), chapter, group=group, in_depth=True)
        for number, entry in enumerate(gallery):
            group = entry["lessons"][0]
            code, family = group[:2], entry["family"]
            place = {"group": group, "family": number}
            self._add(code, ("Component gallery",), "heading", family, **place)
            self._add_page(code, ("Component gallery", family), entry["about"], **place)
            for part in entry["parts"]:
                where = ("Component gallery", family, part["name"])
                self._add(code, where[:2], "heading", part["name"], **place)
                self._add_page(code, where, part["text"], **place)

    def _add_page(self, code, crumbs, lines, **place):
        heading = ()
        for kind, key in _blocks(lines):
            if kind == "heading":
                heading = (plain_text(key)[0],)
                self._add(code, crumbs, kind, key, **place)
            else:
                self._add(code, (*crumbs, *heading), kind, key, **place)

    def _add(self, code, crumbs, kind, key, *, group, family=None, in_depth=False):
        text, strong = plain_text(key)
        lead = len(text) - len(text.lstrip())
        text = text.strip()
        self.passages.append(
            Passage(
                code=code,
                crumbs=crumbs,
                group=group,
                family=family,
                in_depth=in_depth,
                kind=kind,
                key=key,
                text=text,
                folded=fold(text),
                strong=tuple((a - lead, b - lead) for a, b in strong),
                order=len(self.passages),
            )
        )

    @staticmethod
    def terms(query: str) -> list[str]:
        words = (word.strip("\"'.,;:!?()") for word in fold(query).split())
        words = list(dict.fromkeys(word for word in words if word))
        return [word for word in words if word not in _FILLER] or words

    def search(self, query: str, limit: int = MAX_HITS) -> Results:
        terms = self.terms(query)
        if len("".join(terms)) < MIN_QUERY:
            return Results([], 0, False, None)
        phrase = " ".join(terms)
        found: list[tuple[int, Hit]] = []  # (how many of the words matched, hit)
        for passage in self.passages:
            hit = self._match(passage, terms, phrase)
            if hit is not None:
                found.append(hit)
        most = max((count for count, _hit in found), default=0)
        hits = [hit for count, hit in found if count == most]
        hits.sort(key=lambda hit: (-hit.score, hit.passage.order))
        return Results(
            hits=hits[:limit],
            total=len(hits),
            partial=0 < most < len(terms),
            suggestion=self._respell(terms),
        )

    def _match(self, passage: Passage, terms: list[str], phrase: str) -> tuple[int, Hit] | None:
        folded = passage.folded
        spans: list[tuple[int, int]] = []
        matched = 0
        score = _KIND_SCORE[passage.kind]
        code = passage.code.lower()
        for term in terms:
            if passage.kind == "title" and term in (code, code[:2]):
                matched += 1  # "T9B" and "T9" find the lesson by its code
                score += 200 if term == code else 40
                continue
            at = folded.find(term)
            if at < 0:
                continue
            matched += 1
            starts_word = whole_word = emphasized = False
            count = 0
            while at >= 0:
                end = at + len(term)
                spans.append((at, end))
                count += 1
                opens = at == 0 or not folded[at - 1].isalnum()
                starts_word |= opens
                whole_word |= opens and (end == len(folded) or not folded[end].isalnum())
                emphasized |= any(a <= at and end <= b for a, b in passage.strong)
                at = folded.find(term, end)
            score += 25 * starts_word + 15 * whole_word + 20 * emphasized + 2 * min(count, 4)
        if not matched:
            return None
        if len(terms) > 1 and phrase in folded:
            score += 60
        if passage.family is None and not passage.in_depth:
            score += 10  # the essentials state a fact most directly
        return matched, Hit(passage, _merge(spans), score)

    def _respell(self, terms: list[str]) -> str | None:
        """The query with each word the library never uses swapped for the closest one it does."""
        unknown = [t for t in terms if not any(t in p.folded for p in self.passages)]
        if not unknown:
            return None
        if self._vocabulary is None:
            words = {w for p in self.passages for w in _WORD.findall(p.folded)}
            self._vocabulary = sorted(words)
        respelled = list(terms)
        for term in unknown:
            close = difflib.get_close_matches(term, self._vocabulary, n=1, cutoff=0.74)
            if not close:
                return None
            respelled[respelled.index(term)] = close[0]
        return " ".join(dict.fromkeys(respelled))
