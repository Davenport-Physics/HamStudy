"""Embedded xterm.js + PTY terminal widget for PySide6 (Qt 6)."""

import base64
import codecs
import fcntl
import json
import os
from pathlib import Path
import pty
import signal
import struct
import subprocess
import termios

from PySide6.QtCore import (
    QFile,
    QIODevice,
    QObject,
    QSocketNotifier,
    Qt,
    QUrl,
    Signal,
    Slot,
)
from PySide6.QtGui import QAction, QColor, QFontDatabase
from PySide6.QtWebChannel import QWebChannel
from PySide6.QtWebEngineCore import QWebEngineSettings
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QMenu,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from agent_context import (
    APP_DIR,
    CONTEXT_FILE,
    PageContext,
    build_agent_command,
    default_agent_key,
    write_context,
)

XTERM_DIR = APP_DIR / "data" / "xterm"
TERM_BG = "#111c1e"
TERM_BAR_BG = "#162629"
TERM_FG = "#e8f1ee"

TERM_THEME = {
    "background": TERM_BG,
    "foreground": TERM_FG,
    "cursor": "#7ad1c8",
    "cursorAccent": TERM_BG,
    "selectionBackground": "#274a4e",
    "black": "#182628",
    "red": "#e06c65",
    "green": "#4fc08d",
    "yellow": "#e5c07b",
    "blue": "#5fa8d3",
    "magenta": "#c692e8",
    "cyan": "#4db6ac",
    "white": "#d9e6e2",
    "brightBlack": "#5c7a7e",
    "brightRed": "#f28b82",
    "brightGreen": "#72d5a4",
    "brightYellow": "#f0d399",
    "brightBlue": "#82c0e6",
    "brightMagenta": "#d8b4f2",
    "brightCyan": "#7ad1c8",
    "brightWhite": "#f4faf8",
}


def _pick_mono_font() -> str:
    available = set(QFontDatabase.families())
    for name in ("Source Code Pro", "Hack", "Adwaita Mono", "Noto Sans Mono", "Liberation Mono"):
        if name in available:
            return name
    return "monospace"


def _load_qwebchannel_js() -> str:
    f = QFile(":/qtwebchannel/qwebchannel.js")
    if f.open(QIODevice.OpenModeFlag.ReadOnly):
        data = bytes(f.readAll()).decode("utf-8")
        f.close()
        return data
    return ""


def _build_terminal_html(mono_font: str) -> str:
    qwc_js = _load_qwebchannel_js()
    theme_json = json.dumps(TERM_THEME)
    font_family = f"'{mono_font}', 'Noto Sans Mono', monospace"
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<link rel="stylesheet" href="xterm.css">
<style>
  html, body {{
    margin: 0;
    padding: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    background: {TERM_BG};
  }}
  #terminal {{
    width: 100%;
    height: 100%;
    padding: 6px 8px;
    box-sizing: border-box;
  }}
  .xterm-viewport::-webkit-scrollbar {{
    width: 9px;
  }}
  .xterm-viewport::-webkit-scrollbar-track {{
    background: {TERM_BG};
  }}
  .xterm-viewport::-webkit-scrollbar-thumb {{
    background: #2b4548;
    border-radius: 5px;
  }}
  .xterm-viewport::-webkit-scrollbar-thumb:hover {{
    background: #3c6064;
  }}
