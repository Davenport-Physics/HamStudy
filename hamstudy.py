"""Native Qt 6 desktop reader, practice sessions, and embedded agent terminal for HamStudy."""

from collections import defaultdict
import html
import json
import math
import os
from pathlib import Path
import random
import re
import subprocess
import sys
from urllib.parse import urlsplit
import webbrowser


def ensure_qt_python():
    """Re-exec with system Python if this environment lacks PySide6 + QtWebEngine."""
    try:
        import PySide6.QtSvg  # noqa: F401
        import PySide6.QtWebChannel  # noqa: F401
        import PySide6.QtWebEngineWidgets  # noqa: F401
        import PySide6.QtWidgets  # noqa: F401
        return
    except Exception:
        pass
    missing = (
        "HamStudy requires PySide6 (QtWidgets, QtSvg, QtWebEngineWidgets, QtWebChannel). "
        "Start it with `uv run hamstudy.py`, which installs PySide6 into .venv."
    )
    if sys.platform != "linux" or os.environ.get("HAMSTUDY_NO_REEXEC"):
        raise SystemExit(missing)
    system_python = Path("/usr/bin/python3")
    if not system_python.is_file() or system_python.resolve() == Path(sys.executable).resolve():
        raise SystemExit(missing)
    check = subprocess.run(
        [
            str(system_python),
            "-c",
            "import PySide6.QtWidgets, PySide6.QtSvg, PySide6.QtWebEngineWidgets, PySide6.QtWebChannel",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    if check.returncode != 0:
        raise SystemExit(missing)
    env = {**os.environ, "HAMSTUDY_NO_REEXEC": "1"}
    os.execve(str(system_python), [str(system_python), *sys.argv], env)


ensure_qt_python()

from PySide6.QtCore import (  # noqa: E402
    QByteArray,
    QEvent,
    QPoint,
    QPropertyAnimation,
    QRect,
    QRectF,
    QSize,
    Qt,
    QTimer,
)
from PySide6.QtGui import (  # noqa: E402
    QColor,
    QFont,
    QFontDatabase,
    QKeySequence,
    QPainter,
    QPixmap,
    QShortcut,
)
from PySide6.QtSvg import QSvgRenderer  # noqa: E402
from PySide6.QtWidgets import (  # noqa: E402
    QApplication,
    QButtonGroup,
    QComboBox,
    QDialog,
    QFrame,
    QGraphicsDropShadowEffect,
    QGraphicsOpacityEffect,
    QHBoxLayout,
    QLabel,
    QLayout,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QRadioButton,
    QScrollArea,
    QSizePolicy,
    QSpinBox,
    QSplitter,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

try:
    import ziamath  # noqa: E402
except ImportError:  # equation cards then show their LaTeX source
    ziamath = None
else:
    ziamath.config.svg2 = False  # QtSvg draws SVG 1.1

from agent_context import (  # noqa: E402
    AGENTS,
    APP_DIR,
    LETTERS,
    PageContext,
    default_agent_key,
    gallery_context,
    lesson_context,
    question_context,
    resolve_agent_binary,
    summary_context,
    write_context,
)
from history_notes import (  # noqa: E402
    NOTES_BY_ID,
    ContextNote,
    annotate_inline_html,
)
from lesson_search import MIN_QUERY, Hit, LessonIndex, excerpt  # noqa: E402
from lessons import BASE_PDF, LESSONS, PASS_RULE, POOL, SECTIONS, SOURCE_TITLES  # noqa: E402
from qt_terminal import TERM_BAR_BG, TERM_BG, TERM_FG, TerminalPane  # noqa: E402

PAPER = "#fbfaf5"
INK = "#182f31"
MUTED = "#4a6260"
TEAL = "#146257"
TEAL_HOVER = "#1a7a6c"
PALE = "#dcece5"
LINE = "#c9d6ce"
WHITE = "#ffffff"
TIP_BG = "#f1efe2"
FOOTER_BG = "#efefe6"
MARK = "#f6e7a9"  # highlighter behind search matches

DATA = APP_DIR / "data"
REVISED = {"T1C01", "T5A05", "T7A09", "T0A10"}
SHORT_SECTION_TITLES = {"T6": "Electronic components", "T7": "Practical circuits"}
GALLERY_SECTION = "T6"
SYMBOL_SCALE = 1.2  # schematic symbols are drawn 240 x 120 and shown a little larger
EQUATION_PT = 14.5  # typeset equations sit slightly larger than the 13.5 pt body text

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


def symbol_path(symbol) -> Path:
    return DATA / "components" / "symbols" / f"{symbol['file']}.svg"


def symbol_pixmap(path: Path, dpr: float) -> QPixmap:
    """Render a schematic-symbol SVG, sharp at the screen's pixel ratio."""
    renderer = QSvgRenderer(str(path))
    if not renderer.isValid():
        return QPixmap()
    pix = QPixmap(renderer.defaultSize() * (SYMBOL_SCALE * dpr))
    pix.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pix)
    renderer.render(painter)
    painter.end()
    pix.setDevicePixelRatio(dpr)
    return pix


def make_exam(groups):
    questions = [random.choice(pool) for pool in groups.values()]
    random.shuffle(questions)
    return questions


def question_set(groups, section):
    return [q for group, pool in groups.items() if group.startswith(section) for q in pool]


def pick_font_family(candidates: tuple[str, ...], fallback: str) -> str:
    available = set(QFontDatabase.families())
    for name in candidates:
        if name in available:
            return name
    return fallback


def equation_svg(tex: str, size: float) -> bytes | None:
    """Typeset a LaTeX equation as SVG, or return None if it cannot be typeset."""
    if ziamath is None:
        return None
    try:
        return ziamath.Latex(tex, size=size, color=INK).svg().encode("utf-8")
    except Exception:
        return None


def make_button(label: str, callback, *, primary: bool = False, obj_name: str | None = None):
    btn = QPushButton(label)
    btn.setObjectName(obj_name or ("PrimaryBtn" if primary else "SecondaryBtn"))
    btn.setCursor(Qt.CursorShape.PointingHandCursor)
    btn.clicked.connect(lambda _checked=False, cb=callback: cb())
    return btn


def build_stylesheet(sans: str, serif: str) -> str:
    return f"""
QMainWindow, QWidget#RootWidget {{
    background-color: {PAPER};
    color: {INK};
    font-family: "{sans}", sans-serif;
    font-size: 10pt;
}}

QWidget#HeaderBar {{
    background-color: {INK};
    color: {WHITE};
}}

QLabel#BrandLabel {{
    color: {WHITE};
    font-family: "{sans}", sans-serif;
    font-size: 13pt;
    font-weight: 700;
}}

QLabel#SubtitleLabel {{
    color: #c8dcd6;
    font-size: 10pt;
    padding-left: 10px;
}}

QWidget#Rail {{
    background-color: {PALE};
    border-right: 1px solid {LINE};
}}

QLabel#RailHeading {{
    color: {MUTED};
    font-size: 9.5pt;
    font-weight: 700;
    padding: 0 6px 4px 6px;
}}

QListWidget#SectionList {{
    background-color: transparent;
    border: none;
    outline: none;
    font-size: 10pt;
}}

QListWidget#SectionList::item {{
    color: {INK};
    padding: 7px 10px;
    border-radius: 6px;
    margin: 1px 0;
}}

QListWidget#SectionList::item:hover {{
    background-color: #cbe2d8;
}}

QListWidget#SectionList::item:selected {{
    background-color: {TEAL};
    color: {WHITE};
    font-weight: 600;
}}

QWidget#LessonTabs {{
    background-color: {PAPER};
    border-bottom: 1px solid #e6ece7;
}}

QWidget#FooterBar {{
    background-color: {FOOTER_BG};
    border-top: 1px solid {LINE};
}}

QWidget#AttemptBar {{
    background-color: #213d40;
}}

QLabel#AttemptTitle {{
    color: {WHITE};
    font-size: 11.5pt;
    font-weight: 700;
}}

QLabel#AttemptStatus {{
    color: #d3e5df;
    font-size: 10pt;
}}

QWidget#AttemptNav {{
    background-color: {PALE};
    border-top: 1px solid {LINE};
}}

QScrollArea#DocScroll, QWidget#DocCanvas {{
    background-color: {PAPER};
    border: none;
}}

QPushButton#PrimaryBtn {{
    background-color: {TEAL};
    color: {WHITE};
    border: 1px solid {TEAL};
    border-radius: 6px;
    padding: 6px 14px;
    font-weight: 600;
}}

QPushButton#PrimaryBtn:hover {{
    background-color: {TEAL_HOVER};
    border-color: {TEAL_HOVER};
}}

QPushButton#PrimaryBtn:disabled {{
    background-color: #8ab3ac;
    border-color: #8ab3ac;
    color: #eef6f4;
}}

QPushButton#SecondaryBtn {{
    background-color: {PAPER};
    color: {INK};
    border: 1px solid {LINE};
    border-radius: 6px;
    padding: 6px 13px;
    font-weight: 500;
}}

QPushButton#SecondaryBtn:hover {{
    background-color: {PALE};
    border-color: {TEAL};
}}

QPushButton#SecondaryBtn:disabled {{
    color: #93a6a2;
    border-color: #d8e1dc;
}}

QPushButton#HeaderBtn {{
    background-color: #244245;
    color: {WHITE};
    border: 1px solid #355a5e;
    border-radius: 6px;
    padding: 5px 12px;
    font-weight: 500;
}}

QPushButton#HeaderBtn:hover {{
    background-color: #2e5357;
}}

QPushButton#HeaderBtn:checked {{
    background-color: {TEAL};
    border-color: #289080;
}}

QComboBox#AgentCombo {{
    background-color: #244245;
    color: {WHITE};
    border: 1px solid #355a5e;
    border-radius: 6px;
    padding: 4px 10px;
    min-width: 112px;
}}

QComboBox#AgentCombo:hover {{
    background-color: #2e5357;
}}

QComboBox#AgentCombo QAbstractItemView {{
    background-color: {WHITE};
    color: {INK};
    selection-background-color: {TEAL};
    selection-color: {WHITE};
    border: 1px solid {LINE};
    padding: 2px;
}}

QComboBox#ScopeCombo, QSpinBox#CountSpin {{
    background-color: {WHITE};
    color: {INK};
    border: 1px solid {LINE};
    border-radius: 5px;
    padding: 4px 8px;
}}

QPushButton#LinkBtn {{
    background-color: transparent;
    color: {TEAL};
    border: none;
    border-radius: 4px;
    padding: 2px 4px;
    text-align: left;
    font-family: "{sans}", sans-serif;
    font-size: 10pt;
    text-decoration: underline;
}}

QPushButton#LinkBtn:hover {{
    background-color: {PALE};
    color: {INK};
}}

QFrame#TipCard {{
    background-color: {TIP_BG};
    border-left: 3px solid #b89d5b;
    border-radius: 5px;
}}

QFrame#EquationCard {{
    background-color: {PALE};
    border-left: 3px solid {TEAL};
    border-radius: 5px;
}}

QFrame#SymbolCard {{
    background-color: {WHITE};
    border: 1px solid {LINE};
    border-radius: 6px;
}}

QFrame#ChoiceCard {{
    background-color: {PAPER};
    border: 1px solid transparent;
    border-radius: 6px;
}}

QFrame#ChoiceCard:hover {{
    background-color: #eef5f1;
    border-color: {LINE};
}}

QFrame#ChoiceCard[selected="true"] {{
    background-color: #e6f2ec;
    border-color: {TEAL};
}}

QLabel#ChoiceText {{
    font-family: "{serif}", serif;
    font-size: 13.5pt;
    color: {INK};
    background-color: transparent;
}}

QWidget#TerminalPane {{
    background-color: {TERM_BG};
    border-left: 1px solid #22383b;
}}

QWidget#TerminalBar {{
    background-color: {TERM_BAR_BG};
    border-bottom: 1px solid #243b3e;
}}

QLabel#TerminalPill {{
    background-color: #1f373a;
    color: #b7dbd2;
    border-radius: 10px;
    padding: 3px 10px;
    font-size: 9pt;
    font-weight: 600;
}}

QPushButton#TermBtn {{
    background-color: #213a3d;
    color: {TERM_FG};
    border: 1px solid #325256;
    border-radius: 5px;
    padding: 3px 10px;
    font-size: 9.5pt;
}}

QPushButton#TermBtn:hover {{
    background-color: #2b4b4f;
}}

QSplitter::handle {{
    background-color: {LINE};
    width: 5px;
}}

QSplitter::handle:hover {{
    background-color: {TEAL};
}}

QFrame#ContextPopover {{
    background-color: {WHITE};
    border: 1px solid #b6cbc1;
    border-left: 4px solid {TEAL};
    border-radius: 8px;
}}

QLabel#PopoverTitle {{
    font-family: "{sans}", sans-serif;
    font-size: 11pt;
    font-weight: 700;
    color: {INK};
}}

QLabel#PopoverSubtitle {{
    font-family: "{sans}", sans-serif;
    font-size: 9.2pt;
    font-weight: 600;
    color: {TEAL};
}}

QLabel#PopoverBody {{
    font-family: "{serif}", serif;
    font-size: 10.5pt;
    color: {INK};
}}

QFrame#PopoverDetails {{
    background-color: #f4f7f5;
    border: 1px solid #d7e3dd;
    border-radius: 6px;
}}

QLabel#PopoverDetailText {{
    font-family: "{sans}", sans-serif;
    font-size: 9.2pt;
    color: {INK};
}}

QDialog#SearchDialog, QScrollArea#SearchResults, QWidget#SearchCanvas {{
    background-color: {PAPER};
    border: none;
}}

QLineEdit#SearchField {{
    background-color: {WHITE};
    color: {INK};
    border: 1px solid {LINE};
    border-radius: 6px;
    padding: 8px 10px;
    font-family: "{sans}", sans-serif;
    font-size: 12pt;
    selection-background-color: {TEAL};
    selection-color: {WHITE};
}}

QLineEdit#SearchField:focus {{
    border-color: {TEAL};
}}

QLabel#SearchStatus, QLabel#SearchHint {{
    font-family: "{sans}", sans-serif;
    font-size: 9.5pt;
    color: {MUTED};
}}

QFrame#ResultCard {{
    background-color: {PAPER};
    border: 1px solid transparent;
    border-radius: 6px;
}}

QFrame#ResultCard:hover {{
    background-color: #eef5f1;
    border-color: {LINE};
}}

QFrame#ResultCard[selected="true"] {{
    background-color: #e6f2ec;
    border-color: {TEAL};
}}

QFrame#Spotlight {{
    background-color: {MARK};
    border-radius: 6px;
}}
"""


class ChoiceCard(QFrame):
    """Word-wrapped clickable radio choice card for quizzes and exams."""

    def __init__(self, letter: str, option: str, group: QButtonGroup, on_select):
        super().__init__()
        self.setObjectName("ChoiceCard")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setProperty("selected", False)
        self.on_select = on_select
        self.letter = letter

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 8, 12, 8)
        layout.setSpacing(10)

        self.radio = QRadioButton()
        self.radio.setCursor(Qt.CursorShape.PointingHandCursor)
        group.addButton(self.radio)
        layout.addWidget(self.radio, 0, Qt.AlignmentFlag.AlignTop)

        label = QLabel(f"{letter}.   {option}")
        label.setObjectName("ChoiceText")
        label.setWordWrap(True)
        label.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)
        layout.addWidget(label, 1)

        self.radio.toggled.connect(self._on_toggled)

    def _on_toggled(self, checked: bool):
        self.setProperty("selected", checked)
        self.style().unpolish(self)
        self.style().polish(self)
        if checked:
            self.on_select(self.letter)

    def set_checked_quietly(self, checked: bool):
        self.radio.blockSignals(True)
        self.radio.setChecked(checked)
        self.radio.blockSignals(False)
        self.setProperty("selected", checked)
        self.style().unpolish(self)
        self.style().polish(self)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.radio.setChecked(True)
        super().mousePressEvent(event)


