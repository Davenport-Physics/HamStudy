"""Clear, exam-complete study essentials keyed to the 35 NCVEC Technician groups."""

POOL = "https://ncvec.org/index.php/2026-2030-technician-question-pool"
BASE_PDF = "https://ncvec.org/downloads/TECH_2026/2026-2030%20Technician%20Pool%20and%20Syllabus%20Public%20Release%20Dec%2018%202025.pdf"
FIGURES = "https://ncvec.org/downloads/TECH_2026/2026-2030%20Technician%20Pool%203%20Diagrams.pdf"
FCC = "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-97"
PASS_RULE = FCC + "/subpart-F/section-97.503"
OPENSTAX = "https://openstax.org/books/university-physics-volume-2/pages/"
WAVES = OPENSTAX + "16-2-plane-electromagnetic-waves"
AC = OPENSTAX + "15-key-equations"
SWR = "https://www.arrl.org/files/file/Technology/tis/info/pdf/q1106037.pdf"
EXPOSURE = "https://www.arrl.org/rf-exposure-calculator"
NOAA = "https://training.weather.gov/nwstc/spacewx/wmo/tool.html"
MIXER = "https://wiki.analog.com/university/courses/electronics/electronics-lab-active-mixer"
AMSAT = "https://www.amsat.org/wordpress/wp-content/uploads/2023/06/For_Beginners_Compilation.pdf"

SOURCE_TITLES = {
    FCC: "FCC · Amateur Radio Service rules (Part 97)",
    FIGURES: "NCVEC · official circuit diagrams",
    NOAA: "NOAA · space weather and HF propagation",
    MIXER: "Analog Devices · active mixers",
    SWR: "ARRL · understanding standing-wave ratio",
    EXPOSURE: "ARRL · RF exposure model and calculator",
    AMSAT: "AMSAT · beginner’s satellite primer",
    "https://web.stanford.edu/~dntse/papers/main.pdf": "Tse and Viswanath · the wireless channel",
    "https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e1995.pdf":
        "NIST · SI units, prefixes and logarithmic quantities",
    "https://www.arrl.org/voice-modes": "ARRL · voice modulation modes",
    "https://wsjt.sourceforge.io/wsjtx-main_en.html": "WSJT-X · user guide",
}

SECTIONS = {
    "T1": "FCC rules and licensing",
    "T2": "Operating procedures",
    "T3": "Radio wave propagation",
    "T4": "Station setup and controls",
    "T5": "Electrical principles",
    "T6": "Electronic components",
    "T7": "Practical circuits and measurements",
    "T8": "Signals and emissions",
    "T9": "Antennas and feed lines",
    "T0": "Safety",
}

