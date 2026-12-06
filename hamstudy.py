"""Native desktop reader and practice sessions for HamStudy."""

import json
import os
import random
import re
import tkinter as tk
import webbrowser
from tkinter import font, messagebox, ttk
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

from lessons import BASE_PDF, LESSONS, PASS_RULE, POOL, SECTIONS, SOURCE_TITLES

PAPER = "#fbfaf5"
INK = "#182f31"
MUTED = "#4a6260"
TEAL = "#146257"
PALE = "#dcece5"
LINE = "#c9d6ce"
WHITE = "#ffffff"


DATA = Path(__file__).resolve().parent / "data"
LETTERS = "ABCD"
GALLERY_SECTION = "T6"
REVISED = {"T1C01", "T5A05", "T7A09", "T0A10"}

BOOK_URL = "https://www.kb6nu.com/wp-content/uploads/2026/09/2026-no-nonsense-tech-study-guide-v2-pdf.pdf"
# Printed pages in Dan Romanchik's September 2026 revision. PDF pages include five front pages.
BOOK_PAGES = {
    "T1A": 116, "T1B": 118, "T1C": 120, "T1D": 123, "T1E": 126, "T1F": 129,
    "T2A": 98, "T2B": 98, "T2C": 106, "T3A": 43, "T3B": 40, "T3C": 44,
    "T4A": 91, "T4B": 94, "T5A": 4, "T5B": 16, "T5C": 14, "T5D": 11,
    "T6A": 21, "T6B": 27, "T6C": 31, "T6D": 37, "T7A": 82, "T7B": 85,
    "T7C": 61, "T7D": 88, "T8A": 65, "T8B": 110, "T8C": 113, "T8D": 70,
    "T9A": 52, "T9B": 57, "T0A": 73, "T0B": 76, "T0C": 79,
}


def textbook_url(printed_page=1):
    folder = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share")
    copy = folder / "hamstudy" / "2026-no-nonsense-tech-study-guide-v2.pdf"
    url = copy.as_uri() if copy.is_file() else BOOK_URL
    return f"{url}#page={printed_page + 5}"


def load_chapters():
    chapters = {}
    for block in (DATA / "guide.txt").read_text(encoding="utf-8").split("\n# "):
        group, content = block.removeprefix("# ").split("\n", 1)
        chapters[group] = [line for line in content.splitlines() if line]
    return chapters


def load_groups():
    groups = defaultdict(list)
    for question in json.loads((DATA / "pool.json").read_text(encoding="utf-8")):
        groups[question["id"][:3]].append(question)
    return dict(groups)


def pool_page(question):
    return f"{BASE_PDF}#page={question['page']}"


def load_gallery():
    """Component families for the T6 gallery: photo, working principle and video per part."""
    return json.loads((DATA / "components.json").read_text(encoding="utf-8"))


def video_url(video):
    return f"https://www.youtube.com/watch?v={video['id']}"


def make_exam(groups):
    questions = [random.choice(pool) for pool in groups.values()]
    random.shuffle(questions)
    return questions


def question_set(groups, section):
    return [q for group, pool in groups.items() if group.startswith(section) for q in pool]


def button(parent, title, action, *, primary=False):
    return tk.Button(
        parent, text=title, command=action, bg=TEAL if primary else PAPER,
        fg=WHITE if primary else INK, activebackground=PALE, activeforeground=INK,
        relief="flat", highlightthickness=1, highlightbackground=LINE,
        highlightcolor=TEAL, padx=12, pady=6, cursor="hand2",
    )


def window_size(window, width, height):
    width = min(width, int(window.winfo_screenwidth() * .94))
    height = min(height, int(window.winfo_screenheight() * .86))
    window.geometry(f"{width}x{height}")
    window.minsize(min(640, width), min(440, height))