class RichLabel(QLabel):
    """Selectable rich-text label that reports hover positions on inline history terms."""

    def __init__(self, on_note_hover=None, parent=None):
        super().__init__(parent)
        self._on_note_hover = on_note_hover
        self._last_pos = QPoint(0, 0)
        self._active_note: str | None = None
        self.setMouseTracking(True)
        self.setOpenExternalLinks(False)
        self.linkHovered.connect(self._handle_link_hovered)
        self.linkActivated.connect(self._handle_link_activated)

    def mouseMoveEvent(self, event):
        self._last_pos = event.position().toPoint()
        super().mouseMoveEvent(event)

    def leaveEvent(self, event):
        if self._active_note is not None:
            self._active_note = None
            if self._on_note_hover is not None:
                self._on_note_hover(None, self, self._last_pos)
        super().leaveEvent(event)

    def _handle_link_hovered(self, href: str):
        if href.startswith("note:"):
            note_id = href[5:]
            self._active_note = note_id
            if self._on_note_hover is not None:
                self._on_note_hover(note_id, self, self._last_pos)
        else:
            if self._active_note is not None:
                self._active_note = None
                if self._on_note_hover is not None:
                    self._on_note_hover(None, self, self._last_pos)

    def _handle_link_activated(self, href: str):
        if href.startswith("note:"):
            note_id = href[5:]
            self._active_note = note_id
            if self._on_note_hover is not None:
                self._on_note_hover(note_id, self, self._last_pos)
        elif href.startswith(("http://", "https://", "file://")):
            webbrowser.open(href)


