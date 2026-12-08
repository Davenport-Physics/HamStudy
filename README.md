# HamStudy

Open **HamStudy** from the Applications menu. Select a study section on the left, then a lesson tab such as **T3A**. Each of the 35 lessons opens with the essentials. Choose **Read in depth** for the physical model or operating rule, worked examples, and further reading. The equations state their variables and assumptions. For a physics-first route, start with T5A–T5D (circuits and units), then T3B (waves), T9A–T9B (antennas and feed lines), and T7C (measurements). Schematic questions display their figures inline.

To find a topic, select **Search** in the header or press **Ctrl+F**, then type a word or phrase such as `repeater offset`. The results list every matching passage in the lesson essentials, the in-depth chapters and the component gallery, with the best matches first, and a misspelled word gets a suggested correction. Choose a result with the arrow keys and **Enter**, or select it, to open that page with the passage highlighted. A lesson code such as `T9B` finds its lesson. Search is not available during a quiz or an exam.

To practice what you read, choose **Lesson** or **Section** at the bottom, set the question count or select **All** to use every question, and select **Start quiz**. Select **Practice exam** for a full exam. Use **Previous** to revisit an answer. **Submit for grading** shows the score and opens the answer review. Each review includes the official key and a shortcut to the matching lesson.

Section **T6** also has a **Component gallery** tab that shows what the parts inside a radio look like. Choose a family such as **Resistors** or **Diodes** to see each common type with a photograph, its schematic symbol, how it works, how to recognize it on the bench and on a schematic, and the exam questions it answers. Select a photo or its **Watch** link to open a video about that part on YouTube. The T6 lessons link to the families they cover, and the quiz controls follow the lesson that matches the family on screen.

During a quiz or a practice exam, **Skip question** leaves the current question unanswered and moves on. At the end, the summary lets you revisit skipped questions before submitting. Each question you leave unanswered is marked wrong and appears as **Skipped** in the results.

**Full Technician textbook** opens Dan Romanchik’s *No Nonsense Technician Class License Study Guide*, revision 2.0, for July 2026 through June 2030. The book link in each lesson opens the corresponding topic. After grading, **Read the explanation** opens the printed page covering that particular question. The printed page is also shown for PDF viewers that open at the cover. [Author’s guide and download](https://www.kb6nu.com/study-guides/)

The in-app study guide, component photos, questions, schematics and grading work offline. The gallery videos need a connection. This installation also has a personal offline copy of the author’s PDF. On other installations the textbook links open the author’s PDF online. To use a personal download offline on Linux, save the same revision as `hamstudy/2026-no-nonsense-tech-study-guide-v2.pdf` under `$XDG_DATA_HOME` (normally `~/.local/share`). External references open in your browser. Attempts last for the current session.

The application entry point is `hamstudy.py`. To run it from a checkout, install [uv](https://docs.astral.sh/uv/) and run `uv run hamstudy.py`. The first run downloads PySide6, which includes Qt 6, into `.venv` (about 250 MB), so Qt does not need to be installed separately. uv also downloads Python if the system has no Python 3.10 or later.

Lines in `data/guide.txt` that begin with `= ` are equations. They are written in LaTeX, for example `= f_0 = \frac{1}{2 \pi \sqrt{LC}}`, and typeset by [ziamath](https://ziamath.readthedocs.io/), which uv installs with PySide6.

## Exam and sources

The practice exam draws one question from each of the 35 NCVEC groups. Passing requires 26 correct answers. The app preserves the published choice order and answer key. [NCVEC syllabus and pool](https://ncvec.org/index.php/2026-2030-technician-question-pool) · [47 CFR § 97.503](https://www.ecfr.gov/current/title-47/section-97.503)

The bundled public-domain pool covers July 1, 2026 through June 30, 2030. The 409 questions and keys were extracted from the December 18, 2025 release. The four stem corrections of February 19, 2026 were applied to T1C01, T5A05, T7A09, and T0A10. The answer source links point to the original PDF page, with an additional errata link for those four questions. ARRL listed no withdrawn Technician questions when checked on November 27, 2026. This is a bundled snapshot. [Original NCVEC PDF](https://ncvec.org/downloads/TECH_2026/2026-2030%20Technician%20Pool%20and%20Syllabus%20Public%20Release%20Dec%2018%202025.pdf) · [Revision notice](https://www.arrl.org/news/ncvec-question-pool-committee-issues-revision-to-2026-2030-technician-pool) · [Withdrawn questions](https://www.arrl.org/withdrawn-questions)

The three local schematic images are rendered from the NCVEC figure booklet. Each of the 35 introductory lessons links to its pool group and supplies additional references for the physical models and worked examples. [Official figures](https://ncvec.org/downloads/TECH_2026/2026-2030%20Technician%20Pool%203%20Diagrams.pdf)

The component photographs come from Wikimedia Commons under free licenses. Each gallery entry names the photographer and license and links to the original file, and `data/components/CREDITS.md` lists them all. The schematic symbols in `data/components/symbols/` were drawn for HamStudy in the style of the NCVEC figures. The gallery text and video links live in `data/components.json`. The videos belong to their YouTube channels; every link was checked on December 6, 2026.