</style>
<script>{qwc_js}</script>
<script src="xterm.js"></script>
<script src="addon-fit.js"></script>
</head>
<body>
<div id="terminal"></div>
<script>
  const term = new Terminal({{
    fontFamily: {json.dumps(font_family)},
    fontSize: 13.5,
    lineHeight: 1.2,
    cursorBlink: true,
    scrollback: 10000,
    allowProposedApi: true,
    theme: {theme_json}
  }});
  const fitAddon = new FitAddon.FitAddon();
  term.loadAddon(fitAddon);

  const container = document.getElementById("terminal");
  term.open(container);

  let bridge = null;
  let fitTimer = null;

  function doFit() {{
    if (container.clientWidth < 100 || container.clientHeight < 60) return;
    try {{
      fitAddon.fit();
    }} catch (_e) {{}}
  }}

  function scheduleFit() {{
    if (fitTimer) clearTimeout(fitTimer);
    fitTimer = setTimeout(doFit, 25);
  }}

  const ro = new ResizeObserver(scheduleFit);
  ro.observe(container);
  window.addEventListener("resize", scheduleFit);

  term.attachCustomKeyEventHandler((ev) => {{
    if (ev.type !== "keydown") return true;
    if (ev.key === "F9") {{
      if (bridge) bridge.toggleRequested();
      return false;
    }}
    if (ev.ctrlKey && ev.shiftKey && !ev.altKey) {{
      if (ev.key === "C" || ev.key === "c") {{
        const sel = term.getSelection();
        if (sel && bridge) bridge.copyText(sel);
        return false;
      }}
      if (ev.key === "V" || ev.key === "v") {{
        if (bridge) bridge.requestPaste();
        return false;
      }}
    }}
    if (ev.ctrlKey && !ev.shiftKey && !ev.altKey) {{
      if (ev.key === "+" || ev.key === "=") {{
        term.options.fontSize = Math.min(24, (term.options.fontSize || 13.5) + 1);
        scheduleFit();
        return false;
      }}
      if (ev.key === "-") {{
        term.options.fontSize = Math.max(9, (term.options.fontSize || 13.5) - 1);
        scheduleFit();
        return false;
      }}
      if (ev.key === "0") {{
        term.options.fontSize = 13.5;
        scheduleFit();
        return false;
      }}
    }}
    return true;
  }});

  window.hamTerminalCopy = () => {{
    const sel = term.getSelection();
    if (sel && bridge) bridge.copyText(sel);
  }};

  window.hamTerminalPaste = (text) => {{
    if (text) term.paste(text);
    term.focus();
  }};

  window.hamTerminalFocus = () => {{
    term.focus();
    scheduleFit();
  }};

  new QWebChannel(qt.webChannelTransport, (channel) => {{
    bridge = channel.objects.bridge;

    bridge.outputReady.connect((text) => {{
      term.write(text);
    }});

    bridge.clearRequested.connect(() => {{
      term.reset();
    }});

    bridge.pasteReady.connect((text) => {{
      if (text) term.paste(text);
      term.focus();
    }});

    term.onData((data) => {{
      if (bridge) bridge.sendInput(data);
    }});

    term.onBinary((data) => {{
      if (bridge) bridge.sendBinary(btoa(data));
    }});

    term.onResize((size) => {{
      if (bridge) bridge.resizePty(size.cols, size.rows);
    }});

    doFit();
    const initCols = container.clientWidth >= 100 ? (term.cols || 80) : 80;
    const initRows = container.clientHeight >= 60 ? (term.rows || 28) : 28;
    bridge.terminalReady(initCols, initRows);
    term.focus();
  }});