class Document(tk.Frame):
    """A scrollable, selectable document with native controls and inline figures."""

    def __init__(self, parent):
        super().__init__(parent, bg=PAPER)
        self.text = tk.Text(self, wrap="word", bg=PAPER, fg=INK, relief="flat",
                            highlightthickness=0, padx=34, pady=18, cursor="arrow",
                            width=1, height=1, borderwidth=0, spacing3=5)
        scroll = ttk.Scrollbar(self, command=self.text.yview)
        self.text.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.text.pack(fill="both", expand=True)
        for tag, style in {
            "title": dict(font="Heading", spacing3=12),
            "section": dict(font="Subheading", foreground=TEAL, spacing1=18, spacing3=7),
            "body": dict(font="Reading", spacing2=5, spacing3=11, rmargin=24),
            "bold": dict(font="ReadingBold"),
            "bullet": dict(font="Reading", lmargin1=16, lmargin2=32, rmargin=24,
                           spacing2=4, spacing3=6),
            "tip": dict(font="Reading", foreground=INK, background="#f1efe2",
                        lmargin1=14, lmargin2=14, rmargin=24, spacing1=8,
                        spacing2=4, spacing3=10),
            "equation": dict(font="Reading", foreground=INK, background=PALE,
                             lmargin1=14, lmargin2=14, rmargin=24, spacing1=8,
                             spacing2=4, spacing3=10),
            "meta": dict(font="SmallBold", foreground=MUTED, spacing3=6),
            "good": dict(font="SmallBold", foreground=TEAL),
            "bad": dict(font="SmallBold", foreground="#933c23"),
            "right_mark": dict(font="Reading", foreground=TEAL),
            "wrong_mark": dict(font="Reading", foreground="#933c23"),
            "row": dict(spacing3=10),
            "watch": dict(font="LinkFont", foreground=TEAL, rmargin=24, spacing1=2, spacing3=4),
            "credit": dict(font="Credit", foreground=MUTED, rmargin=24, spacing3=14),
        }.items():
            self.text.tag_configure(tag, **style)
        self.text.tag_raise("bold")
        self.images = []
        self.controls = []
        self.hotspots = []

    def clear(self):
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        for tag in self.hotspots:
            self.text.tag_delete(tag)
        self.hotspots.clear()
        self.text.configure(cursor="arrow")
        self.controls.clear()
        self.images.clear()
        self.text.yview_moveto(0)

    def line(self, value, tag="body"):
        self.text.insert("end", value + "\n", tag)

    def rich_line(self, value, tag="body"):
        parts = re.split(r"(\*\*[^*]+\*\*)", value)
        for part in parts:
            if not part:
                continue
            if part.startswith("**") and part.endswith("**"):
                self.text.insert("end", part[2:-2], (tag, "bold"))
            else:
                self.text.insert("end", part, (tag,))
        self.text.insert("end", "\n", (tag,))

    def render_lines(self, lines):
        for line in lines:
            if not line:
                continue
            if line.startswith("## "):
                self.line(line[3:], "section")
            elif line.startswith("= "):
                self.rich_line(line[2:], "equation")
            elif line.startswith("- "):
                self.rich_line("•  " + line[2:], "bullet")
            elif line.startswith("> "):
                self.rich_line(line[2:], "tip")
            elif line.startswith("@ "):
                label, url = line[2:].split(" | ", 1)
                self.link(label, url)
            else:
                self.rich_line(line, "body")

    def embed(self, widget):
        self.controls.append(widget)
        self.text.window_create("end", window=widget)
        self.text.insert("end", "\n")

    def button_row(self, buttons):
        """Buttons side by side, wrapping onto further lines like words."""
        start = self.text.index("end-1c")
        for widget in buttons:
            self.controls.append(widget)
            self.text.window_create("end", window=widget, padx=2, pady=2)
        self.text.insert("end", "\n")
        self.text.tag_add("row", start, "end-1c")

    def hotspot(self, start, action):
        """Make everything inserted since index `start` open `action` when clicked."""
        tag = f"hotspot{len(self.hotspots)}"
        self.hotspots.append(tag)
        self.text.tag_add(tag, start, "end-1c")
        self.text.tag_bind(tag, "<Button-1>", lambda _: action())
        self.text.tag_bind(tag, "<Enter>", lambda _: self.text.configure(cursor="hand2"))
        self.text.tag_bind(tag, "<Leave>", lambda _: self.text.configure(cursor="arrow"))

    def photo(self, path, action):
        """An inline photograph that runs `action` when clicked."""
        image = tk.PhotoImage(file=str(path))
        self.images.append(image)
        start = self.text.index("end-1c")
        self.text.image_create("end", image=image, pady=4)
        self.hotspot(start, action)
        self.text.insert("end", "\n")

    def text_link(self, value, url, tag):
        """A link drawn as text, so a long title wraps instead of running off the page."""
        start = self.text.index("end-1c")
        self.text.insert("end", value + "  ↗", tag)
        self.hotspot(start, lambda: webbrowser.open(url))
        self.text.insert("end", "\n", tag)

    def link(self, title, url):
        link = tk.Button(self.text, text=title + "  ↗", command=lambda: webbrowser.open(url),
                         relief="flat", anchor="w", cursor="hand2", fg=TEAL, bg=PAPER,
                         activebackground=PALE, activeforeground=INK, font="LinkFont",
                         highlightthickness=1, highlightbackground=PAPER, padx=0, pady=1)
        self.embed(link)

    def figure(self, name):
        image = tk.PhotoImage(file=str(DATA / f"{name}.png")).subsample(2)
        self.images.append(image)
        self.text.image_create("end", image=image)
        self.text.insert("end", "\n")
        self.link(f"Open full-size figure {name}", (DATA / f"{name}.png").as_uri())

    def finish(self):
        self.text.configure(state="disabled")
        self.text.yview_moveto(0)


