"""Live study-page context snapshots and embedded terminal agent commands."""

from dataclasses import dataclass, field
import os
from pathlib import Path
import shutil

APP_DIR = Path(__file__).resolve().parent
CONTEXT_FILE = APP_DIR / ".hamstudy-context.md"
LETTERS = "ABCD"

AGENTS = [
    ("claude", "Claude", "claude"),
    ("codex", "Codex", "codex"),
    ("agy", "Antigravity", "agy"),
    ("shell", "Shell", None),
]

LIVE_NOTE = (
    "HamStudy continuously updates `.hamstudy-context.md` in the working directory "
    "whenever the student switches lessons, toggles Essentials/In-Depth mode, or moves "
    "to another quiz or review question. Whenever the student asks a new question, "
    "re-read `.hamstudy-context.md` if they may have navigated to a different page."
)


@dataclass
class PageContext:
    label: str
    markdown: str
    figures: list[Path] = field(default_factory=list)


def _search_path() -> str:
    parts = [p for p in os.environ.get("PATH", "").split(os.pathsep) if p]
    for extra in (
        str(Path.home() / ".local/bin"),
        "/usr/local/bin",
        "/usr/bin",
    ):
        if extra not in parts and Path(extra).is_dir():
            parts.insert(0, extra)
    return os.pathsep.join(parts)


def resolve_agent_binary(agent_key: str) -> str | None:
    path = _search_path()
    for key, _label, binary in AGENTS:
        if key == agent_key:
            if binary is None:
                return os.environ.get("SHELL") or "/bin/bash"
            return shutil.which(binary, path=path)
    return None


def default_agent_key() -> str:
    for key, _label, _binary in AGENTS:
        if resolve_agent_binary(key):
            return key
    return "shell"


def lesson_context(
    *,
    group: str,
    section_title: str,
    lesson_title: str,
    in_depth: bool,
    lines: list[str],
    textbook_page: int,
    sources: list[tuple[str, str]],
    figures: list[Path],
) -> PageContext:
    mode = "In depth" if in_depth else "Essentials"
    out = [
        f"# HamStudy Current Page — {group} ({mode})",
        "",
        f"- **View:** Study lesson ({mode})",
        f"- **Section:** {group[:2]} — {section_title}",
        f"- **Lesson:** {group} — {lesson_title}",
        f"- **KB6NU Technician Study Guide:** p. {textbook_page}",
        "",
        "## Tutor Instructions",
        "Help the student understand the concepts, physics, circuit intuition, and FCC "
        "Part 97 rules on this page clearly and concisely. Connect explanations back to "
        "the Technician exam material when helpful.",
        "",
        "## Page Content",
        "",
    ]
    for line in lines:
        if not line:
            continue
        if line.startswith("## "):
            out.append(f"### {line[3:]}")
        elif line.startswith("= "):
            out.append(f"Formula: `{line[2:]}`")
        elif line.startswith("@ "):
            label, url = line[2:].split(" | ", 1)
            out.append(f"- Reference: [{label}]({url})")
        else:
            out.append(line)
        out.append("")
    if figures:
        out.append("## Schematic Figures on Page")
        for fig in figures:
            out.append(f"- `{fig.relative_to(APP_DIR)}`")
        out.append("")
    if sources:
        out.append("## Sources & Further Reading")
        for label, url in sources:
            out.append(f"- {label}: {url}")
        out.append("")
    return PageContext(
        label=f"{group} · {mode}",
        markdown="\n".join(out).strip() + "\n",
        figures=list(figures),
    )


def gallery_context(
    *,
    family: str,
    section: str,
    section_title: str,
    lessons: list[str],
    about: list[str],
    parts: list[dict],
) -> PageContext:
    """Snapshot of one gallery family; each part gives its text, video, photo and symbol."""
    out = [
        f"# HamStudy Current Page — {family} (Component gallery)",
        "",
        "- **View:** Component gallery (photo, schematic symbol, working principle, and video "
        "for each part)",
        f"- **Section:** {section} — {section_title}",
        f"- **Component family:** {family}",
        f"- **Related lessons:** {', '.join(lessons)}",
        "",
        "## Tutor Instructions",
        "The student is browsing photographs, schematic symbols, and explanations of real "
        "electronic components. Help them understand how each part works, how to recognize "
        "it on the bench and on a schematic, and where it appears in a radio. Connect "
        "explanations back to the Technician exam material when helpful.",
        "",
        "## Page Content",
        "",
    ]
    for line in about:
        out.extend([line, ""])
    for part in parts:
        out.extend([f"### {part['name']}", ""])
        for line in part["lines"]:
            out.extend([line, ""])
        out.append(f"- Video: [{part['video']}]({part['video_url']})")
        out.append(f"- Photo: `{part['photo'].relative_to(APP_DIR)}`")
        symbol = part["symbol"].relative_to(APP_DIR)
        out.append(f"- Schematic symbol ({part['symbol_name']}): `{symbol}`")
        out.append("")
    return PageContext(
        label=f"Gallery · {family}",
        markdown="\n".join(out).strip() + "\n",
    )