class ContextPopover(QFrame):
    """Wayland-safe floating in-window hover card for verified term history and sources."""

    def __init__(self, parent: QWidget):
        super().__init__(parent)
        self.setObjectName("ContextPopover")
        self.setMaximumWidth(460)
        self.setMinimumWidth(310)
        self.hide()

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(22)
        shadow.setOffset(0, 5)
        shadow.setColor(QColor(24, 47, 49, 55))
        self.setGraphicsEffect(shadow)

        self._current_note_id: str | None = None
        self._hide_timer = QTimer(self)
        self._hide_timer.setSingleShot(True)
        self._hide_timer.setInterval(260)
        self._hide_timer.timeout.connect(self.hide_now)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 12, 14, 12)
        layout.setSpacing(6)

        self.title_lbl = QLabel()
        self.title_lbl.setObjectName("PopoverTitle")
        self.title_lbl.setWordWrap(True)
        layout.addWidget(self.title_lbl)

        self.subtitle_lbl = QLabel()
        self.subtitle_lbl.setObjectName("PopoverSubtitle")
        self.subtitle_lbl.setWordWrap(True)
        layout.addWidget(self.subtitle_lbl)

        self.body_lbl = QLabel()
        self.body_lbl.setObjectName("PopoverBody")
        self.body_lbl.setWordWrap(True)
        self.body_lbl.setTextFormat(Qt.TextFormat.RichText)
        self.body_lbl.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
            | Qt.TextInteractionFlag.TextSelectableByKeyboard
        )
        layout.addWidget(self.body_lbl)

        self.details_card = QFrame()
        self.details_card.setObjectName("PopoverDetails")
        d_layout = QVBoxLayout(self.details_card)
        d_layout.setContentsMargins(10, 8, 10, 8)
        d_layout.setSpacing(4)
        self.details_lbl = QLabel()
        self.details_lbl.setObjectName("PopoverDetailText")
        self.details_lbl.setWordWrap(True)
        self.details_lbl.setTextFormat(Qt.TextFormat.RichText)
        self.details_lbl.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
            | Qt.TextInteractionFlag.TextSelectableByKeyboard
        )
        d_layout.addWidget(self.details_lbl)
        self.details_card.hide()
        layout.addWidget(self.details_card)

        self.sources_box = QVBoxLayout()
        self.sources_box.setContentsMargins(0, 4, 0, 0)
        self.sources_box.setSpacing(2)
        layout.addLayout(self.sources_box)

    def show_note(self, note: ContextNote, anchor: QWidget, local_pos: QPoint):
        self._hide_timer.stop()
        if self._current_note_id != note.id:
            self._current_note_id = note.id
            self.title_lbl.setText(note.title)
            self.subtitle_lbl.setText(note.subtitle)
            self.body_lbl.setText(
                f'<div style="line-height: 148%;">{html.escape(note.explanation)}</div>'
            )
            if note.details:
                items = "".join(
                    f'<div style="margin: 2px 0; line-height: 142%;">'
                    f'<span style="color:{TEAL}; font-weight:700;">•</span>  '
                    f'{html.escape(line)}</div>'
                    for line in note.details
                )
                self.details_lbl.setText(items)
                self.details_card.show()
            else:
                self.details_card.hide()
            while self.sources_box.count():
                item = self.sources_box.takeAt(0)
                widget = item.widget()
                if widget is not None:
                    widget.hide()
                    widget.setParent(None)
                    widget.deleteLater()
            for label, url in note.sources:
                btn = make_button(
                    f"{label}  ↗", lambda u=url: webbrowser.open(u), obj_name="LinkBtn"
                )
                btn.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
                self.sources_box.addWidget(btn)

        self.adjustSize()
        parent = self.parentWidget()
        if parent is not None:
            pt = anchor.mapTo(parent, local_pos)
            max_w = min(460, max(310, parent.width() - 24))
            w = min(max_w, max(310, self.sizeHint().width()))
            self.setFixedWidth(w)
            self.adjustSize()
            h = self.sizeHint().height()
            margin = 12
            x = max(margin, min(pt.x() - 18, parent.width() - w - margin))
            y = pt.y() + 18
            if y + h > parent.height() - margin:
                y = max(margin, pt.y() - h - 14)
            y = max(margin, min(y, parent.height() - h - margin))
            self.move(x, y)
        self.show()
        self.raise_()

    def schedule_hide(self):
        self._hide_timer.start()

    def hide_now(self):
        self._hide_timer.stop()
        self._current_note_id = None
        self.hide()

    def enterEvent(self, event):
        self._hide_timer.stop()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.schedule_hide()
        super().leaveEvent(event)


class FlowLayout(QLayout):
    """Lays widgets out left to right and wraps them onto further rows, like words."""

    def __init__(self, parent: QWidget | None = None, spacing: int = 6):
        super().__init__(parent)
        self._items = []
        self.setContentsMargins(0, 0, 0, 0)
        self.setSpacing(spacing)

    def addItem(self, item):
        self._items.append(item)

    def count(self):
        return len(self._items)

    def itemAt(self, index):
        return self._items[index] if 0 <= index < len(self._items) else None

    def takeAt(self, index):
        return self._items.pop(index) if 0 <= index < len(self._items) else None

    def expandingDirections(self):
        return Qt.Orientation(0)

    def hasHeightForWidth(self):
        return True

    def heightForWidth(self, width):
        return self._arrange(QRect(0, 0, width, 0), apply=False)

    def setGeometry(self, rect):
        super().setGeometry(rect)
        self._arrange(rect, apply=True)

    def sizeHint(self):
        return self.minimumSize()

    def minimumSize(self):
        size = QSize()
        for item in self._items:
            size = size.expandedTo(item.minimumSize())
        return size

    def _arrange(self, rect: QRect, *, apply: bool) -> int:
        x, y, row_height = rect.x(), rect.y(), 0
        gap = self.spacing()
        for item in self._items:
            hint = item.sizeHint()
            if x > rect.x() and x + hint.width() > rect.x() + rect.width():
                x, y, row_height = rect.x(), y + row_height + gap, 0
            if apply:
                item.setGeometry(QRect(QPoint(x, y), hint))
            x += hint.width() + gap
            row_height = max(row_height, hint.height())
        return y + row_height - rect.y()


class PhotoLabel(QLabel):
    """A photograph that runs a callback when clicked."""

    def __init__(self, pixmap: QPixmap, on_click, tooltip: str = ""):
        super().__init__()
        self.setPixmap(pixmap)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setToolTip(tooltip)
        self.setStyleSheet("padding-top: 4px; padding-bottom: 2px;")
        self.on_click = on_click

    def mouseReleaseEvent(self, event):
        inside = self.rect().contains(event.position().toPoint())
        if event.button() == Qt.MouseButton.LeftButton and inside:
            self.on_click()
        super().mouseReleaseEvent(event)


class EquationView(QWidget):
    """A typeset equation that shrinks to fit when the pane is narrower than it."""

    def __init__(self, svg: bytes, source: str):
        super().__init__()
        self._renderer = QSvgRenderer(QByteArray(svg))
        self._natural = self._renderer.viewBoxF().size()
        policy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        policy.setHeightForWidth(True)
        self.setSizePolicy(policy)
        self.setAccessibleName(source)

    def _scale(self, width: int) -> float:
        return min(1.0, width / self._natural.width())

    def sizeHint(self) -> QSize:
        return QSize(math.ceil(self._natural.width()), math.ceil(self._natural.height()))

    def minimumSizeHint(self) -> QSize:
        return QSize(1, 1)

    def hasHeightForWidth(self) -> bool:
        return True

    def heightForWidth(self, width: int) -> int:
        return math.ceil(self._natural.height() * self._scale(width))

    def paintEvent(self, _event):
        size = self._natural * self._scale(self.width())
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        self._renderer.render(painter, QRectF(0, 0, size.width(), size.height()))


class Spotlight(QFrame):
    """Highlighter behind one block of a document, which stays with the block and then fades."""

    HOLD_MS = 2600
    FADE_MS = 700

    def __init__(self, block: QWidget, canvas: QWidget):
        super().__init__(canvas)
        self.setObjectName("Spotlight")
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self._block = block
        block.installEventFilter(self)

        effect = QGraphicsOpacityEffect(self)
        self.setGraphicsEffect(effect)
        fade = QPropertyAnimation(effect, b"opacity", self)
        fade.setDuration(self.FADE_MS)
        fade.setStartValue(1.0)
        fade.setEndValue(0.0)
        fade.finished.connect(self.deleteLater)
        hold = QTimer(self)
        hold.setSingleShot(True)
        hold.timeout.connect(fade.start)
        hold.start(self.HOLD_MS)

        self._follow()
        self.lower()
        self.show()

    def _follow(self):
        corner = self._block.mapTo(self.parentWidget(), QPoint(0, 0))
        self.setGeometry(QRect(corner, self._block.size()).adjusted(-10, -4, 10, 4))

    def eventFilter(self, watched, event):
        if event.type() in (QEvent.Type.Move, QEvent.Type.Resize):
            self._follow()
        return False