def setup_fonts(root):
    sans = font.nametofont("TkDefaultFont").actual("family")
    serif = font.nametofont("TkTextFont").actual("family")
    available = set(font.families())
    for candidate in ("Spectral", "Georgia", "Liberation Serif", "Times New Roman"):
        if candidate in available:
            serif = candidate
            break
    # Keep named fonts alive for as long as the Tk interpreter uses them.
    root.study_fonts = [
        font.Font(name="Heading", family=serif, size=22, weight="bold"),
        font.Font(name="Subheading", family=sans, size=13, weight="bold"),
        font.Font(name="Reading", family=serif, size=14),
        font.Font(name="ReadingBold", family=serif, size=14, weight="bold"),
        font.Font(name="SmallBold", family=sans, size=10, weight="bold"),
        font.Font(name="LinkFont", family=sans, size=10, underline=True),
        font.Font(name="Credit", family=sans, size=9),
    ]


class Library:
    def __init__(self, root):
        self.root = root
        root.title("HamStudy · Technician study library")
        window_size(root, 1080, 740)
        root.configure(bg=PAPER)
        setup_fonts(root)
        self.groups = load_groups()
        self.chapters = load_chapters()
        self.gallery = load_gallery()
        self.family = 0
        self.textbook_pages = json.loads((DATA / "textbook-pages.json").read_text(encoding="utf-8"))

        header = tk.Frame(root, bg=INK, padx=20, pady=12)
        header.pack(fill="x")
        tk.Label(header, text="HamStudy", font="Subheading", fg=WHITE, bg=INK).pack(side="left")
        tk.Label(header, text="Technician  /  2026–2030", fg="#c8dcd6", bg=INK,
                 padx=16).pack(side="left")
        button(header, "Practice exam  →", self.exam, primary=True).pack(side="right")

        rail = tk.Frame(root, bg=PALE, padx=12, pady=20)
        rail.pack(side="left", fill="y")
        tk.Label(rail, text="Study sections", font="SmallBold", bg=PALE, fg=MUTED,
                 anchor="w").pack(fill="x", padx=6, pady=(0, 10))
        style = ttk.Style(root)
        style.configure("Sections.Treeview", background=PALE, fieldbackground=PALE,
                        foreground=INK, rowheight=33, borderwidth=0)
        style.map("Sections.Treeview", background=[("selected", TEAL)],
                  foreground=[("selected", WHITE)])
        self.section_list = ttk.Treeview(rail, show="tree", selectmode="browse",
                                         style="Sections.Treeview", height=10)
        self.section_list.column("#0", width=232, minwidth=160)
        short_titles = {"T6": "Electronic components", "T7": "Practical circuits"}
        for code, full_title in SECTIONS.items():
            label = short_titles.get(code, full_title)
            self.section_list.insert("", "end", iid=code, text=f"{code}   {label}")
        self.section_list.pack(fill="both", expand=True)
        self.section_list.bind("<<TreeviewSelect>>", self.select_section)
        button(rail, "Full Technician textbook  ↗",
               lambda: webbrowser.open(textbook_url())).pack(fill="x", pady=(0, 6))
        button(rail, "Official question pool  ↗", lambda: webbrowser.open(POOL)).pack(fill="x")

        pane = tk.Frame(root, bg=PAPER)
        pane.pack(fill="both", expand=True)
        self.tabs = tk.Frame(pane, bg=PAPER, padx=20, pady=10)
        self.tabs.pack(fill="x")
        footer = tk.Frame(pane, bg="#efefe6", padx=16, pady=12)
        footer.pack(side="bottom", fill="x")
        self.scope = tk.StringVar()
        self.scope_box = ttk.Combobox(footer, state="readonly", textvariable=self.scope, width=14)
        self.scope_box.pack(side="left")
        self.scope_box.bind("<<ComboboxSelected>>", lambda _: self.set_length())
        tk.Label(footer, text="Questions", bg=footer["bg"], fg=INK).pack(side="left", padx=(12, 3))
        self.count = ttk.Spinbox(footer, width=4, from_=1, to=10)
        self.count.pack(side="left")
        button(footer, "Start quiz  →", self.quiz, primary=True).pack(side="right")
        self.doc = Document(pane)
        self.doc.pack(fill="both", expand=True)
        self.show_group(next(iter(self.groups)))

    def select_section(self, _event):
        selected = self.section_list.selection()
        if selected:
            code = selected[0]
            if code != self.group[:2]:
                self.show_group(next(g for g in self.groups if g.startswith(code)))

    def set_group(self, group, gallery=False):
        """Point the section rail, lesson tabs and quiz scope at one lesson group."""
        self.group = group
        section = group[:2]
        self.section_list.selection_set(section)
        self.section_list.focus(section)
        self.section_list.see(section)
        for child in self.tabs.winfo_children():
            child.destroy()
        for code in self.groups:
            if code.startswith(section):
                button(self.tabs, code, lambda g=code: self.show_group(g),
                       primary=code == group and not gallery).pack(side="left", padx=(0, 4))
        if section == GALLERY_SECTION:
            button(self.tabs, "Component gallery", self.open_gallery,
                   primary=gallery).pack(side="left", padx=(12, 0))
        self.scope_box.configure(values=[f"Lesson {group}", f"Section {section}"])
        self.scope_box.current(0)
        self.set_length()

    def show_group(self, group):
        self.set_group(group)
        self.read_lesson(in_depth=False)

    def families_for(self, group):
        return [i for i, entry in enumerate(self.gallery) if group in entry["lessons"]]

    def open_gallery(self):
        """Open the gallery where it was left, or at a family the current lesson covers."""
        covering = self.families_for(self.group)
        self.show_gallery(self.family if self.family in covering or not covering else covering[0])

    def show_gallery(self, family):
        """Photo, working principle and video for every part in one component family."""
        self.family = family
        entry = self.gallery[family]
        lessons = entry["lessons"]
        self.set_group(self.group if self.group in lessons else lessons[0], gallery=True)
        doc = self.doc
        doc.clear()
        doc.line(f"{GALLERY_SECTION}    /    {SECTIONS[GALLERY_SECTION]}    /    Component gallery", "meta")
        doc.line(entry["family"], "title")
        doc.button_row(button(doc.text, other["family"], lambda i=index: self.show_gallery(i),
                              primary=index == family)
                       for index, other in enumerate(self.gallery))
        doc.render_lines(entry["about"])
        doc.line("Select a photo or its Watch link to open a video about that part.", "meta")
        for part in entry["parts"]:
            video, photo = part["video"], part["photo"]
            watch = lambda v=video: webbrowser.open(video_url(v))
            doc.line(part["name"], "section")
            doc.photo(DATA / "components" / f"{part['id']}.png", watch)
            doc.render_lines(part["text"])
            doc.text_link(f"Watch  ·  {video['title']}  ·  {video['channel']}  ({video['length']})",
                          video_url(video), "watch")
            doc.text_link(f"Photo  ·  {photo['author']}  ·  {photo['license']}  ·  Wikimedia Commons",
                          photo["source"], "credit")
        doc.finish()

    def gallery_links(self, group):
        """Shortcuts from a lesson to the component families it covers."""
        families = self.families_for(group)
        if not families:
            return
        doc = self.doc
        doc.line("See the real parts", "section")
        doc.line("Photos, how each type works, and a video for every component in this lesson.")
        doc.button_row(button(doc.text, self.gallery[index]["family"] + "  →",
                              lambda i=index: self.show_gallery(i)) for index in families)

    def read_lesson(self, in_depth):
        group = self.group
        title, body, sources = LESSONS[group]
        opening, *chapter = self.chapters[group]
        doc = self.doc
        doc.clear()
        doc.line(f"{group}    /    {SECTIONS[group[:2]]}", "meta")
        doc.line(title, "title")
        if in_depth:
            doc.embed(button(doc.text, "← Essentials", lambda: self.read_lesson(False)))
            doc.render_lines([opening, *chapter])
        else:
            doc.rich_line(opening)
            doc.render_lines(body.splitlines())
            doc.embed(button(doc.text, "Read in depth  →", lambda: self.read_lesson(True),
                             primary=True))
        self.gallery_links(group)
        doc.line("Sources and further reading", "section")
        page = BOOK_PAGES[group]
        doc.link(f"KB6NU · Technician study guide, p. {page}", textbook_url(page))
        doc.link(f"NCVEC · {group} question pool", pool_page(self.groups[group][0]))
        for url in sources:
            label = SOURCE_TITLES.get(url)
            if label is None:
                address = urlsplit(url)
                topic = address.path.rsplit("/", 1)[-1].replace("-", " ")
                label = f"{address.hostname} · {topic}"
            doc.link(label, url)
        if group in {"T6A", "T6C", "T6D"}:
            doc.line("Schematic figures", "section")
            for name in ("T-1", "T-2", "T-3"):
                doc.figure(name)
        doc.finish()

    def quiz_pool(self):
        scope = self.group if self.scope_box.current() == 0 else self.group[:2]
        return question_set(self.groups, scope)

    def set_length(self):
        maximum = len(self.quiz_pool())
        self.count.configure(to=maximum)
        self.count.set(min(maximum, 10))

    def quiz(self):
        pool = self.quiz_pool()
        try:
            count = int(self.count.get())
        except ValueError:
            count = 0
        if not 1 <= count <= len(pool):
            messagebox.showerror("Quiz length", f"Choose 1 to {len(pool)} questions.", parent=self.root)
            self.count.focus_set()
            return
        Attempt(self, random.sample(pool, count), self.scope.get() + " quiz")

    def exam(self):
        Attempt(self, make_exam(self.groups), "Technician practice exam", exam=True)