def question_context(
    *,
    attempt_title: str,
    index: int,
    total: int,
    question: dict,
    selected_answer: str,
    graded: bool,
    exam: bool,
    textbook_page: int,
    figures: list[Path],
    score: int | None = None,
) -> PageContext:
    qid = question["id"]
    mode = "Review" if graded else ("Practice exam" if exam else "Quiz")
    out = [
        f"# HamStudy Current Page — {qid} ({mode})",
        "",
        f"- **Session:** {attempt_title}",
        f"- **View:** {'Graded answer review' if graded else 'Active question (ungraded)'}",
        f"- **Question:** {index + 1} of {total} (`{qid}`, group `{qid[:3]}`)",
    ]
    if graded and score is not None:
        status = ""
        if exam:
            status = " · Passed" if score >= 26 else " · Below passing score"
        out.append(f"- **Score:** {score} / {total} ({score / total:.0%}{status})")
    out.append(f"- **KB6NU Explanation:** p. {textbook_page}")
    if graded and question.get("rule"):
        out.append(f"- **FCC Rule Citation:** {question['rule']}")
    out.append("")
    out.append("## Tutor Instructions")
    if graded:
        out.append(
            "The student is reviewing a graded question. Clearly explain why the official "
            "correct answer is right and, if they missed or skipped it, explain the "
            "concept or misconception behind their choice."
        )
    else:
        out.append(
            "The student has NOT submitted this question yet. Do NOT reveal or confirm "
            "which choice letter is correct unless they explicitly ask you to give away "
            "the answer. Instead, explain the underlying concept, formula, or FCC rule "
            "and guide them to reason through the choices."
        )
    out.append("")
    out.append("## Question")
    out.append(question["question"])
    out.append("")
    out.append("## Choices")
    for letter, option in zip(LETTERS, question["choices"]):
        notes = []
        if graded and letter == question["answer"]:
            notes.append("OFFICIAL CORRECT ANSWER")
        if letter == selected_answer:
            notes.append("student's current selection" if not graded else "student's choice")
        suffix = f"  *[{', '.join(notes)}]*" if notes else ""
        out.append(f"- **{letter}.** {option}{suffix}")
    out.append("")
    if graded:
        if not selected_answer:
            result = "Skipped (unanswered)"
        elif selected_answer == question["answer"]:
            result = "Correct"
        else:
            result = f"Missed (chose {selected_answer}, correct is {question['answer']})"
        out.append(f"**Result:** {result}")
        out.append("")
    if figures:
        out.append("## Schematic Figure")
        for fig in figures:
            out.append(f"- `{fig.relative_to(APP_DIR)}`")
        out.append("")
    return PageContext(
        label=f"{qid} · {mode}",
        markdown="\n".join(out).strip() + "\n",
        figures=list(figures),
    )


def summary_context(
    *,
    attempt_title: str,
    questions: list[dict],
    answers: list[str],
    exam: bool = True,
) -> PageContext:
    kind = "exam" if exam else "quiz"
    skipped = [
        f"Question {i + 1} ({q['id']})"
        for i, (q, ans) in enumerate(zip(questions, answers))
        if not ans
    ]
    answered = len(questions) - len(skipped)
    out = [
        f"# HamStudy Current Page — {attempt_title} ({kind.capitalize()} Summary)",
        "",
        f"- **View:** Pre-grading {kind} summary",
        f"- **Answered:** {answered} of {len(questions)}",
        f"- **Skipped:** {len(skipped)}",
        "",
        "## Tutor Instructions",
        f"The student is reviewing their {kind} summary before submitting for grading. "
        "Skipped questions are marked wrong unless the student goes back and answers them. "
        f"Do not reveal {kind} answers unless explicitly asked.",
        "",
    ]
    if skipped:
        out.append("## Skipped Questions")
        for item in skipped:
            out.append(f"- {item}")
        out.append("")
    return PageContext(
        label=f"{kind.capitalize()} summary ({answered}/{len(questions)})",
        markdown="\n".join(out).strip() + "\n",
    )


def write_context(ctx: PageContext) -> Path:
    tmp = CONTEXT_FILE.with_suffix(".md.tmp")
    tmp.write_text(ctx.markdown, encoding="utf-8")
    tmp.replace(CONTEXT_FILE)
    return CONTEXT_FILE


def build_agent_command(agent_key: str, ctx: PageContext) -> tuple[list[str], dict[str, str]]:
    binary = resolve_agent_binary(agent_key)
    env = {
        "PATH": _search_path(),
        "TERM": "xterm-256color",
        "COLORTERM": "truecolor",
        "HAMSTUDY_CONTEXT_FILE": str(CONTEXT_FILE),
    }
    if binary is None:
        return [], env

    if agent_key == "claude":
        system_prompt = (
            "You are a concise, helpful amateur radio (US Technician 2026–2030 exam) "
            "study tutor running inside HamStudy's embedded terminal.\n\n"
            f"{LIVE_NOTE}\n\n"
            "Current page snapshot:\n\n"
            f"{ctx.markdown}"
        )
        return [binary, "--append-system-prompt", system_prompt], env

    if agent_key == "codex":
        prompt = (
            f"I'm studying for the US Technician amateur radio exam in HamStudy "
            f"(currently viewing: {ctx.label}). Read .hamstudy-context.md for the "
            f"exact page I'm on. {LIVE_NOTE} Follow any tutor instructions in that "
            f"file (especially not spoiling ungraded quiz answers). Reply in one "
            f"short sentence confirming the loaded topic, then wait for my question."
        )
        argv = [binary, "-C", str(APP_DIR)]
        for fig in ctx.figures:
            argv.extend(["-i", str(fig)])
        argv.append(prompt)
        return argv, env

    if agent_key == "agy":
        prompt = (
            f"I'm studying for the US Technician amateur radio exam in HamStudy "
            f"(currently viewing: {ctx.label}). Read .hamstudy-context.md for the "
            f"exact page I'm on. {LIVE_NOTE} Follow any tutor instructions in that "
            f"file (especially not spoiling ungraded quiz answers). Reply in one "
            f"short sentence confirming the loaded topic, then wait for my question."
        )
        return [binary, "-i", prompt], env

    # Plain interactive shell
    return [binary], env