# Each entry maps an NCVEC group to (title, essentials_markdown, source_urls).
LESSONS = {
    "T1A": (
        "Who governs amateur radio?",
        "In the United States, the **Federal Communications Commission (FCC)** regulates and enforces amateur radio under **47 CFR Part 97**. Part of the service's Basis and Purpose is advancing skills in the technical and communication phases of the radio art.\n"
        "- **Getting on the air:** After passing your exam, the FCC emails you a link to download your grant. Your official proof of licensing is seeing your grant in the **FCC ULS database**.\n"
        "- **Sharing frequencies:** Local repeater operators choose a **Volunteer Frequency Coordinator** to recommend compatible channels. **Willful or malicious interference** is strictly prohibited.\n"
        "- **Special definitions:** A **space station** is any amateur station more than **50 km** above Earth. Automatically controlled HF beacons operate on **28.200–28.300 MHz**. **RACES** control operators need civil-defense enrollment certification.\n"
        "- **Voice ID tip:** Using a phonetic alphabet is **encouraged** (not required) when identifying by phone.",
        [FCC],
    ),
    "T1B": (
        "Know your bands, modes, and power limits",
        "Your **Technician license** gives you full privileges on VHF and UHF bands (50 MHz and up) plus targeted privileges on HF. Always check both the frequency range and the allowed emission mode before transmitting.\n"
        "- **HF privileges:** Technicians get **phone (SSB) on 10 meters only** (**28.300–28.500 MHz**), plus CW segments on 80, 40, 15, and 10 meters, and digital modes (like FT8) on 10, 6, and 2 meters.\n"
        "- **VHF/UHF highlights:** **52.525 MHz** is in 6 meters; **146.52 MHz** is in 2 meters. **50.0–50.1 MHz** and **144.0–144.1 MHz** are **CW only**. SSB phone is allowed in at least part of every band above 50 MHz, and any Technician may contact the **ISS** on VHF.\n"
        "- **Power limits:** Maximum **200 W PEP** on Technician HF segments; generally **1,500 W PEP** above 30 MHz (subject to specific band rules).\n"
        "- **Stay inside the lines:** Never tune right to a band edge—leave room for **display calibration error**, **modulation sidebands**, and **frequency drift**. On **secondary** allocations, protect primary non-amateur users from interference.",
        [FCC],
    ),
    "T1C": (
        "Follow a license through its lifetime",
        "The FCC currently issues three new amateur license classes: **Technician**, **General**, and **Amateur Extra**. Your operator class sets your privileges, while your call sign (such as a Group D format like **KF1XXX**) identifies your station.\n"
        "- **Term and renewal:** Licenses last **10 years**. You may apply to renew starting **90 days** before expiration.\n"
        "- **Grace period:** If your license expires, you have a **2-year grace period** to renew without retaking exams—but you **may not transmit** until the renewal is granted.\n"
        "- **Vanity calls and FCC email:** **Any licensed amateur** may request a vanity call sign. Keep a working **email address** on file; if the FCC cannot reach you, it can **revoke your station license or suspend your operator license**.\n"
        "- **International and maritime use:** International contacts are limited to amateur-radio purposes and personal remarks. Aboard a **US-documented vessel** in international waters, operate only with the **master's permission**.",
        [FCC],
    ),
    "T1D": (
        "Know what transmissions are allowed—and prohibited",
        "Amateur radio is a non-commercial, two-way service. Before keying the microphone, ask who the message is for and why you are sending it.\n"
        "- **No broadcasting or obscured codes:** **Broadcasting** (transmissions intended for the general public) is prohibited, though specific one-way transmissions like Morse code practice, event bulletins, beacons, and telecommand are allowed. Encoding messages to hide their meaning is allowed **only for space-station or model-craft control commands**.\n"
        "- **Content rules:** **Any obscene or indecent language** is prohibited. **Music** is allowed only when incidental to retransmitting manned-spacecraft communications. You may offer **amateur radio equipment** for sale only **occasionally** (not regularly).\n"
        "- **Narrow exceptions:** Control operators may be paid only when operating as part of **classroom instruction** at an educational institution. Supporting news gathering or broadcasting is allowed only for **immediate safety of human life or protection of property** when no other means exist.\n"
        "- **ID and auxiliary stations:** Always **identify during on-air tests**—only **model-craft telecommand** is exempt from on-air ID. An **auxiliary station** links a remote repeater receiver to the main transmitter. Avoid contacting countries whose administration has notified the **ITU** that it objects.",
        [FCC],
    ),
    "T1E": (
        "Every transmission has a control operator",
        "An amateur station may **never** transmit without a designated **control operator**—an amateur named by the station licensee to ensure FCC compliance. The **control point** is wherever the control operator performs that job.\n"
        "- **Privileges follow the person:** The **control operator's license class** determines transmitting privileges, not the radio or the station owner. Outside a true emergency, a Technician may **never** be the control operator in an Amateur Extra band segment.\n"
        "- **Shared accountability:** If the control operator is not the station licensee, **both** are responsible for proper operation.\n"
        "- **Satellites:** Any amateur licensed to transmit on a satellite's **uplink frequency** may act as control operator.\n"
        "- **Control methods:** **Any** amateur station may be **remotely controlled** (such as over the internet). **Automatic control** lets equipment like a **repeater** operate without a person manually keying each transmission.",
        [FCC],
    ),
    "T1F": (
        "Station identification, repeaters, and third parties",
        "Clear identification links every transmission back to a licensed operator. You must also make your station and records available **at any time** upon request by an FCC representative.\n"
        "- **The 10-minute rule:** Give your FCC call sign **at least every 10 minutes** during a communication and **at the end**—even when using tactical names like “Race Headquarters.”\n"
        "- **Phone identification:** Identify in **English** using either **phone or CW**. Self-assigned indicators may be spoken as **“stroke,” “slant,” or “slash”** (for example, *KL7CC slash W3*).\n"
        "- **Repeaters:** A repeater simultaneously retransmits another station on a different channel. If it accidentally relays a rule violation, the **originating station's control operator** is accountable.\n"
        "- **Third parties and clubs:** **Third-party traffic** is a message sent on behalf of another person. An unlicensed person may speak to a foreign station only if the U.S. has a **third-party agreement** with that country. A **club station license** requires at least **four members**.",
        [FCC],
    ),
    "T2A": (
        "Make contacts on simplex and repeaters",
        "On **simplex**, both stations transmit and receive on the exact same frequency. On a **repeater**, your radio listens on the repeater's output and shifts its transmitter to the repeater's input by the **repeater offset**.\n"
        "- **Key US numbers:** Standard offsets are **±600 kHz** on 2 meters and **±5 MHz** on 70 centimeters. The US 2-meter FM simplex national calling frequency is **146.520 MHz**.\n"
        "- **Calling on a repeater:** To see who is around, give your call sign followed by **“listening”** (don't call CQ on a repeater). To call a specific station, say **their call sign, then yours**.\n"
        "- **Calling on simplex:** **“CQ”** means *calling any station*. Repeat “CQ” a few times, say “this is” and your call sign, then pause to listen. To answer a CQ, send **the other station's call sign followed by yours**.\n"
        "- **Band plans:** Beyond FCC rules, a **band plan** is a voluntary agreement organizing modes and activities inside a band.",
        [],
    ),
    "T2B": (
        "Access repeaters and troubleshoot FM contacts",
        "Hearing a repeater clearly only proves its transmitter reaches you. Getting *into* the repeater requires the right offset, access tone or code, and clean audio.\n"
        "- **Access tones and codes:** **CTCSS** sends a continuous **sub-audible tone** with your voice to open repeater squelch; **DCS** uses a digital code. **DTMF** sends two simultaneous audio tones (like phone keypad tones) to command a repeater.\n"
        "- **DMR digital repeaters:** Program the repeater's **color code** to gain access, and program a **talkgroup ID** to join a specific conversation without hearing unrelated traffic.\n"
        "- **Handy controls:** **Squelch** mutes receiver noise when no signal is present. **Reverse** lets you listen on the repeater's input to see if you can work the other station directly on **simplex** (which avoids tying up a repeater).\n"
        "- **Troubleshooting and Q-signals:** If your FM voice drops out on loud peaks, **you are talking too loudly**. If two stations interfere on the same channel, **negotiate** continued use. **QRM** means interference from other stations; **QSY** means changing frequency. A **linked repeater network** retransmits signals received at one repeater across all linked repeaters.",
        [],
    ),
    "T2C": (
        "Operate cleanly in nets and emergencies",
        "A **directed net** brings order to busy frequencies, especially during public-service events and emergencies. Remember that **FCC Part 97 rules always apply**—even during ARES, RACES, or FEMA operations.\n"
        "- **Net discipline:** The **Net Control Station (NCS)** calls the net to order and directs who transmits. Unless you are reporting an emergency, **transmit only when directed by NCS**.\n"
        "- **Formal traffic:** “Traffic” means formal messages passed through a net. The **preamble** carries tracking details, and the **check** counts the words (or word equivalents) in the message text. Spell unusual words using a **standard phonetic alphabet**.\n"
        "- **ARES, RACES, and Winlink:** **ARES** consists of licensed volunteers who register skills and gear for public service. **RACES** is an FCC Part 97 civil-defense service requiring **civil defense agency certification**. **Winlink** relays email messages addressed with amateur call signs.\n"
        "- **Emergency frequency latitude:** Operating outside your license class's frequency privileges is permitted **only** for the **immediate safety of human life or protection of property**.",
        [FCC],
    ),
    "T3A": (
        "How radio waves bounce, fade, and align",
        "Radio signals rarely take a single straight path. Reflections off buildings, trees, and the sky cause signals to combine—sometimes boosting reception, sometimes canceling it out.\n"
        "- **Multipath and fading:** Moving a VHF handheld a few feet can change signal strength dramatically because **multipath** waves reinforce or cancel each other. On a moving mobile, rapid multipath flutter is called **picket fencing**. Multipath also increases **data error rates**.\n"
        "- **Polarization:** Match antenna orientation on direct VHF/UHF paths—**cross-polarization** cuts signal strength. Long-distance weak-signal VHF/UHF CW and SSB normally use **horizontal** polarization. Signals bounced off the **ionosphere** (which reflects HF waves) become **elliptically polarized**, so either vertical or horizontal antennas work, though random multipath combining causes irregular fading.\n"
        "- **Obstacles and weather:** If buildings block a repeater, aim a directional antenna at a **reflector**. **Vegetation** absorbs UHF/microwave signals, and **precipitation** reduces microwave range—while fog and rain have **little effect** on 10 and 6 meters.",
        [WAVES],
    ),
    "T3B": (
        "Frequency, wavelength, and the radio spectrum",
        "A radio wave consists of **electric and magnetic fields** oscillating at **right angles** to each other. The orientation of the **electric field** defines the wave's **polarization**.\n"
        "- **Speed of light:** In free space, **all radio frequencies travel at the same speed**—the speed of light, approximately **300,000,000 meters per second**.\n"
        "- **Frequency vs. wavelength:** Higher frequency means **shorter wavelength**. Convert between them with **Wavelength (meters) = 300 / Frequency (MHz)**. Amateur bands are nicknamed by their approximate wavelength (like “2 meters”).\n"
        "- **The three big ranges:** **HF** = 3–30 MHz, **VHF** = 30–300 MHz, and **UHF** = 300–3000 MHz.",
        [WAVES],
    ),
    "T3C": (
        "How signals reach beyond the horizon",
        "Different bands travel in very different ways. **HF** regularly bounces off the **ionosphere** for worldwide reach, while **VHF and UHF** signals usually pass straight into space—making local simplex range mostly limited to the **radio horizon**.\n"
        "- **Extending VHF/UHF range:** Atmospheric refraction bends waves slightly, making the **radio horizon** farther than the visual horizon. **Knife-edge diffraction** bends signals over ridges, and **temperature inversions** create **tropospheric ducting** for regular ~300-mile VHF/UHF contacts.\n"
        "- **Special VHF openings:** **Sporadic E** brings occasional strong beyond-the-horizon signals on 10, 6, and 2 meters. **Meteor scatter** works best on **6 meters**. **Auroral backscatter** gives VHF signals a distorted, **raspy** sound.\n"
        "- **Sunspots and the F region:** During peak sunspot activity, **6 and 10 meters** can open for long-distance F-region contacts—best on 10 meters from **dawn to shortly after sunset**.",
        [NOAA],
    ),
    "T4A": (
        "Wire up a clean, reliable station",
        "Every station ties together three paths: **DC power**, **RF to the antenna**, and **audio/control** signals. Keeping each path properly sized and connected prevents noise, dropouts, and damage.\n"
        "- **DC power and batteries:** A typical 50 W mobile FM radio needs **13.8 V at 12 A**. Use **short, heavy-gauge wires** to minimize transmit voltage drop, and connect a vehicle's negative lead at the **12-volt battery chassis ground**. Estimate battery runtime by dividing **ampere-hours (Ah) by average current draw**.\n"
        "- **RF metering and bonding:** Put an RF power or SWR meter **in the feed line between the transmitter and antenna**, choosing one rated for your **frequency and power**. Use **flat copper strap** for RF bonding.\n"
        "- **Digital modes and accessories:** A computer-radio digital interface carries **receive audio, transmit audio, and transmitter keying** (connect computer **“line in”** to transceiver **speaker** output, and computer audio output to transceiver audio input for modes like FT8). A **digital hotspot** links nearby radios to a digital voice or data network, and an **electronic keyer** assists in manual Morse sending.",
        [OPENSTAX + "9-4-ohms-law"],
    ),
    "T4B": (
        "Master your transceiver’s everyday controls",
        "Knowing what each front-panel control does lets you rescue weak signals, clear up garbled voices, and program digital radios quickly.\n"
        "- **Tuning and listening:** Enter frequencies with the **keypad or VFO knob**; use **scanning** to check a range of frequencies for activity. To hear a weak FM signal, open the **squelch** so receiver audio stays on continuously.\n"
        "- **Fixing distorted voices:** Slightly off-frequency **FM** sounds **distorted**. If an **SSB** reply sounds too high or low in pitch, adjust **RIT (Clarifier)**. If your own transmitted SSB sounds distorted, lower your **microphone gain**.\n"
        "- **Receiver filters:** Selecting a filter bandwidth matched to the mode cuts noise and interference; **2400 Hz** gives the best signal-to-noise ratio for **SSB** voice.\n"
        "- **Digital voice setup:** On **DMR**, load a **code plug** with repeater/talkgroup settings and enter a **group ID** to pick a talkgroup. On **D-STAR**, always program **your call sign** before transmitting.",
        [],
    ),
    "T5A": (
        "Voltage, current, power, and frequency",
        "Four core electrical quantities describe what happens inside every circuit and radio. Keep their names, definitions, and units straight:\n"
        "- **Voltage (volts):** Electrical pressure—a difference in **voltage** causes electrons to flow.\n"
        "- **Current (amperes):** The flow of electrons in a circuit. **Alternating current (AC)** reverses between positive and negative directions; **direct current (DC)** flows in one direction.\n"
        "- **Power (watts):** The rate at which electrical energy is used.\n"
        "- **Frequency (hertz):** The number of complete AC cycles per second.\n"
        "- **Conductors, insulators, and resistance:** Metals conduct well because they have **many free electrons**; **glass** is a good insulator. **Resistance** opposes DC, AC, and RF current alike.",
        [OPENSTAX + "9-1-electrical-current"],
    ),
    "T5B": (
        "Metric prefixes and decibels made simple",
        "Radio spans huge scales—from millionths of a volt at an antenna to billions of cycles per second. Metric prefixes and decibels keep the math compact.\n"
        "- **Big prefixes:** **kilo (k)** = 1,000 (10³), **Mega (M)** = 1,000,000 (10⁶), **Giga (G)** = 1,000,000,000 (10⁹). Example: **3.525 MHz = 3525 kHz**; **2425 MHz = 2.425 GHz**.\n"
        "- **Small prefixes:** **milli (m)** = 1/1,000 (10⁻³), **micro (µ)** = 1/1,000,000 (10⁻⁶), **pico (p)** = 10⁻¹². Example: **1.5 A = 1500 mA**; **500 mW = 0.5 W**; **1,000,000 pF = 1 µF**.\n"
        "- **Decibel (dB) shortcuts for power:** Double power = **+3 dB** (5 W → 10 W). Cut power to one-fourth (halve twice) = **−6 dB** (12 W → 3 W). Multiply power by 10 = **+10 dB** (20 W → 200 W).",
        ["https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e1995.pdf"],
    ),
    "T5C": (
        "Capacitance, inductance, impedance, and DC power",
        "Beyond simple resistance, radio circuits store energy in electric and magnetic fields and resist alternating current through impedance.\n"
        "- **Energy storage:** **Capacitance** (measured in **farads**) stores energy in an **electric field**. **Inductance** (measured in **henries**) stores energy in a **magnetic field**.\n"
        "- **Impedance:** The opposition to **AC current flow**, measured in **ohms**.\n"
        "- **Watch capitalization:** Kilohertz is **`kHz`** (lowercase `k`) and megahertz is **`MHz`** (uppercase `M`).\n"
        "- **DC power formula:** **`P = I × E`** (Power in watts = Current in amps × Voltage in volts), and rearranged **`I = P / E`**. Example: 13.8 V × 10 A = **138 W**; 120 W ÷ 12 V = **10 A**.",
        [AC, OPENSTAX + "14-5-oscillations-in-an-lc-circuit"],
    ),
    "T5D": (
        "Ohm’s law and series vs. parallel circuits",
        "**Ohm's Law** links voltage (**E**), current (**I**), and resistance (**R**). Memorize one triangle—`E` on top, `I` and `R` on the bottom—and you can solve every circuit calculation on the exam.\n"
        "- **Three forms:** **`E = I × R`** (voltage), **`I = E / R`** (current), and **`R = E / I`** (resistance).\n"
        "- **Quick check:** 90 V ÷ 3 A = **30 Ω**; 120 V ÷ 80 Ω = **1.5 A**; 2 A × 10 Ω = **20 V**.\n"
        "- **Series circuits:** One continuous loop—**current is always the same** through every component.\n"
        "- **Parallel circuits:** Separate branches across the same two points—**voltage is always the same** across every component.",
        [OPENSTAX + "10-2-resistors-in-series-and-parallel"],
    ),
    "T6A": (
        "Passive components, switches, and batteries",
        "Every radio is built from a handful of basic building blocks, each with a clear physical structure and job.\n"
        "- **Resistors and potentiometers:** A **resistor** opposes DC current flow. A **potentiometer** adjusts **resistance** and is commonly used as a **volume control**.\n"
        "- **Capacitors and inductors:** A **capacitor** (conductive surfaces separated by an insulator) stores energy in an **electric field**. An **inductor** (a coil of wire) stores energy in a **magnetic field**.\n"
        "- **Switches:** **SPST** opens or closes a single circuit (like component 3 in Figure T-2). **SPDT** switches one circuit between either of two other circuits.\n"
        "- **Batteries:** **NiMH, lithium-ion, lead-acid, and NiCd** are rechargeable; **carbon-zinc** is not rechargeable.",
        [AC],
    ),
    "T6B": (
        "Diodes and transistors: controlling current",
        "Semiconductors let circuits steer current one way or use a tiny control signal to switch and amplify much larger currents.\n"
        "- **Diodes:** Allow current in **only one direction** between the **anode** and **cathode** (cathode is usually marked with a **stripe**). Forward voltage drop is lower in some diode types than others. **Forward current** makes an **LED** emit light.\n"
        "- **Transistors:** Built from **three regions of semiconductor material**, transistors act as **electronic switches** and provide **power gain**.\n"
        "- **Two transistor families:** A **bipolar junction transistor (BJT)** has **emitter, base, and collector**. A **Field Effect Transistor (FET)** has **gate, drain, and source**.\n"
        "- **Amplifier gain:** Can refer to the output-to-input ratio of **voltage, current, or power**.",
        [],
    ),
    "T6C": (
        "Read electrical schematics with confidence",
        "A **schematic** is an electrical diagram using standard component symbols. Schematics accurately show **component connections**—not wire lengths or physical appearance.\n"
        "- **Figure T-1 (transistor lamp switch):** 1 = **resistor**, 2 = **transistor**, 3 = **lamp**, 4 = **battery**, 5 = ground.\n"
        "- **Figure T-2 (power supply):** 3 = **SPST switch**, 4 = **transformer**, 6 = **capacitor**, 8 = **LED**, 9 = **variable resistor** (plus fuse 2, rectifier diode 5, resistor 7, Zener diode 10).\n"
        "- **Figure T-3 (antenna tuner):** 2 = variable capacitor, 3 = **variable inductor**, 4 = **antenna**.",
        [FIGURES],
    ),
    "T6D": (
        "Common circuit building blocks",
        "Combine basic components and you get the subcircuits found inside every power supply and radio:\n"
        "- **Power-supply stages:** A **transformer** steps 120 V AC down to a lower AC voltage; a **rectifier** converts AC to varying DC; a **regulator** controls the output voltage.\n"
        "- **Tuned circuits:** An **inductor and capacitor** in series or parallel create a **resonant (tuned) circuit**.\n"
        "- **Switching and control:** A **relay** is an electrically controlled switch; a **transistor** (component 2 in Figure T-1) controls current flow; an **integrated circuit (IC)** packs many semiconductors and parts into one package.\n"
        "- **Wiring and displays:** **Shielded wire** prevents unwanted signals from coupling to or from the wire. A **meter** displays an electrical quantity as a numeric value, and an **LED** serves as a visual indicator.",
        [AC, FIGURES],
    ),
    "T7A": (
        "Inside a transceiver: how stages work together",
        "A **transceiver** combines a receiver and transmitter in one box. Each internal stage performs a single clear job:\n"
        "- **Receiver performance:** **Sensitivity** is how well a receiver detects weak signals; **selectivity** is how well it separates one signal from nearby signals.\n"
        "- **Frequency stages:** An **oscillator** generates a signal at a specific frequency; the **VFO** sets receive and transmit frequency; a **mixer** converts a signal from one frequency to another; a **transverter** converts a transceiver's input and output to another band.\n"
        "- **Transmitter stages:** **Modulation** combines speech with an RF carrier. Grounding the **PTT** input switches from receive to transmit. An **RF power amplifier** boosts transmit power, and its **SSB / CW-FM switch** configures the amplifier for proper operation in that mode.",
        [MIXER],
    ),
    "T7B": (
        "Troubleshoot distortion and interference",
        "Radio frequency interference (RFI) can stem from **fundamental overload**, **harmonics**, or **spurious emissions**. Start by checking your own equipment before blaming the neighbor's gear—or vice versa.\n"
        "- **Neighbor TV/radio complaints:** First verify your station works properly and doesn't interfere with **your own** radio or TV on the same channel. On non-fiber **cable TV**, first check that all coaxial connectors are tightly installed. If an AM/FM radio picks you up, it is failing to reject strong out-of-band signals—place a **filter at the affected receiver's antenna input**.\n"
        "- **Protecting your receiver:** Use a **band-reject filter** to reduce 2-meter interference from a nearby commercial FM broadcast station. If a neighbor's device interferes with you, work politely together to identify it, remind them FCC rules prohibit interfering devices, and ensure your station follows good amateur practice.\n"
        "- **Transmit audio and power troubles:** If FM repeater audio sounds distorted, check for **talking too loudly/too close** (over-deviation—talk farther from the mic), **being off frequency**, or a **bad location**. Add a **clip-on ferrite choke** to the mic cable to stop RF feedback. Unexpected **low RF output** from a solid-state rig often means **high SWR**.",
        [],
    ),
    "T7C": (
        "Test stations with dummy loads, analyzers, and SWR meters",
        "Good test gear keeps your signal clean and protects your transmitter from bad antennas or damaged coax.\n"
        "- **Dummy loads and analyzers:** A **dummy load** (a **50-ohm non-inductive resistor on a heat sink**) lets you test transmitters without radiating over the air. An **antenna analyzer** checks whether an antenna is resonant at your target frequency.\n"
        "- **Understanding SWR:** Measure SWR with a **directional wattmeter**. **1:1** is a perfect match; **4:1** signals an **impedance mismatch**. Solid-state transmitters cut power at high SWR to **protect the RF output amplifier transistors**.\n"
        "- **Feed-line health:** Power lost in feed line turns into **heat**. **Moisture contamination** causes coax failure, so use **UV-resistant jackets** to keep sunlight from cracking the jacket and letting water in. **Foam-dielectric** coax has **less loss per foot** than solid-dielectric coax.",
        [SWR],
    ),
    "T7D": (
        "Multimeters and soldering basics",
        "A **multimeter** measures **voltage and resistance** (plus current), making it the most useful tool on your workbench—as long as you connect it the right way.\n"
        "- **Meter hookup:** A **voltmeter** measures electric potential in **parallel**. An **ammeter** measures current in **series**.\n"
        "- **Measuring resistance safely:** Always make sure the circuit is **not powered**—trying to measure **voltage on the resistance setting** can damage the meter. An ohmmeter applies a **small current and measures the resulting voltage**. Across a large discharged capacitor, resistance **increases with time** as it charges.\n"
        "- **Soldering:** Never use **acid-core solder** on electronics (use rosin-core). A **cold tin-lead solder joint** looks **rough or lumpy** instead of bright and shiny.",
        [OPENSTAX + "10-4-electrical-measuring-instruments"],
    ),
    "T8A": (
        "Modulation modes and signal bandwidth",
        "Different radio modes pack information onto a carrier in different ways—trading off audio fidelity, receiver simplicity, and how much spectrum they occupy.\n"
        "- **AM and SSB:** **Single sideband (SSB)** is a form of **amplitude modulation**. It uses **narrower bandwidth** than FM (about **3 kHz** for voice), making it ideal for weak-signal long-distance VHF/UHF contacts. **Upper sideband (USB)** is standard on 10 meters, VHF, and UHF.\n"
        "- **FM and PM:** Commonly used for **VHF/UHF voice repeaters** (about **10–15 kHz** wide) and **VHF packet**. Compared to SSB, FM's disadvantage is that **only one signal can be received at a time**.\n"
        "- **Bandwidth ranking (narrowest to widest):** **CW** (~**150 Hz**, narrowest) → **SSB voice** (~**3 kHz**) → **VHF repeater FM** (**10–15 kHz**) → **AM fast-scan TV** (~**6 MHz**).",
        ["https://www.arrl.org/voice-modes"],
    ),
    "T8B": (
        "Communicate through amateur satellites",
        "Working a **Low Earth Orbit (LEO)** satellite—which circles Earth roughly every **100 minutes**—lets a modest Technician station talk hundreds of miles away.\n"
        "- **Tracking and Doppler:** Feed **Keplerian elements** into tracking software to get real-time maps, pass times/azimuth/elevation, and **Doppler shift** (frequency change caused by relative motion). **Spin fading** comes from rotation of the satellite and its antennas.\n"
        "- **Modes and bands:** Amateur satellites use **FM, SSB, and CW/data**. **U/V mode** means a **70-centimeter (UHF) uplink** and a **2-meter (VHF) downlink**.\n"
        "- **Beacons and telemetry:** A **satellite beacon** transmits **health and status telemetry**, and **anyone** is allowed to receive it.\n"
        "- **Good satellite etiquette:** Excessive uplink power **blocks access by other users**. On a linear transponder, match your **downlink signal strength to the satellite's beacon**.",
        [AMSAT],
    ),
    "T8C": (
        "Direction finding, contesting, and internet linking",
        "Amateur radio extends far beyond casual ragchews—from tracking down hidden transmitters to linking repeaters across continents.\n"
        "- **Finding signals:** **Radio direction finding (RDF)** locates noise interference or jamming; a **directional antenna** is key for a hidden transmitter hunt.\n"
        "- **Contesting and grids:** **Contesting** aims to contact as many stations as possible in a set time—keep exchanges brief with only proper ID and the required contest exchange. A **grid locator** is a letter-number code for a geographic location.\n"
        "- **Internet-linked radio:** **VoIP** sends voice digitally over the internet. A **gateway** connects amateur stations to the internet. **IRLP** links repeaters via the internet using **DTMF** tones over the air. **EchoLink** lets you transmit through a repeater **without using a radio** to start—after you **register your call sign and provide proof of license**.",
        [],
    ),
    "T8D": (
        "Digital modes, packet radio, and mesh networks",
        "Modern amateur radio blends RF with computer networking—from ultra-weak-signal contacts to tactical GPS maps and modified Wi-Fi links.\n"
        "- **Common modes:** **Packet radio**, **IEEE 802.11**, and **FT8** (a low signal-to-noise digital mode) are all digital modes. **PSK** stands for **Phase Shift Keying**. **CW** is another name for Morse code, and **NTSC** is an analog fast-scan color TV signal.\n"
        "- **Packet, ARQ, and APRS:** Packet transmissions include a **destination call-sign header**, a **checksum** for error detection, and **ARQ** (Automatic Repeat Request—receiver detects errors and requests retransmission). **APRS** carries **GPS position, text, and weather data** for real-time tactical maps.\n"
        "- **DMR, WSJT-X, and Mesh:** **DMR** time-multiplexes two digital voice signals on one **12.5 kHz** repeater channel. **WSJT-X** supports **Earth-Moon-Earth (EME)**, weak-signal propagation beacons, and **meteor scatter**. An **amateur radio mesh network** uses **commercial Wi-Fi hardware with modified firmware**.",
        ["https://wsjt.sourceforge.io/wsjtx-main_en.html"],
    ),
    "T9A": (
        "Antennas: length, polarization, and gain",
        "Your antenna converts electrical currents into radio waves and shapes where your signal goes. Its physical size ties directly to wavelength.\n"
        "- **Resonant lengths:** A **19-inch** vertical is a **resonant quarter-wave** on 2 meters. **Shortening** a dipole raises its resonant frequency. **Antenna loading** electrically lengthens a short element by adding **inductors**.\n"
        "- **Patterns and gain:** Polarization is the orientation of the **electric field**. A half-wave dipole radiates strongest **broadside**. **Antenna gain** measures signal strength increase in a chosen direction versus a reference antenna. A **beam antenna** (like a **Yagi**, the highest-gain choice on the exam) concentrates signals in one direction; a **5/8-wave** mobile whip has **more gain** than a 1/4-wave.\n"
        "- **Handheld trade-offs:** Short flexible handheld antennas suffer from **low efficiency**, and using a handheld **inside a vehicle** without an external antenna cuts signal strength due to the **vehicle's shielding effect**.",
        [WAVES],
    ),
    "T9B": (
        "Feed lines, connectors, and impedance matching",
        "**Coaxial cable**—typically **50 ohms**—is the most popular amateur feed line because it is **easy to use and requires few special installation considerations**.\n"
        "- **Coax losses:** Loss **increases with frequency**. **RG-213** has less loss than **RG-58**, and **air-insulated hardline** has the lowest loss of all. Extra loss also comes from **water intrusion, high SWR, and multiple connectors**.\n"
        "- **Connectors:** **PL-259** connectors are common on HF and VHF; **Type N** is best above **400 MHz**. Carefully **weatherproof (tape) PL-259, BNC, and Type N** connectors outdoors.\n"
        "- **Matching and SWR:** **SWR** measures how well a load matches a transmission line. An **antenna tuner (coupler)** matches the antenna system impedance to the transceiver's output. **Erratic SWR changes** point to a **loose connection** in the antenna or feed line.",
        [SWR],
    ),
    "T0A": (
        "Electrical safety in the shack",
        "Electricity can injure by **heating tissue, disrupting cellular electrical functions, and causing involuntary muscle contractions**—and even low-voltage batteries can start fires.\n"
        "- **AC wiring and fuses:** In US 120 V AC cables, **black** is the **hot** wire. A **fuse** removes power during an overload and must go **in series with the hot conductor only**. Replacing a 5 A fuse with a 20 A fuse risks **fire from excessive current**.\n"
        "- **Shock prevention:** Use **three-wire grounded cords**, tie AC-powered gear to a **common safety ground**, and **fully discharge high-voltage filter capacitors** (which stay hazardous after power-off) before opening equipment. Always verify your voltmeter and leads are **rated for the voltage**.\n"
        "- **Batteries and lightning:** Shorting an unprotected 12 V battery risks **burns, fire, or explosion**; rapidly charging or discharging it risks **overheating or out-gassing**. Mount coaxial **lightning arresters** on a grounded panel where feed lines enter the building, and **bond all external ground rods together** with heavy wire or conductive strap.",
        [OPENSTAX + "8-3-energy-stored-in-a-capacitor"],
    ),
    "T0B": (
        "Tower, antenna, and mechanical safety",
        "Putting antennas in the air brings gravity and overhead power lines into play—two hazards that demand zero shortcuts.\n"
        "- **Power-line clearance:** Always look for overhead electrical wires. Site every antenna so that if it falls, **no part can come within 10 feet of power wires**. Never attach an antenna to a **utility pole**—it could contact high-voltage lines.\n"
        "- **Climbing towers:** **Never** climb without a **helper or observer**. Always have proper **training**, an **approved climbing harness**, and **continuous tie-off**. Never climb a **crank-up tower** unless it is **retracted or mechanical safety locks are installed**. Run a safety wire through guy-line **turnbuckles** so vibration cannot loosen them.\n"
        "- **Tower grounding:** Follow **local electrical codes**. Drive **separate 8-foot ground rods for each tower leg**, bonded to the tower and to each other, using **short, direct ground wires without sharp bends**.",
        [],
    ),
    "T0C": (
        "RF exposure safety",
        "Radio signals are **non-ionizing radiation**—unlike X-rays or radioactivity, RF photons lack the energy to cause chemical changes in cells or damage DNA. Even so, strong RF fields can heat body tissue, and touching a transmitting antenna can cause an **RF burn to the skin**.\n"
        "- **What controls exposure:** Exposure depends on **frequency, power level, distance, and antenna radiation pattern**, plus **duty cycle** (the **percentage of time** the transmitter is transmitting during the averaging period, which sets **average exposure**). Cutting duty cycle from **100% to 50%** lets allowable power density **increase by a factor of 2**.\n"
        "- **Why frequency matters:** The human body absorbs RF energy more readily at some frequencies than others—among the exam's bands, **50 MHz** has the **lowest maximum permissible exposure**.\n"
        "- **Compliance:** The **station licensee** is responsible for ensuring no one exceeds FCC limits. Check compliance via **FCC OET Bulletin 65 calculations**, **computer modeling**, or **calibrated field measurements**, **re-evaluate** whenever you change transmitter or antenna equipment, and **relocate antennas** to lower exposure.",
        [EXPOSURE, WAVES],
    ),
}