class Document(QScrollArea):
    """Scrollable, reflowing editorial document with selectable text, controls, and figures."""

    def __init__(self, sans: str, serif: str, on_note_hover=None):
        super().__init__()
        self.setObjectName("DocScroll")
        self.setWidgetResizable(True)
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.sans = sans
        self.serif = serif
        self._on_note_hover = on_note_hover
        self._linked_ids: set[str] | None = None
        self._section_code = ""
        self._last_added: QWidget | None = None
        self._blocks: dict[str, QWidget] = {}  # the text of each line -> the block showing it

        self.canvas = QWidget()
        self.canvas.setObjectName("DocCanvas")
        self.layout = QVBoxLayout(self.canvas)
        self.layout.setContentsMargins(36, 22, 36, 28)
        self.layout.setSpacing(10)
        self.layout.addStretch(1)
        self.setWidget(self.canvas)

    def clear(self, *, section_code: str = "", enable_notes: bool = False):
        self._section_code = section_code
        self._linked_ids = set() if enable_notes else None
        self._blocks.clear()
        for spotlight in self.canvas.findChildren(Spotlight):
            spotlight.hide()
            spotlight.setParent(None)
            spotlight.deleteLater()
        while self.layout.count():
            item = self.layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
        self.layout.addStretch(1)
        self.verticalScrollBar().setValue(0)

    def _add(self, widget: QWidget, alignment=Qt.AlignmentFlag(0)):
        idx = max(0, self.layout.count() - 1)
        self._last_added = widget
        if alignment:
            self.layout.insertWidget(idx, widget, 0, alignment)
        else:
            self.layout.insertWidget(idx, widget)

    def _make_label(
        self,
        content: str,
        *,
        family: str,
        size: float,
        color: str = INK,
        bold: bool = False,
        rich: bool = False,
        top_pad: int = 0,
        bottom_pad: int = 0,
    ) -> QLabel:
        lbl = RichLabel(self._on_note_hover) if rich else QLabel()
        lbl.setWordWrap(True)
        flags = (
            Qt.TextInteractionFlag.TextSelectableByMouse
            | Qt.TextInteractionFlag.TextSelectableByKeyboard
        )
        if rich:
            flags |= Qt.TextInteractionFlag.LinksAccessibleByMouse
        lbl.setTextInteractionFlags(flags)
        font = QFont(family)
        font.setPointSizeF(size)
        font.setBold(bold)
        font.setStyleStrategy(QFont.StyleStrategy.PreferAntialias)
        lbl.setFont(font)
        lbl.setStyleSheet(
            f"color: {color}; padding-top: {top_pad}px; padding-bottom: {bottom_pad}px;"
        )
        if rich:
            lbl.setTextFormat(Qt.TextFormat.RichText)
            lbl.setText(f'<div style="line-height: 152%;">{content}</div>')
        else:
            lbl.setTextFormat(Qt.TextFormat.PlainText)
            lbl.setText(content)
        return lbl

    def line(self, value: str, style: str = "body"):
        if style == "title":
            content = annotate_inline_html(
                value, linked_ids=self._linked_ids, section_code=self._section_code
            )
            self._add(
                self._make_label(
                    content, family=self.serif, size=21, bold=True, rich=True, bottom_pad=4
                )
            )
        elif style == "section":
            content = annotate_inline_html(
                value,
                linked_ids=self._linked_ids,
                section_code=self._section_code,
                text_color=TEAL,
            )
            self._add(
                self._make_label(
                    content,
                    family=self.sans,
                    size=13,
                    color=TEAL,
                    bold=True,
                    rich=True,
                    top_pad=12,
                    bottom_pad=2,
                )
            )
        elif style == "meta":
            self._add(
                self._make_label(
                    value, family=self.sans, size=9.5, color=MUTED, bold=True, top_pad=4
                )
            )
        elif style == "good":
            self._add(
                self._make_label(value, family=self.sans, size=10.5, color=TEAL, bold=True)
            )
        elif style == "bad":
            self._add(
                self._make_label(value, family=self.sans, size=10.5, color="#933c23", bold=True)
            )
        else:
            content = annotate_inline_html(
                value, linked_ids=self._linked_ids, section_code=self._section_code
            )
            self._add(
                self._make_label(content, family=self.serif, size=13.5, rich=True)
            )
        self._blocks.setdefault(value, self._last_added)

    def rich_line(self, value: str, style: str = "body"):
        inner = annotate_inline_html(
            value, linked_ids=self._linked_ids, section_code=self._section_code
        )
        if style == "bullet":
            row = QWidget()
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(10, 0, 0, 0)
            row_layout.setSpacing(10)
            dot = self._make_label("•", family=self.serif, size=13.5, color=TEAL, bold=True)
            dot.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
            text = self._make_label(inner, family=self.serif, size=13.5, rich=True)
            row_layout.addWidget(dot, 0, Qt.AlignmentFlag.AlignTop)
            row_layout.addWidget(text, 1)
            self._add(row)
        elif style == "tip":
            card = QFrame()
            card.setObjectName("TipCard")
            c_layout = QVBoxLayout(card)
            c_layout.setContentsMargins(14, 10, 14, 10)
            c_layout.addWidget(self._make_label(inner, family=self.serif, size=13, rich=True))
            self._add(card)
        elif style == "equation":
            card = QFrame()
            card.setObjectName("EquationCard")
            c_layout = QVBoxLayout(card)
            c_layout.setContentsMargins(14, 10, 14, 10)
            svg = equation_svg(value, EQUATION_PT * self.logicalDpiY() / 72)
            if svg:
                c_layout.addWidget(EquationView(svg, value))
            else:
                c_layout.addWidget(
                    self._make_label(inner, family=self.sans, size=12.5, rich=True)
                )
            self._add(card)
        else:
            self._add(self._make_label(inner, family=self.serif, size=13.5, rich=True))
        self._blocks.setdefault(value, self._last_added)

    def review_choice(self, marker: str, marker_color: str, option: str, suffix: str):
        marker_html = (
            f'<span style="font-family:\'{self.sans}\'; font-weight:700; color:{marker_color};">'
            f"{html.escape(marker)}</span>"
        )
        option_html = annotate_inline_html(
            option, linked_ids=self._linked_ids, section_code=self._section_code
        )
        suffix_html = html.escape(suffix)
        self._add(
            self._make_label(
                f"{marker_html}  {option_html}{suffix_html}",
                family=self.serif,
                size=13.5,
                rich=True,
            )
        )

    def render_lines(self, lines: list[str]):
        for line in lines:
            if not line:
                continue
            if line.startswith("## "):
                self.line(line[3:], "section")
            elif line.startswith("= "):
                self.rich_line(line[2:], "equation")
            elif line.startswith("- "):
                self.rich_line(line[2:], "bullet")
            elif line.startswith("> "):
                self.rich_line(line[2:], "tip")
            elif line.startswith("@ "):
                label, url = line[2:].split(" | ", 1)
                self.link(label, url)
            else:
                self.rich_line(line, "body")

    def embed(self, widget: QWidget, *, stretch: bool = False):
        if stretch:
            self._add(widget)
        else:
            self._add(widget, Qt.AlignmentFlag.AlignLeft)

    def button_row(self, buttons: list[QPushButton]):
        """Buttons side by side, wrapping onto further rows like words."""
        row = QWidget()
        flow = FlowLayout(row)
        for btn in buttons:
            flow.addWidget(btn)
        self._add(row)

    def link(self, title: str, url: str):
        btn = make_button(f"{title}  ↗", lambda u=url: webbrowser.open(u), obj_name="LinkBtn")
        btn.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        self.embed(btn)

    def text_link(self, title: str, url: str, *, credit: bool = False):
        """A link drawn as wrapping text, for titles too long for a link button."""
        color = MUTED if credit else TEAL
        decoration = "none" if credit else "underline"
        anchor = (
            f'<a href="{html.escape(url, quote=True)}" '
            f'style="color: {color}; text-decoration: {decoration};">'
            f"{html.escape(title)}&nbsp;&nbsp;↗</a>"
        )
        lbl = self._make_label(
            anchor, family=self.sans, size=8.5 if credit else 10, color=color, rich=True
        )
        lbl.setTextInteractionFlags(
            Qt.TextInteractionFlag.LinksAccessibleByMouse
            | Qt.TextInteractionFlag.LinksAccessibleByKeyboard
        )
        self._add(lbl)

    def photo(
        self,
        path: Path,
        on_click,
        tooltip: str = "",
        symbol: tuple[Path, str] | None = None,
    ):
        """A photograph that runs `on_click` when clicked, beside the part's schematic symbol."""
        row = QWidget()
        flow = FlowLayout(row, spacing=18)
        pix = QPixmap(str(path))
        if not pix.isNull():
            flow.addWidget(PhotoLabel(pix, on_click, tooltip))
        card = self._symbol_card(*symbol) if symbol else None
        if card is not None:
            flow.addWidget(card)
        self._add(row)

    def _symbol_card(self, path: Path, name: str) -> QFrame | None:
        pix = symbol_pixmap(path, max(1.0, self.devicePixelRatioF()))
        if pix.isNull():
            return None
        card = QFrame()
        card.setObjectName("SymbolCard")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(12, 8, 12, 10)
        layout.setSpacing(2)
        layout.addWidget(
            self._make_label(
                "Schematic symbol", family=self.sans, size=8.5, color=MUTED, bold=True
            )
        )
        drawing = QLabel()
        drawing.setPixmap(pix)
        layout.addWidget(drawing, 0, Qt.AlignmentFlag.AlignHCenter)
        caption = self._make_label(name, family=self.sans, size=9.5)
        caption.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        layout.addWidget(caption)
        return card

    def figure(self, name: str):
        path = DATA / f"{name}.png"
        pix = QPixmap(str(path))
        if not pix.isNull():
            dpr = max(1.0, self.devicePixelRatioF())
            target_w = min(460, max(280, pix.width() // 2))
            scaled = pix.scaledToWidth(
                int(target_w * dpr), Qt.TransformationMode.SmoothTransformation
            )
            scaled.setDevicePixelRatio(dpr)
            img = QLabel()
            img.setPixmap(scaled)
            img.setStyleSheet("padding-top: 4px; padding-bottom: 2px;")
            self.embed(img)
        self.link(f"Open full-size figure {name}", path.as_uri())

    def finish(self, reveal: str | None = None):
        """Settle at the top of the page, or at the block showing the line `reveal`."""
        QTimer.singleShot(0, lambda: self._settle(reveal))

    def _settle(self, reveal: str | None):
        block = self._blocks.get(reveal) if reveal else None
        if block is None:
            self.verticalScrollBar().setValue(0)
            return
        # The page was only just built: lay it out now, so the block is where it will stay.
        QApplication.sendPostedEvents(None, QEvent.Type.LayoutRequest)
        top = block.mapTo(self.canvas, QPoint(0, 0)).y()
        self.verticalScrollBar().setValue(max(0, top - self.viewport().height() // 4))
        Spotlight(block, self.canvas)


class ResultCard(QFrame):
    """One search result: where the passage is, then the passage around its match."""

    def __init__(self, content: str, on_open):
        super().__init__()
        self.setObjectName("ResultCard")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setProperty("selected", False)
        self.on_open = on_open

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 9, 12, 10)
        label = QLabel(content)
        label.setTextFormat(Qt.TextFormat.RichText)
        label.setWordWrap(True)
        label.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)
        layout.addWidget(label)

    def set_selected(self, selected: bool):
        self.setProperty("selected", selected)
        self.style().unpolish(self)
        self.style().polish(self)

    def mouseReleaseEvent(self, event):
        inside = self.rect().contains(event.position().toPoint())
        if event.button() == Qt.MouseButton.LeftButton and inside:
            self.on_open()
        super().mouseReleaseEvent(event)


class SearchDialog(QDialog):
    """Modal list of the passages that match a query, from every lesson and gallery page."""

    STEPS = {  # keys that move the selection while the text field keeps the focus
        Qt.Key.Key_Down.value: 1,
        Qt.Key.Key_Up.value: -1,
        Qt.Key.Key_PageDown.value: 5,
        Qt.Key.Key_PageUp.value: -5,
    }

    def __init__(self, parent: QWidget, index: LessonIndex, sans: str, serif: str, on_open):
        super().__init__(parent)
        self.setObjectName("SearchDialog")
        self.setWindowTitle("Search the study library")
        self.setModal(True)
        self.setMinimumSize(460, 340)
        self.resize(720, 600)
        self.index = index
        self.sans = sans
        self.serif = serif
        self.on_open = on_open
        self.hits: list[Hit] = []
        self.cards: list[ResultCard] = []  # one per hit, in the same order
        self.current = -1
        self.suggestion: str | None = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(18, 16, 18, 12)
        layout.setSpacing(10)

        self.field = QLineEdit()
        self.field.setObjectName("SearchField")
        self.field.setPlaceholderText("Search every lesson")
        self.field.setClearButtonEnabled(True)
        self.field.installEventFilter(self)
        self.field.textChanged.connect(lambda _text: self._typing.start())
        self.field.returnPressed.connect(self._open_current)
        layout.addWidget(self.field)

        self.status = QLabel()
        self.status.setObjectName("SearchStatus")
        self.status.setTextFormat(Qt.TextFormat.RichText)
        self.status.setWordWrap(True)
        self.status.linkActivated.connect(lambda _href: self.field.setText(self.suggestion or ""))
        layout.addWidget(self.status)

        self.scroll = QScrollArea()
        self.scroll.setObjectName("SearchResults")
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.scroll.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        canvas = QWidget()
        canvas.setObjectName("SearchCanvas")
        self.results = QVBoxLayout(canvas)
        self.results.setContentsMargins(0, 0, 6, 0)
        self.results.setSpacing(3)
        self.results.addStretch(1)
        self.scroll.setWidget(canvas)
        layout.addWidget(self.scroll, 1)

        hint = QLabel("↑ ↓  choose      Enter  open      Esc  close")
        hint.setObjectName("SearchHint")
        layout.addWidget(hint)

        self._typing = QTimer(self)  # search once the typing pauses
        self._typing.setSingleShot(True)
        self._typing.setInterval(90)
        self._typing.timeout.connect(self.refresh)
        self.refresh()

    def present(self):
        """Show the dialog with the last query selected, so typing starts a new search."""
        self.field.setFocus()
        self.field.selectAll()
        self.open()

    def eventFilter(self, watched, event):
        if watched is self.field and event.type() == QEvent.Type.KeyPress:
            step = self.STEPS.get(event.key())
            if step and self.cards:
                self._select(min(len(self.cards) - 1, max(0, self.current + step)))
                return True
        return super().eventFilter(watched, event)

    def refresh(self):
        self._typing.stop()
        query = self.field.text().strip()
        found = self.index.search(query)
        self.hits = found.hits
        self.suggestion = found.suggestion

        while self.results.count() > 1:
            widget = self.results.takeAt(0).widget()
            widget.hide()
            widget.setParent(None)
            widget.deleteLater()
        self.cards = []
        self.current = -1
        for hit in found.hits:
            card = ResultCard(self._card_html(hit), lambda hit=hit: self._open(hit))
            self.results.insertWidget(self.results.count() - 1, card)
            self.cards.append(card)
        self.scroll.verticalScrollBar().setValue(0)
        if self.cards:
            self._select(0)

        shown, total = len(found.hits), found.total
        if len("".join(self.index.terms(query))) < MIN_QUERY:
            status = "Searches the lesson essentials, the in-depth chapters and the gallery."
        elif not total:
            status = f"Nothing in the study library matches “{html.escape(query)}”."
        elif found.partial:
            status = f"No passage has all of those words. Showing {shown} with some of them."
        elif shown < total:
            status = f"Showing the best {shown} of {total} passages. Add a word to narrow them down."
        else:
            status = "1 passage" if total == 1 else f"{total} passages"
        if found.suggestion:
            status += (
                f'  Did you mean <a href="respell" style="color: {TEAL};">'
                f"{html.escape(found.suggestion)}</a>?"
            )
        self.status.setText(status)

    def _card_html(self, hit: Hit) -> str:
        passage = hit.passage
        trail = "&nbsp;&nbsp;›&nbsp;&nbsp;".join(html.escape(crumb) for crumb in passage.crumbs)
        text = "".join(
            f'<span style="background-color: {MARK};">{html.escape(piece)}</span>'
            if matched
            else html.escape(piece)
            for piece, matched in excerpt(passage.text, hit.spans)
        )
        weight = 400 if passage.kind == "body" else 600
        return (
            f"<div style=\"font-family: '{self.sans}'; font-size: 9.5pt; color: {MUTED};\">"
            f'<span style="color: {TEAL}; font-weight: 700;">{passage.code}</span>'
            f"&nbsp;&nbsp;&nbsp;{trail}</div>"
            f"<div style=\"font-family: '{self.serif}'; font-size: 12pt; color: {INK}; "
            f'font-weight: {weight}; margin-top: 4px; line-height: 138%;">{text}</div>'
        )

    def _select(self, number: int):
        if 0 <= self.current < len(self.cards):
            self.cards[self.current].set_selected(False)
        self.current = number
        self.cards[number].set_selected(True)
        self.scroll.ensureWidgetVisible(self.cards[number], 0, 10)

    def _open_current(self):
        if self._typing.isActive():  # the list is a keystroke behind the field
            self.refresh()
        if self.cards:
            self._open(self.hits[self.current])

    def _open(self, hit: Hit):
        self.accept()
        self.on_open(hit)


class HamStudyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HamStudy · Technician study library")

        self.sans = pick_font_family(
            ("Inter", "Noto Sans", "Adwaita Sans", "Cantarell", "Open Sans",
             "Liberation Sans", "DejaVu Sans"),
            "Sans Serif",
        )
        self.serif = pick_font_family(
            ("Spectral", "Noto Serif", "STIX Two Text", "Georgia",
             "Liberation Serif", "Times New Roman"),
            "Serif",
        )

        self.groups = load_groups()
        self.chapters = load_chapters()
        self.textbook_pages = json.loads((DATA / "textbook-pages.json").read_text(encoding="utf-8"))
        self.gallery = load_gallery()
        self.family = 0
        self.in_gallery = False
        self.group = next(iter(self.groups))
        self.in_depth = False
        self.attempt_state: dict | None = None
        self.current_context: PageContext | None = None
        self._updating_rail = False
        self._updating_scope = False
        self._terminal_opened_once = False
        self.search_dialog: SearchDialog | None = None

        self.setMinimumSize(760, 500)
        self.resize(1080, 740)

        root = QWidget()
        root.setObjectName("RootWidget")
        root_layout = QVBoxLayout(root)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)
        self.setCentralWidget(root)

        # Top header bar
        header = QWidget()
        header.setObjectName("HeaderBar")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(18, 10, 18, 10)
        header_layout.setSpacing(8)

        brand = QLabel("HamStudy")
        brand.setObjectName("BrandLabel")
        subtitle = QLabel("Technician  /  2026–2030")
        subtitle.setObjectName("SubtitleLabel")
        header_layout.addWidget(brand)
        header_layout.addWidget(subtitle)
        header_layout.addStretch(1)

        self.search_btn = make_button("Search", self.open_search, obj_name="HeaderBtn")
        self.search_btn.setToolTip("Search every lesson (Ctrl+F)")
        header_layout.addWidget(self.search_btn)

        self.exam_btn = make_button("Practice exam  →", self.start_exam, primary=True)
        header_layout.addWidget(self.exam_btn)

        self.back_btn = make_button(
            "← Study library", self.request_leave_attempt, obj_name="HeaderBtn"
        )
        self.back_btn.setVisible(False)
        header_layout.addWidget(self.back_btn)

        # Agent dropdown + Terminal toggle
        self.agent_keys = [key for key, _label, _bin in AGENTS]
        self.agent_combo = QComboBox()
        self.agent_combo.setObjectName("AgentCombo")
        self.agent_combo.setToolTip("Select AI agent for the embedded terminal")
        self.agent_combo.setCursor(Qt.CursorShape.PointingHandCursor)
        for key, label, _bin in AGENTS:
            display = label if resolve_agent_binary(key) else f"{label} (not found)"
            self.agent_combo.addItem(display, key)
        self.agent_combo.setCurrentIndex(self.agent_keys.index(default_agent_key()))
        self.agent_combo.currentIndexChanged.connect(self._on_agent_changed)
        header_layout.addWidget(self.agent_combo)

        self.term_toggle = QPushButton("Terminal")
        self.term_toggle.setObjectName("HeaderBtn")
        self.term_toggle.setCheckable(True)
        self.term_toggle.setCursor(Qt.CursorShape.PointingHandCursor)
        self.term_toggle.setToolTip("Toggle embedded agent terminal (F9)")
        self.term_toggle.toggled.connect(self._on_terminal_toggled)
        header_layout.addWidget(self.term_toggle)
        root_layout.addWidget(header)

        # Horizontal splitter: Left = Study/Quiz stack, Right = Embedded terminal
        self.splitter = QSplitter(Qt.Orientation.Horizontal)
        self.splitter.setChildrenCollapsible(False)
        root_layout.addWidget(self.splitter, 1)

        self.popover = ContextPopover(self)

        self.stack = QStackedWidget()
        self.library_page = self._build_library_page()
        self.attempt_page = self._build_attempt_page()
        self.stack.addWidget(self.library_page)
        self.stack.addWidget(self.attempt_page)
        self.splitter.addWidget(self.stack)

        self.terminal_pane = TerminalPane(
            on_close=lambda: self.term_toggle.setChecked(False), parent=self
        )
        self.terminal_pane.setVisible(False)
        self.splitter.addWidget(self.terminal_pane)
        self.splitter.setStretchFactor(0, 3)
        self.splitter.setStretchFactor(1, 2)

        shortcut = QShortcut(QKeySequence("F9"), self)
        shortcut.setContext(Qt.ShortcutContext.ApplicationShortcut)
        shortcut.activated.connect(lambda: self.term_toggle.setChecked(not self.term_toggle.isChecked()))

        esc_shortcut = QShortcut(QKeySequence(Qt.Key.Key_Escape), self)
        esc_shortcut.setContext(Qt.ShortcutContext.WindowShortcut)
        esc_shortcut.activated.connect(self.popover.hide_now)

        for host in (header, self.stack):  # not the terminal, where Ctrl+F belongs to the shell
            find_shortcut = QShortcut(QKeySequence(QKeySequence.StandardKey.Find), host)
            find_shortcut.setContext(Qt.ShortcutContext.WidgetWithChildrenShortcut)
            find_shortcut.activated.connect(self.open_search)

        self.show_group(self.group)

    def _on_note_hover(self, note_id: str | None, anchor: QWidget, local_pos: QPoint):
        if note_id is None:
            self.popover.schedule_hide()
            return
        note = NOTES_BY_ID.get(note_id)
        if note is not None:
            self.popover.show_note(note, anchor, local_pos)

    def resizeEvent(self, event):
        if hasattr(self, "popover"):
            self.popover.hide_now()
        super().resizeEvent(event)

    def _build_library_page(self) -> QWidget:
        page = QWidget()
        layout = QHBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Left sidebar rail
        rail = QWidget()
        rail.setObjectName("Rail")
        rail.setFixedWidth(252)
        rail_layout = QVBoxLayout(rail)
        rail_layout.setContentsMargins(12, 16, 12, 16)
        rail_layout.setSpacing(6)

        rail_heading = QLabel("Study sections")
        rail_heading.setObjectName("RailHeading")
        rail_layout.addWidget(rail_heading)

        self.section_list = QListWidget()
        self.section_list.setObjectName("SectionList")
        self.section_list.setCursor(Qt.CursorShape.PointingHandCursor)
        self.section_items: dict[str, QListWidgetItem] = {}
        for code, full_title in SECTIONS.items():
            label = SHORT_SECTION_TITLES.get(code, full_title)
            item = QListWidgetItem(f"{code}   {label}")
            item.setData(Qt.ItemDataRole.UserRole, code)
            self.section_list.addItem(item)
            self.section_items[code] = item
        self.section_list.currentItemChanged.connect(self._on_section_selected)
        rail_layout.addWidget(self.section_list, 1)

        rail_layout.addWidget(
            make_button("Full Technician textbook  ↗", lambda: webbrowser.open(textbook_url()))
        )
        rail_layout.addWidget(
            make_button("Official question pool  ↗", lambda: webbrowser.open(POOL))
        )
        layout.addWidget(rail)

        # Right study content area
        pane = QWidget()
        pane_layout = QVBoxLayout(pane)
        pane_layout.setContentsMargins(0, 0, 0, 0)
        pane_layout.setSpacing(0)

        tabs_container = QWidget()
        tabs_container.setObjectName("LessonTabs")
        self.tabs_layout = QHBoxLayout(tabs_container)
        self.tabs_layout.setContentsMargins(22, 10, 22, 8)
        self.tabs_layout.setSpacing(6)
        self.tabs_layout.addStretch(1)
        pane_layout.addWidget(tabs_container)

        self.library_doc = Document(self.sans, self.serif, on_note_hover=self._on_note_hover)
        self.library_doc.verticalScrollBar().valueChanged.connect(lambda _v: self.popover.hide_now())
        pane_layout.addWidget(self.library_doc, 1)

        footer = QWidget()
        footer.setObjectName("FooterBar")
        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(18, 10, 18, 10)
        footer_layout.setSpacing(8)

        self.scope_combo = QComboBox()
        self.scope_combo.setObjectName("ScopeCombo")
        self.scope_combo.setMinimumWidth(135)
        self.scope_combo.currentIndexChanged.connect(self._on_scope_changed)
        footer_layout.addWidget(self.scope_combo)

        q_lbl = QLabel("Questions")
        q_lbl.setStyleSheet("padding-left: 8px;")
        footer_layout.addWidget(q_lbl)

        self.count_spin = QSpinBox()
        self.count_spin.setObjectName("CountSpin")
        self.count_spin.setRange(1, 10)
        self.count_spin.setValue(10)
        footer_layout.addWidget(self.count_spin)

        self.count_max_btn = make_button("All", self._use_max_count)
        self.count_max_btn.setToolTip("Use every question in this lesson or section")
        footer_layout.addWidget(self.count_max_btn)
        self.count_spin.valueChanged.connect(self._sync_max_button)

        footer_layout.addStretch(1)
        footer_layout.addWidget(make_button("Start quiz  →", self.start_quiz, primary=True))
        pane_layout.addWidget(footer)

        layout.addWidget(pane, 1)
        return page

    def _build_attempt_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        bar = QWidget()
        bar.setObjectName("AttemptBar")
        bar_layout = QHBoxLayout(bar)
        bar_layout.setContentsMargins(20, 9, 20, 9)
        self.attempt_title_lbl = QLabel("")
        self.attempt_title_lbl.setObjectName("AttemptTitle")
        self.attempt_status_lbl = QLabel("")
        self.attempt_status_lbl.setObjectName("AttemptStatus")
        bar_layout.addWidget(self.attempt_title_lbl)
        bar_layout.addStretch(1)
        bar_layout.addWidget(self.attempt_status_lbl)
        layout.addWidget(bar)

        self.attempt_doc = Document(self.sans, self.serif, on_note_hover=self._on_note_hover)
        self.attempt_doc.verticalScrollBar().valueChanged.connect(lambda _v: self.popover.hide_now())
        layout.addWidget(self.attempt_doc, 1)

        nav_container = QWidget()
        nav_container.setObjectName("AttemptNav")
        self.attempt_nav = QHBoxLayout(nav_container)
        self.attempt_nav.setContentsMargins(18, 10, 18, 10)
        self.attempt_nav.setSpacing(8)
        layout.addWidget(nav_container)
        return page

    # --- Context sync & embedded terminal ---

    def _publish_context(self, ctx: PageContext):
        self.current_context = ctx
        write_context(ctx)
        self.terminal_pane.set_context(ctx)

    def _selected_agent_key(self) -> str:
        key = self.agent_combo.currentData()
        return key if isinstance(key, str) else default_agent_key()

    def _on_agent_changed(self, _index: int):
        if self.terminal_pane.isVisible():
            self.terminal_pane.start(self._selected_agent_key())

    def _on_terminal_toggled(self, active: bool):
        self.terminal_pane.setVisible(active)
        if active:
            if not self._terminal_opened_once:
                self._terminal_opened_once = True
                target_w = max(self.width(), 1400)
                target_h = max(self.height(), 760)
                screen = self.screen() or QApplication.primaryScreen()
                if screen is not None:
                    avail = screen.availableGeometry()
                    target_w = min(target_w, int(avail.width() * 0.92))
                    target_h = min(target_h, int(avail.height() * 0.88))
                self.resize(target_w, target_h)
                self.splitter.setSizes([int(target_w * 0.56), int(target_w * 0.44)])
                QTimer.singleShot(80, self._ensure_terminal_started)
            else:
                self._ensure_terminal_started()

    def _ensure_terminal_started(self):
        if not self.terminal_pane.isVisible():
            return
        agent_key = self._selected_agent_key()
        if not self.terminal_pane.is_running() or self.terminal_pane.started_agent != agent_key:
            self.terminal_pane.start(agent_key)
        else:
            self.terminal_pane.focus_terminal()

    def closeEvent(self, event):
        self.terminal_pane.stop()
        super().closeEvent(event)

    # --- Search ---

    def open_search(self):
        if self.attempt_state is not None:  # no looking things up in the middle of an attempt
            return
        self.popover.hide_now()
        if self.search_dialog is None:
            index = LessonIndex(self.chapters, self.gallery)
            self.search_dialog = SearchDialog(
                self, index, self.sans, self.serif, self._open_search_hit
            )
        self.search_dialog.present()

    def _open_search_hit(self, hit: Hit):
        """Open the page a search result is on, at the passage itself."""
        passage = hit.passage
        if passage.family is not None:
            self.show_gallery(passage.family, reveal=passage.key)
        else:
            self._set_group(passage.group)
            self.read_lesson(passage.in_depth, reveal=passage.key)

    # --- Study Library ---

    def _on_section_selected(self, current: QListWidgetItem | None, _previous):
        if self._updating_rail or current is None:
            return
        code = current.data(Qt.ItemDataRole.UserRole)
        if code != self.group[:2]:
            self.show_group(next(g for g in self.groups if g.startswith(code)))

    def _set_group(self, group: str, *, gallery: bool = False):
        """Point the section rail, lesson tabs, and quiz scope at one lesson group."""
        self.group = group
        self.in_gallery = gallery
        section = group[:2]
        self._updating_rail = True
        self.section_list.setCurrentItem(self.section_items[section])
        self._updating_rail = False

        while self.tabs_layout.count() > 1:
            item = self.tabs_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()
        for code in self.groups:
            if code.startswith(section):
                btn = make_button(
                    code, lambda g=code: self.show_group(g), primary=(code == group and not gallery)
                )
                self.tabs_layout.insertWidget(self.tabs_layout.count() - 1, btn)
        if section == GALLERY_SECTION:
            self.tabs_layout.insertSpacing(self.tabs_layout.count() - 1, 8)
            self.tabs_layout.insertWidget(
                self.tabs_layout.count() - 1,
                make_button("Component gallery", self.open_gallery, primary=gallery),
            )

        self._updating_scope = True
        self.scope_combo.clear()
        self.scope_combo.addItem(f"Lesson {group}")
        self.scope_combo.addItem(f"Section {section}")
        self.scope_combo.setCurrentIndex(0)
        self._updating_scope = False
        self._update_quiz_length()

    def show_group(self, group: str):
        self._set_group(group)
        self.read_lesson(in_depth=False)

    def _on_scope_changed(self, _index: int):
        if not self._updating_scope:
            self._update_quiz_length()

    def _quiz_pool(self):
        scope = self.group if self.scope_combo.currentIndex() == 0 else self.group[:2]
        return question_set(self.groups, scope)

    def _update_quiz_length(self):
        maximum = len(self._quiz_pool())
        self.count_spin.setRange(1, max(1, maximum))
        self.count_spin.setValue(min(maximum, 10))
        self.count_max_btn.setText(f"All {self.count_spin.maximum()}")
        self._sync_max_button()

    def _use_max_count(self):
        self.count_spin.setValue(self.count_spin.maximum())

    def _sync_max_button(self, _value: int | None = None):
        self.count_max_btn.setEnabled(self.count_spin.value() < self.count_spin.maximum())

    def read_lesson(self, in_depth: bool, reveal: str | None = None):
        self.popover.hide_now()
        self.in_depth = in_depth
        group = self.group
        title, body, sources = LESSONS[group]
        opening, *chapter = self.chapters[group]
        doc = self.library_doc
        doc.clear(section_code=group[:2], enable_notes=True)
        doc.line(f"{group}    /    {SECTIONS[group[:2]]}", "meta")
        doc.line(title, "title")

        if in_depth:
            content_lines = [opening, *chapter]
            doc.embed(make_button("← Essentials", lambda: self.read_lesson(False)))
            doc.render_lines(content_lines)
        else:
            content_lines = [opening, *body.splitlines()]
            doc.rich_line(opening)
            doc.render_lines(body.splitlines())
            doc.embed(make_button("Read in depth  →", lambda: self.read_lesson(True), primary=True))

        self._gallery_links(group)
        doc.line("Sources and further reading", "section")
        page = BOOK_PAGES[group]
        resolved_sources = [
            (f"KB6NU · Technician study guide, p. {page}", textbook_url(page)),
            (f"NCVEC · {group} question pool", pool_page(self.groups[group][0])),
        ]
        for url in sources:
            label = SOURCE_TITLES.get(url)
            if label is None:
                address = urlsplit(url)
                topic = address.path.rsplit("/", 1)[-1].replace("-", " ")
                label = f"{address.hostname} · {topic}"
            resolved_sources.append((label, url))
        for label, url in resolved_sources:
            doc.link(label, url)

        figures: list[Path] = []
        if group in {"T6A", "T6C", "T6D"}:
            doc.line("Schematic figures", "section")
            for name in ("T-1", "T-2", "T-3"):
                doc.figure(name)
                figures.append(DATA / f"{name}.png")
        doc.finish(reveal)

        self._publish_context(
            lesson_context(
                group=group,
                section_title=SECTIONS[group[:2]],
                lesson_title=title,
                in_depth=in_depth,
                lines=content_lines,
                textbook_page=page,
                sources=resolved_sources,
                figures=figures,
            )
        )

    # --- Component gallery ---

    def _families_for(self, group: str) -> list[int]:
        return [i for i, entry in enumerate(self.gallery) if group in entry["lessons"]]

    def _gallery_links(self, group: str):
        """Shortcuts from a lesson to the component families it covers."""
        families = self._families_for(group)
        if not families:
            return
        doc = self.library_doc
        doc.line("See the real parts", "section")
        doc.line("Photos, how each type works, and a video for every component in this lesson.")
        doc.button_row(
            [
                make_button(f"{self.gallery[i]['family']}  →", lambda i=i: self.show_gallery(i))
                for i in families
            ]
        )

    def open_gallery(self):
        """Open the gallery where it was left, or at a family the current lesson covers."""
        covering = self._families_for(self.group)
        keep = self.family in covering or not covering
        self.show_gallery(self.family if keep else covering[0])

    def show_gallery(self, family: int, reveal: str | None = None):
        """Photo, working principle, and video for every part in one component family."""
        self.popover.hide_now()
        self.family = family
        entry = self.gallery[family]
        lessons = entry["lessons"]
        self._set_group(self.group if self.group in lessons else lessons[0], gallery=True)

        doc = self.library_doc
        doc.clear(section_code=GALLERY_SECTION, enable_notes=True)
        section_title = SECTIONS[GALLERY_SECTION]
        doc.line(f"{GALLERY_SECTION}    /    {section_title}    /    Component gallery", "meta")
        doc.line(entry["family"], "title")
        doc.button_row(
            [
                make_button(
                    other["family"], lambda i=index: self.show_gallery(i), primary=(index == family)
                )
                for index, other in enumerate(self.gallery)
            ]
        )
        doc.render_lines(entry["about"])
        doc.line("Select a photo or its Watch link to open a video about that part.", "meta")

        parts = []
        for part in entry["parts"]:
            video, photo = part["video"], part["photo"]
            url = video_url(video)
            watch = f"{video['title']}  ·  {video['channel']}  ({video['length']})"
            image = DATA / "components" / f"{part['id']}.png"
            symbol = (symbol_path(part["symbol"]), part["symbol"]["name"])
            doc.line(part["name"], "section")
            doc.photo(
                image,
                lambda u=url: webbrowser.open(u),
                tooltip=f"Watch: {video['title']}",
                symbol=symbol,
            )
            doc.render_lines(part["text"])
            doc.text_link(f"Watch  ·  {watch}", url)
            doc.text_link(
                f"Photo  ·  {photo['author']}  ·  {photo['license']}  ·  Wikimedia Commons",
                photo["source"],
                credit=True,
            )
            parts.append(
                {
                    "name": part["name"],
                    "lines": part["text"],
                    "video": watch,
                    "video_url": url,
                    "photo": image,
                    "symbol": symbol[0],
                    "symbol_name": symbol[1],
                }
            )
        doc.finish(reveal)

        self._publish_context(
            gallery_context(
                family=entry["family"],
                section=GALLERY_SECTION,
                section_title=section_title,
                lessons=lessons,
                about=entry["about"],
                parts=parts,
            )
        )

    # --- Quiz & Practice Exam ---

    def start_quiz(self):
        pool = self._quiz_pool()
        count = max(1, min(self.count_spin.value(), len(pool)))
        self._start_attempt(
            random.sample(pool, count), f"{self.scope_combo.currentText()} quiz", exam=False
        )

    def start_exam(self):
        self._start_attempt(make_exam(self.groups), "Technician practice exam", exam=True)

    def _start_attempt(self, questions: list[dict], title: str, exam: bool):
        self.attempt_state = {
            "questions": questions,
            "title": title,
            "exam": exam,
            "index": 0,
            "answers": [""] * len(questions),
            "graded": False,
            "revisiting": False,
            "missed": [],
        }
        self.attempt_title_lbl.setText(title)
        self.search_btn.setVisible(False)
        self.exam_btn.setVisible(False)
        self.back_btn.setVisible(True)
        self.stack.setCurrentWidget(self.attempt_page)
        self.setWindowTitle(f"{title} · HamStudy")
        self._show_attempt_question()

    def request_leave_attempt(self):
        st = self.attempt_state
        if st is None or st["graded"] or not any(st["answers"]):
            self._leave_attempt()
            return
        ans = QMessageBox.question(
            self,
            "Leave this attempt?",
            "Leave and discard your answers?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.Cancel,
            QMessageBox.StandardButton.Cancel,
        )
        if ans == QMessageBox.StandardButton.Yes:
            self._leave_attempt()

    def _leave_attempt(self, study_group: str | None = None):
        self.attempt_state = None
        self.back_btn.setVisible(False)
        self.search_btn.setVisible(True)
        self.exam_btn.setVisible(True)
        self.stack.setCurrentWidget(self.library_page)
        self.setWindowTitle("HamStudy · Technician study library")
        if study_group is not None:
            self.show_group(study_group)
        elif self.in_gallery:
            self.show_gallery(self.family)
        else:
            self.read_lesson(self.in_depth)

    def _clear_attempt_nav(self):
        while self.attempt_nav.count():
            item = self.attempt_nav.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.hide()
                widget.setParent(None)
                widget.deleteLater()

    def _move_attempt(self, delta: int):
        self.attempt_state["index"] += delta
        self._show_attempt_question()

    def _select_answer(self, letter: str):
        st = self.attempt_state
        st["answers"][st["index"]] = letter
        if hasattr(self, "attempt_next_btn") and self.attempt_next_btn is not None:
            self.attempt_next_btn.setEnabled(True)
        self._sync_attempt_question_context()

    def _skip_question(self):
        st = self.attempt_state
        st["answers"][st["index"]] = ""
        if st["index"] + 1 == len(st["questions"]):
            self._show_attempt_summary()
        else:
            self._move_attempt(1)

    def _revisit_question(self, index: int):
        st = self.attempt_state
        st["revisiting"] = True
        st["index"] = index
        self._show_attempt_question()

    def _resume_attempt(self):
        self.attempt_state["revisiting"] = False
        self._show_attempt_question()

    def _submit_attempt(self):
        st = self.attempt_state
        st["missed"] = [
            i
            for i, (q, ans) in enumerate(zip(st["questions"], st["answers"]))
            if q["answer"] != ans
        ]
        st["graded"] = True
        st["revisiting"] = False
        st["index"] = 0
        self._show_attempt_question()

    def _show_attempt_summary(self):
        """Before grading: what was answered, and the skipped questions to go back to."""
        self.popover.hide_now()
        st = self.attempt_state
        self._clear_attempt_nav()
        skipped = [i for i, ans in enumerate(st["answers"]) if not ans]
        kind = "exam" if st["exam"] else "quiz"
        self.attempt_status_lbl.setText("Before grading")

        doc = self.attempt_doc
        doc.clear(enable_notes=False)
        doc.line(f"{kind.capitalize()} summary", "title")
        doc.line(f"{len(st['questions']) - len(skipped)} of {len(st['questions'])} answered", "section")
        if skipped:
            doc.line(
                "Select a skipped question to revisit it. "
                "Each question left unanswered is marked wrong."
            )
            for idx in skipped:
                label = f"Question {idx + 1}   ·   {st['questions'][idx]['id']}"
                doc.embed(make_button(label, lambda i=idx: self._revisit_question(i)))
        doc.finish()

        self.attempt_nav.addWidget(make_button(f"Return to {kind}", self._resume_attempt))
        self.attempt_nav.addStretch(1)
        self.attempt_nav.addWidget(
            make_button("Submit for grading", self._submit_attempt, primary=True)
        )

        self._publish_context(
            summary_context(
                attempt_title=st["title"],
                questions=st["questions"],
                answers=st["answers"],
                exam=st["exam"],
            )
        )

    def _sync_attempt_question_context(self):
        st = self.attempt_state
        if st is None:
            return
        q = st["questions"][st["index"]]
        n = len(st["questions"])
        match = re.search(r"figure (T-[123])", q["question"], re.I)
        figures = [DATA / f"{match[1].upper()}.png"] if match else []
        score = (n - len(st["missed"])) if st["graded"] else None
        self._publish_context(
            question_context(
                attempt_title=st["title"],
                index=st["index"],
                total=n,
                question=q,
                selected_answer=st["answers"][st["index"]],
                graded=st["graded"],
                exam=st["exam"],
                textbook_page=self.textbook_pages[q["id"]],
                figures=figures,
                score=score,
            )
        )

    def _show_attempt_question(self):
        self.popover.hide_now()
        st = self.attempt_state
        self._clear_attempt_nav()
        q = st["questions"][st["index"]]
        n = len(st["questions"])
        graded = st["graded"]
        current_ans = st["answers"][st["index"]]

        doc = self.attempt_doc
        doc.clear(section_code=q["id"][:2], enable_notes=graded)

        if graded:
            score = n - len(st["missed"])
            summary = f"Score  {score} / {n}   ({score / n:.0%})"
            if st["exam"]:
                summary += "    ·    " + ("Passed" if score >= 26 else "Below passing score")
            doc.line(summary, "title")
            if st["exam"]:
                doc.link("Exam passing score · 26 of 35", PASS_RULE)

        self.attempt_status_lbl.setText(
            f"{'Review' if graded else 'Question'}   {st['index'] + 1} / {n}"
        )
        doc.line(q["id"], "meta")
        doc.line(q["question"], "section" if graded else "title")

        match = re.search(r"figure (T-[123])", q["question"], re.I)
        if match:
            doc.figure(match[1].upper())

        if graded:
            correct = current_ans == q["answer"]
            result = "Correct" if correct else ("Skipped · unanswered" if not current_ans else "Missed")
            doc.line(result, "good" if correct else "bad")
            for letter, option in zip(LETTERS, q["choices"]):
                flags = []
                marker, color = f"{letter}.", INK
                if letter == q["answer"]:
                    marker, color = "ⒶⒷⒸⒹ"[LETTERS.index(letter)], TEAL
                    flags.append("correct answer")
                elif letter == current_ans:
                    marker, color = f"× {letter}.", "#933c23"
                if letter == current_ans:
                    flags.append("your choice")
                suffix = "   ·   " + ", ".join(flags) if flags else ""
                doc.review_choice(marker, color, option, suffix)

            page = self.textbook_pages[q["id"]]
            doc.link(f"Read the explanation · KB6NU, p. {page}", textbook_url(page))
            doc.link("NCVEC · official answer key", pool_page(q))
            if q["id"] in REVISED:
                doc.link("NCVEC · revised wording", POOL)
            if q["rule"]:
                doc.line(f"Rule citation  {q['rule']}", "meta")
                for rule in dict.fromkeys(re.findall(r"\b\d+\.\d+", q["rule"])):
                    doc.link(
                        f"47 CFR § {rule}",
                        f"https://www.ecfr.gov/current/title-47/section-{rule}",
                    )
        else:
            self._choice_group = QButtonGroup(self)
            self._choice_group.setExclusive(True)
            for letter, option in zip(LETTERS, q["choices"]):
                card = ChoiceCard(letter, option, self._choice_group, self._select_answer)
                if current_ans == letter:
                    card.set_checked_quietly(True)
                doc.embed(card, stretch=True)

        doc.finish()
        self._sync_attempt_question_context()

        # Bottom navigation bar
        if st["revisiting"]:
            self.attempt_nav.addStretch(1)
            self.attempt_next_btn = make_button(
                "Back to summary", self._show_attempt_summary, primary=True
            )
            self.attempt_nav.addWidget(self.attempt_next_btn)
            return

        prev_btn = make_button("← Previous", lambda: self._move_attempt(-1))
        prev_btn.setEnabled(st["index"] > 0)
        self.attempt_nav.addWidget(prev_btn)

        if graded:
            others = [i for i in st["missed"] if i != st["index"]]
            if others:
                target = next((i for i in others if i > st["index"]), others[0])
                self.attempt_nav.addWidget(
                    make_button("Next missed", lambda t=target: self._move_attempt(t - st["index"]))
                )
            self.attempt_nav.addWidget(
                make_button(
                    f"Study {q['id'][:3]}", lambda g=q["id"][:3]: self._leave_attempt(g)
                )
            )

        last = st["index"] + 1 == n
        if not graded:
            skip_btn = make_button("Skip question", self._skip_question)
            skip_btn.setToolTip("Leave this question unanswered. It is marked wrong when graded.")
            self.attempt_nav.addWidget(skip_btn)

        self.attempt_nav.addStretch(1)

        if not last:
            self.attempt_next_btn = make_button("Next  →", lambda: self._move_attempt(1), primary=True)
        elif graded:
            self.attempt_next_btn = make_button("Finish review", self._leave_attempt, primary=True)
        elif "" in st["answers"][:-1]:
            self.attempt_next_btn = make_button(
                "Review skipped questions", self._show_attempt_summary, primary=True
            )
        else:
            self.attempt_next_btn = make_button(
                "Submit for grading", self._submit_attempt, primary=True
            )
        if not graded and not current_ans:
            self.attempt_next_btn.setEnabled(False)
        self.attempt_nav.addWidget(self.attempt_next_btn)


def launch():
    app = QApplication(sys.argv)
    app.setApplicationName("HamStudy")
    window = HamStudyWindow()
    app.setStyleSheet(build_stylesheet(window.sans, window.serif))
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    launch()