</script>
</body>
</html>
"""


class _TerminalBridge(QObject):
    outputReady = Signal(str)
    clearRequested = Signal()
    pasteReady = Signal(str)

    def __init__(self, pane: "TerminalPane"):
        super().__init__(pane)
        self._pane = pane

    @Slot(int, int)
    def terminalReady(self, cols: int, rows: int):
        self._pane._on_web_ready(cols, rows)

    @Slot(str)
    def sendInput(self, data: str):
        self._pane._write_pty(data.encode("utf-8"))

    @Slot(str)
    def sendBinary(self, b64_data: str):
        try:
            self._pane._write_pty(base64.b64decode(b64_data))
        except Exception:
            pass

    @Slot(int, int)
    def resizePty(self, cols: int, rows: int):
        self._pane._resize_pty(cols, rows)

    @Slot(str)
    def copyText(self, text: str):
        QApplication.clipboard().setText(text)

    @Slot()
    def requestPaste(self):
        text = QApplication.clipboard().text()
        if text:
            self.pasteReady.emit(text)

    @Slot()
    def toggleRequested(self):
        self._pane.on_close()


class TerminalPane(QWidget):
    """Embedded xterm.js terminal backed by a real Linux PTY."""

    def __init__(self, on_close, parent=None):
        super().__init__(parent)
        self.setObjectName("TerminalPane")
        self.setMinimumWidth(360)
        self.on_close = on_close

        self._proc: subprocess.Popen | None = None
        self._master_fd: int | None = None
        self._notifier: QSocketNotifier | None = None
        self._decoder = codecs.getincrementaldecoder("utf-8")("replace")
        self._cols = 80
        self._rows = 24
        self._web_ready = False
        self._pending_agent: str | None = None
        self.started_agent: str | None = None
        self.current_context: PageContext | None = None

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Compact terminal toolbar
        bar = QWidget()
        bar.setObjectName("TerminalBar")
        bar_layout = QHBoxLayout(bar)
        bar_layout.setContentsMargins(10, 7, 10, 7)
        bar_layout.setSpacing(8)

        self.context_pill = QLabel("Synced: ready")
        self.context_pill.setObjectName("TerminalPill")
        self.context_pill.setToolTip(f"Live context file: {CONTEXT_FILE}")
        bar_layout.addWidget(self.context_pill, 0, Qt.AlignmentFlag.AlignLeft)
        bar_layout.addStretch(1)

        restart_btn = QPushButton("Restart")
        restart_btn.setObjectName("TermBtn")
        restart_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        restart_btn.setToolTip("Start a fresh session seeded with the current page")
        restart_btn.clicked.connect(lambda _checked=False: self.restart())
        bar_layout.addWidget(restart_btn)

        close_btn = QPushButton("×")
        close_btn.setObjectName("TermBtn")
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.setToolTip("Hide terminal (keeps session running)")
        close_btn.clicked.connect(lambda _checked=False: self.on_close())
        bar_layout.addWidget(close_btn)
        layout.addWidget(bar)

        # QWebEngineView hosting local xterm.js
        self.web = QWebEngineView(self)
        self.web.page().setBackgroundColor(QColor(TERM_BG))
        settings = self.web.settings()
        settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessFileUrls, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptCanAccessClipboard, True)

        self.bridge = _TerminalBridge(self)
        self.channel = QWebChannel(self.web.page())
        self.channel.registerObject("bridge", self.bridge)
        self.web.page().setWebChannel(self.channel)

        self.web.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.web.customContextMenuRequested.connect(self._show_context_menu)

        mono = _pick_mono_font()
        base_url = QUrl.fromLocalFile(str(XTERM_DIR) + "/")
        self.web.setHtml(_build_terminal_html(mono), base_url)
        layout.addWidget(self.web, 1)

    def _show_context_menu(self, pos):
        menu = QMenu(self)
        copy_act = QAction("Copy", self)
        copy_act.triggered.connect(
            lambda _checked=False: self.web.page().runJavaScript("window.hamTerminalCopy()")
        )
        paste_act = QAction("Paste", self)
        paste_act.triggered.connect(lambda _checked=False: self.bridge.requestPaste())
        restart_act = QAction("Restart with Current Page", self)
        restart_act.triggered.connect(lambda _checked=False: self.restart())
        menu.addAction(copy_act)
        menu.addAction(paste_act)
        menu.addSeparator()
        menu.addAction(restart_act)
        menu.exec(self.web.mapToGlobal(pos))

    def set_context(self, ctx: PageContext):
        self.current_context = ctx
        self.context_pill.setText(f"Synced: {ctx.label}")

    def showEvent(self, event):
        super().showEvent(event)
        if self._web_ready:
            self.web.page().runJavaScript("window.hamTerminalFocus()")

    def focus_terminal(self):
        self.web.setFocus()
        if self._web_ready:
            self.web.page().runJavaScript("window.hamTerminalFocus()")

    def is_running(self) -> bool:
        return self._proc is not None and self._proc.poll() is None

    def _on_web_ready(self, cols: int, rows: int):
        self._web_ready = True
        self._cols = max(20, cols)
        self._rows = max(5, rows)
        if self._pending_agent is not None:
            agent = self._pending_agent
            self._pending_agent = None
            self.start(agent)

    def stop(self):
        if self._notifier is not None:
            self._notifier.setEnabled(False)
            self._notifier.deleteLater()
            self._notifier = None

        if self._proc is not None:
            proc = self._proc
            self._proc = None
            if proc.poll() is None:
                try:
                    os.killpg(proc.pid, signal.SIGHUP)
                except OSError:
                    try:
                        proc.terminate()
                    except OSError:
                        pass
                try:
                    proc.wait(timeout=0.35)
                except subprocess.TimeoutExpired:
                    try:
                        os.killpg(proc.pid, signal.SIGKILL)
                    except OSError:
                        pass
                    proc.poll()

        if self._master_fd is not None:
            fd = self._master_fd
            self._master_fd = None
            try:
                os.close(fd)
            except OSError:
                pass

    def start(self, agent_key: str):
        self.started_agent = agent_key
        if not self._web_ready:
            self._pending_agent = agent_key
            return

        self.stop()
        ctx = self.current_context or PageContext(label="HamStudy", markdown="")
        write_context(ctx)
        self._decoder.reset()
        self.bridge.clearRequested.emit()

        argv, extra_env = build_agent_command(agent_key, ctx)
        if not argv:
            self.bridge.outputReady.emit(
                f"\r\nAgent '{agent_key}' was not found on PATH.\r\n"
                "Choose another agent from the dropdown above.\r\n"
            )
            return

        master_fd, slave_fd = pty.openpty()
        winsize = struct.pack("HHHH", self._rows, self._cols, 0, 0)
        try:
            fcntl.ioctl(slave_fd, termios.TIOCSWINSZ, winsize)
        except OSError:
            pass

        env_map = dict(os.environ)
        env_map.update(extra_env)

        try:
            self._proc = subprocess.Popen(
                argv,
                stdin=slave_fd,
                stdout=slave_fd,
                stderr=slave_fd,
                cwd=str(APP_DIR),
                env=env_map,
                start_new_session=True,
                close_fds=True,
            )
        except OSError as exc:
            os.close(master_fd)
            os.close(slave_fd)
            self.bridge.outputReady.emit(f"\r\nFailed to start {argv[0]}: {exc}\r\n")
            return

        os.close(slave_fd)
        os.set_blocking(master_fd, False)
        self._master_fd = master_fd

        self._notifier = QSocketNotifier(master_fd, QSocketNotifier.Type.Read, self)
        self._notifier.activated.connect(self._on_pty_readable)
        self.focus_terminal()

    def restart(self):
        self.start(self.started_agent or default_agent_key())

    def _on_pty_readable(self):
        if self._master_fd is None:
            return
        chunks: list[bytes] = []
        eof = False
        while True:
            try:
                data = os.read(self._master_fd, 65536)
                if not data:
                    eof = True
                    break
                chunks.append(data)
            except BlockingIOError:
                break
            except OSError:
                eof = True
                break

        if chunks:
            text = self._decoder.decode(b"".join(chunks))
            if text:
                self.bridge.outputReady.emit(text)

        if eof:
            tail = self._decoder.decode(b"", final=True)
            if tail:
                self.bridge.outputReady.emit(tail)
            self.stop()
            self.bridge.outputReady.emit(
                "\r\n\x1b[90m[Session ended - click Restart or choose an agent above]\x1b[0m\r\n"
            )

    def _write_pty(self, raw: bytes):
        if self._master_fd is None or not raw:
            return
        view = memoryview(raw)
        written = 0
        while written < len(view):
            try:
                n = os.write(self._master_fd, view[written:])
                if n <= 0:
                    break
                written += n
            except BlockingIOError:
                break
            except OSError:
                break

    def _resize_pty(self, cols: int, rows: int):
        self._cols = max(20, cols)
        self._rows = max(5, rows)
        if self._master_fd is None:
            return
        winsize = struct.pack("HHHH", self._rows, self._cols, 0, 0)
        try:
            fcntl.ioctl(self._master_fd, termios.TIOCSWINSZ, winsize)
        except OSError:
            pass
        if self._proc is not None and self._proc.poll() is None:
            try:
                os.killpg(self._proc.pid, signal.SIGWINCH)
            except OSError:
                pass