class Attempt:
    def __init__(self, library, questions, title, exam=False):
        self.library = library
        self.questions = questions
        self.exam = exam
        self.title = title
        self.index = 0
        self.answers = [""] * len(questions)
        self.graded = False
        self.revisiting = False
        self.win = tk.Toplevel(library.root, bg=PAPER)
        self.win.title(title + " · HamStudy")
        window_size(self.win, 900, 740)
        self.win.transient(library.root)
        self.win.protocol("WM_DELETE_WINDOW", self.close)
        self.win.grab_set()
        bar = tk.Frame(self.win, bg=INK, padx=20, pady=12)
        bar.pack(fill="x")
        tk.Label(bar, text=title, font="Subheading", bg=INK, fg=WHITE).pack(side="left")
        self.status = tk.Label(bar, bg=INK, fg=WHITE)
        self.status.pack(side="right")
        self.nav = tk.Frame(self.win, bg=PALE, padx=18, pady=12)
        self.nav.pack(side="bottom", fill="x")
        self.doc = Document(self.win)
        self.doc.pack(fill="both", expand=True)
        self.show()

    def close(self):
        if self.graded or not any(self.answers) or messagebox.askyesno(
            "Leave this attempt?", "Leave and discard your answers?", parent=self.win
        ):
            self.win.destroy()

    def move(self, delta):
        self.index += delta
        self.show()

    def choose(self):
        self.answers[self.index] = self.choice.get()
        self.next.configure(state="normal")

    def skip(self):
        self.answers[self.index] = ""
        if self.index + 1 == len(self.questions):
            self.exam_summary()
        else:
            self.move(1)

    def revisit(self, index):
        self.revisiting = True
        self.index = index
        self.show()

    def exam_summary(self):
        for child in self.nav.winfo_children():
            child.destroy()
        skipped = [i for i, answer in enumerate(self.answers) if not answer]
        self.status.configure(text="Before grading")
        doc = self.doc
        doc.clear()
        doc.line("Exam summary", "title")
        doc.line(f"{len(self.questions) - len(skipped)} of {len(self.questions)} answered", "section")
        if skipped:
            doc.line("Select a skipped question to revisit it. Each question left unanswered earns zero points.")
            for index in skipped:
                title = f"Question {index + 1}   ·   {self.questions[index]['id']}"
                doc.embed(button(doc.text, title, lambda i=index: self.revisit(i)))
        doc.finish()
        button(self.nav, "Return to exam", self.resume_exam).pack(side="left")
        button(self.nav, "Submit for grading", self.submit, primary=True).pack(side="right")

    def resume_exam(self):
        self.revisiting = False
        self.show()

    def submit(self):
        self.missed = [i for i, (q, answer) in enumerate(zip(self.questions, self.answers))
                       if q["answer"] != answer]
        self.graded = True
        self.revisiting = False
        self.index = 0
        self.show()

    def study(self):
        self.library.show_group(self.questions[self.index]["id"][:3])
        self.win.destroy()
        self.library.root.lift()

    def show(self):
        for child in self.nav.winfo_children():
            child.destroy()
        q = self.questions[self.index]
        n = len(self.questions)
        doc = self.doc
        doc.clear()
        if self.graded:
            score = n - len(self.missed)
            summary = f"Score  {score} / {n}   ({score / n:.0%})"
            if self.exam:
                summary += "    ·    " + ("Passed" if score >= 26 else "Below passing score")
            doc.line(summary, "title")
            if self.exam:
                doc.link("Exam passing score · 26 of 35", PASS_RULE)
        self.status.configure(text=f"{'Review' if self.graded else 'Question'}   {self.index + 1} / {n}")
        doc.line(q["id"], "meta")
        doc.line(q["question"], "section" if self.graded else "title")
        match = re.search(r"figure (T-[123])", q["question"], re.I)
        if match:
            doc.figure(match[1].upper())
        self.choice = tk.StringVar(value=self.answers[self.index])
        if self.graded:
            correct = self.choice.get() == q["answer"]
            result = "Correct" if correct else "Missed"
            if not self.answers[self.index]:
                result = "Skipped · unanswered"
            doc.line(result, "good" if correct else "bad")
        for letter, option in zip(LETTERS, q["choices"]):
            if self.graded:
                flags = []
                marker, style = f"{letter}.", "body"
                if letter == q["answer"]:
                    marker, style = "ⒶⒷⒸⒹ"[LETTERS.index(letter)], "right_mark"
                    flags.append("correct answer")
                elif letter == self.choice.get():
                    marker, style = f"× {letter}.", "wrong_mark"
                if letter == self.choice.get():
                    flags.append("your choice")
                suffix = "   ·   " + ", ".join(flags) if flags else ""
                doc.text.insert("end", marker, style)
                doc.line(f"  {option}{suffix}")
            else:
                item = tk.Radiobutton(doc.text, text=f"{letter}.   {option}", value=letter,
                                      variable=self.choice, command=self.choose, bg=PAPER, fg=INK,
                                      activebackground=PALE, selectcolor=WHITE, anchor="w",
                                      justify="left", wraplength=640, padx=8, pady=6,
                                      font="Reading")
                doc.embed(item)
        if self.graded:
            page = self.library.textbook_pages[q["id"]]
            doc.link(f"Read the explanation · KB6NU, p. {page}", textbook_url(page))
            doc.link("NCVEC · official answer key", pool_page(q))
            if q["id"] in REVISED:
                doc.link("NCVEC · revised wording", POOL)
            if q["rule"]:
                doc.line(f"Rule citation  {q['rule']}", "meta")
                for rule in dict.fromkeys(re.findall(r"\b\d+\.\d+", q["rule"])):
                    doc.link(f"47 CFR § {rule}", f"https://www.ecfr.gov/current/title-47/section-{rule}")
        doc.finish()
        if self.revisiting:
            self.next = button(self.nav, "Back to summary", self.exam_summary, primary=True)
            self.next.pack(side="right")
            return
        previous = button(self.nav, "← Previous", lambda: self.move(-1))
        previous.pack(side="left")
        if self.index == 0:
            previous.configure(state="disabled")
        if self.graded:
            others = [i for i in self.missed if i != self.index]
            if others:
                target = next((i for i in others if i > self.index), others[0])
                button(self.nav, "Next missed", lambda: self.move(target - self.index)).pack(side="left")
            button(self.nav, f"Study {q['id'][:3]}", self.study).pack(side="left", padx=10)
        last = self.index + 1 == n
        if self.exam and not self.graded:
            button(self.nav, "Skip question", self.skip).pack(side="left", padx=10)
        if not last:
            self.next = button(self.nav, "Next →", lambda: self.move(1), primary=True)
        elif self.graded:
            self.next = button(self.nav, "Finish review", self.close, primary=True)
        elif self.exam and "" in self.answers[:-1]:
            self.next = button(self.nav, "Review skipped questions", self.exam_summary, primary=True)
        else:
            self.next = button(self.nav, "Submit for grading", self.submit, primary=True)
        self.next.pack(side="right")
        if not self.graded and not self.answers[self.index]:
            self.next.configure(state="disabled")


def launch():
    root = tk.Tk()
    Library(root)
    root.mainloop()


if __name__ == "__main__":
    launch()
