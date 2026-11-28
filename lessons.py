"""Reading notes keyed to NCVEC question groups; examples are worked in the text."""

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

SECTIONS = {
    "T1": "FCC rules and licensing", "T2": "Operating procedures",
    "T3": "Radio wave propagation", "T4": "Station setup and controls",
    "T5": "Electrical principles", "T6": "Electronic components",
    "T7": "Practical circuits and measurements", "T8": "Signals and emissions",
    "T9": "Antennas and feed lines", "T0": "Safety",
}

# Each passage also carries the page of the official group via its first question.
LESSONS = {
    "T1A": (
        "Who governs the airwaves?",
        "Amateur radio gives licensed operators shared spectrum for communication, experimentation "
        "and training. The FCC issues US grants and enforces Part 97. Volunteers coordinate "
        "repeater pairs locally. This distinction matters when two stations interfere: "
        "coordination reduces foreseeable conflicts, while deliberate interference violates the "
        "rules. For a first license, look up the grant in the FCC database before transmitting. A "
        "successful exam starts that process.",
        [FCC],
    ),
    "T1B": (
        "Fit the entire emission inside the band",
        "A frequency display marks a reference point. Voice modulation spreads energy around it. "
        "For example, an upper sideband extending 3 kHz above 28.499 MHz reaches 28.502 MHz, "
        "beyond the Technician 10 m phone segment of 28.300–28.500 MHz. Allow room for bandwidth "
        "and frequency error. Check the emission type as well as frequency and license class. "
        "Secondary users must protect primary users. The Technician HF power ceiling is 200 W peak "
        "envelope power.",
        [FCC],
    ),
    "T1C": (
        "Follow a license through its lifetime",
        "The FCC issues new Technician, General and Amateur Extra licenses. Your call sign "
        "identifies the station and your operator class determines privileges. A normal license "
        "term is ten years. You may request renewal starting 90 days before expiration. The "
        "two-year grace period preserves the opportunity to renew, but transmitting privileges "
        "lapse at expiration. Keep your email and mailing address current so FCC correspondence "
        "reaches you.",
        [FCC],
    ),
    "T1D": (
        "Decide whether a transmission is permitted",
        "Ask who should receive the message, whose interests it serves and what it contains. A "
        "transmission aimed at the general public is broadcasting. A propagation beacon also "
        "transmits one way and has a specifically authorized technical purpose. Occasional offers "
        "of your amateur equipment for sale are permitted. Ordinary commercial traffic, obscene "
        "language and encoding to hide a message's meaning are prohibited. Open digital modulation "
        "can sound unintelligible while using a publicly documented code.",
        [FCC],
    ),
    "T1E": (
        "Trace control back to a person",
        "Every transmitting station needs a designated control operator. Their license privileges "
        "govern the transmission, even on someone else's equipment. The control point is wherever "
        "the control function is performed. An internet link can place that point far from the "
        "transmitter. Automatic control allows a repeater to respond to an input without someone "
        "pressing a key for each transmission. The licensee and a separately designated control "
        "operator share responsibility for proper operation.",
        [FCC],
    ),
    "T1F": (
        "Identify the station and the message origin",
        "During an ordinary contact send the assigned call sign at least every ten minutes and at "
        "the end. A tactical name such as Aid Station One helps route traffic but still requires "
        "the licensed ID. On phone, spoken identification uses English. A repeater receives on one "
        "channel and retransmits on another. If it inadvertently relays a prohibited message, "
        "trace accountability to the originating station's control operator. Third-party traffic "
        "carries a message on someone else's behalf and has additional international restrictions.",
        [FCC],
    ),
    "T2A": (
        "Work a repeater pair",
        "Suppose you hear a repeater on 146.940 MHz with a negative 600 kHz offset. Your receiver "
        "stays on 146.940 and your transmitter goes to 146.340 MHz. On simplex both stations share "
        "one frequency. The US 2 m FM simplex calling frequency is 146.520 MHz. Listen before "
        "transmitting. On an apparently quiet simplex channel, ask whether it is in use. Someone "
        "nearby may hear one end of a conversation that you cannot hear.",
        [],
    ),
    "T2B": (
        "Separate access from modulation",
        "A repeater can hear RF and still keep its transmitter silent. Its input may require "
        "CTCSS, a continuous low-frequency audio tone, or a specified digital access code. DTMF "
        "instead sends two audio frequencies per key. DMR talkgroups select logical conversations "
        "on a shared system. To find out whether two local stations could move to simplex, listen "
        "on the repeater input using reverse. If intelligibility collapses when you speak loudly "
        "on FM, excessive microphone drive can push deviation beyond the receiver passband.",
        [],
    ),
    "T2C": (
        "Pass a message through a net",
        "A directed net gives one station the job of organizing turns. Check in, wait for net "
        "control and keep the frequency clear for priority traffic. For a formal message, copy the "
        "wording exactly. The check is a word count that helps detect a missing word, while "
        "phonetics help distinguish similar sounds. ARES organizes amateur public service. RACES "
        "operates under civil defense arrangements. Emergency drills still follow ordinary "
        "operating rules. Part 97 addresses immediate safety of life or protection of property "
        "when normal systems are unavailable.",
        [FCC],
    ),
    "T3A": (
        "Add the electric fields before computing power",
        "At the receiver, a reflected signal adds coherently to the direct signal. For two equal "
        "field amplitudes E with relative phase φ, received power is proportional to |E + E "
        "exp(iφ)|² = 2E²(1 + cos φ). An extra half-wavelength of path changes phase by π and can "
        "turn a maximum into a null. Moving a handheld a short distance can restore reception. "
        "Polarization describes the electric-field direction. Turning one linear antenna crosswise "
        "to the other reduces coupling on a direct path. For two ideal linearly polarized antennas "
        "the field projection is proportional to cos θ, so the received power fraction is cos² θ. "
        "At 45° the polarization loss is about 3 dB.",
        [WAVES, "https://web.stanford.edu/~dntse/papers/main.pdf"],
    ),
    "T3B": (
        "Convert between a band name and a frequency",
        "One cycle advances one wavelength in one period, so λ = v/f. In free space v = c ≈ 3.00 × "
        "10⁸ m/s. With frequency in MHz this becomes λ in metres ≈ 300/f. At 146 MHz the result is "
        "2.05 m. The electric and magnetic fields of a plane wave are mutually perpendicular and "
        "transverse to propagation. HF spans 3–30 MHz, VHF 30–300 MHz and UHF 300–3000 MHz. Band "
        "names such as two metres are approximate.",
        [WAVES],
    ),
    "T3C": (
        "Identify the medium that bends the ray",
        "For ordinary VHF coverage, first consider antenna height and the radio horizon. "
        "Refraction in the lower atmosphere can extend range, and temperature inversions can "
        "support tropospheric ducting. HF paths can return to Earth through the ionospheric F "
        "region. The lower D region absorbs energy through electron collisions and can strongly "
        "attenuate signals during solar flares. Sporadic E can extend 6 m range. Ionized meteor "
        "trails provide short-lived scattering paths, so the duration of an opening is a useful "
        "clue.",
        [NOAA],
    ),
    "T4A": (
        "Trace the signal and its return path",
        "Trace a digital transmission from computer audio through the transceiver to the feed "
        "line. Receive audio travels back to the decoder. Control or push-to-talk is another "
        "function, even when one USB cable carries all three. Insert a through-line power or SWR "
        "meter between transmitter and antenna system, observing its direction marking. A mobile "
        "supply must handle transmit current. If cable loop resistance is 0.10 Ω, a 15 A "
        "transmission loses 1.5 V across the wiring. For portable operation, a 12 Ah battery "
        "supplying an average 2 A has an ideal runtime of 6 hours.",
        [OPENSTAX + "9-4-ohms-law"],
    ),
    "T4B": (
        "Choose a control by its effect",
        "Squelch mutes audio below a threshold. Setting it too high hides weak signals. RF gain "
        "changes receiver amplification, while AGC adjusts gain as signal strength varies. RIT "
        "shifts the receive tuning alone, useful when a correspondent is slightly off frequency. A "
        "narrow CW filter admits less competing energy than a voice filter but clips speech if "
        "made too narrow. A noise blanker targets brief impulses. Repeater memories can retain "
        "frequency, offset and access tone together.",
        [],
    ),
    "T5A": (
        "Distinguish charge, current and potential",
        "A current of 1 A transports 1 C of charge per second. A potential difference of 1 V "
        "corresponds to 1 J per coulomb. In a metal the mobile electrons drift opposite "
        "conventional current. A source maintains a potential difference, and a closed conducting "
        "path permits sustained current. DC flows in one direction even when its magnitude varies. "
        "AC reverses direction. Frequency counts complete cycles per second, so a 60 Hz sine wave "
        "has a period of 16.7 ms.",
        [OPENSTAX + "9-1-electrical-current"],
    ),
    "T5B": (
        "Keep dimensions while converting units",
        "A milliampere is 10⁻³ A and a microampere is 10⁻⁶ A. Thus 0.35 A = 350 mA, while 3.5 MHz "
        "= 3500 kHz. For power, gain in dB = 10 log₁₀(Pout/Pin). Doubling power gives about +3 dB, "
        "halving gives −3 dB, and a tenfold increase gives +10 dB. Two successive stages multiply "
        "power ratios, so their dB values add. A 10 W transmitter followed by a 3 dB feed-line "
        "loss delivers about 5 W.",
        ["https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e1995.pdf"],
    ),
    "T5C": (
        "Separate energy storage from dissipation",
        "A capacitor stores electric-field energy ½CV² and an inductor stores magnetic-field "
        "energy ½LI². For a sinusoid their reactance magnitudes are 1/(2πfC) and 2πfL. Increasing "
        "frequency therefore changes them in opposite directions. Impedance combines resistance "
        "and reactance in ohms. For DC, P = VI, so a 13.8 V supply delivering 2 A provides 27.6 W. "
        "For sinusoidal AC, average real power is Vrms Irms cos φ, where φ is the voltage–current "
        "phase difference.",
        [AC, OPENSTAX + "14-5-oscillations-in-an-lc-circuit"],
    ),
    "T5D": (
        "Use the circuit topology before Ohm’s law",
        "A single series path carries the same current through every element because charge cannot "
        "accumulate indefinitely at a junction. Parallel branches share the same terminal voltage. "
        "Place two 100 Ω resistors in parallel across 10 V: each draws 0.10 A, the source supplies "
        "0.20 A and the equivalent resistance is 50 Ω. In series across the same supply, their "
        "combined 200 Ω draws 0.05 A and each drops 5 V. Check that the voltage drops sum to the "
        "source voltage.",
        [OPENSTAX + "10-2-resistors-in-series-and-parallel"],
    ),
    "T6A": (
        "Read components by what they do with energy",
        "A resistor dissipates electrical energy as heat. A potentiometer provides an adjustable "
        "contact along a resistive element. A capacitor separates charge on conductors across a "
        "dielectric, while an inductor builds magnetic flux around a current path. A switch "
        "changes circuit connectivity. Count poles as independent circuits and throws as possible "
        "destinations per pole. A fuse opens on excessive current. Battery chemistry determines "
        "whether a cell is designed for recharging.",
        [AC],
    ),
    "T6B": (
        "Recognize a controlled current path",
        "A diode conducts preferentially in one direction. The cathode of a common axial diode is "
        "marked by a band. An LED converts some forward electrical power to light. A bipolar "
        "transistor has a base, emitter and collector. A field-effect transistor has a gate, "
        "source and drain. The input can control power drawn from a supply, allowing amplification "
        "or switching. Gain describes an output-to-input ratio. The supply accounts for the extra "
        "output power.",
        [],
    ),
    "T6C": (
        "Trace a schematic by nodes",
        "Start at a supply terminal and follow connected lines through each component to the "
        "return. The drawing shows electrical connections and component types. Distances on the "
        "page carry no physical scale. Recognize a resistor by its zigzag in these drawings, a "
        "capacitor by two separated plates and a coil by successive loops. An arrow touching a "
        "resistive element indicates a wiper. In the supplied figures, first identify each symbol, "
        "then trace its neighbors to infer its role.",
        [FIGURES],
    ),
    "T6D": (
        "Follow energy through a power supply",
        "A transformer couples changing magnetic flux between windings. For an ideal transformer, "
        "Vs/Vp = Ns/Np, with current changing inversely under load. A rectifier steers current "
        "into one polarity, a capacitor can smooth the resulting pulsations and a regulator holds "
        "output voltage near a target. A relay uses an electromagnet to move contacts. In a tuning "
        "circuit electric and magnetic energy exchange between C and L. Their ideal resonance is "
        "f₀ = 1/(2π√LC).",
        [AC, FIGURES],
    ),
    "T7A": (
        "Follow a signal through a receiver",
        "A mixer translates frequency. Multiplying two sinusoids gives terms at the sum and "
        "difference frequencies. Mix a 146 MHz input with a 135.3 MHz oscillator and a filter can "
        "select the 10.7 MHz difference. Tuning the oscillator lets that filter stay fixed. "
        "Sensitivity describes how weak a signal can be detected. Selectivity describes the "
        "ability to reject nearby signals. A preamplifier ahead of the receiver raises the RF "
        "input level. A transmitter power amplifier supplies RF power to the antenna system.",
        [MIXER],
    ),
    "T7B": (
        "Locate distortion before choosing a filter",
        "If nearby strong stations appear at several frequencies, a receiver front end may be "
        "overloading. Reducing the input level can restore reception. In a transmitter, overdrive "
        "creates distortion. Excessive FM deviation can make peaks of speech break up in the "
        "receiving passband. For interference to consumer equipment, first determine whether the "
        "amateur transmitter is functioning properly. RF can also enter the affected device "
        "through leads and be detected by its electronics. A ferrite choke on that path may help.",
        [],
    ),
    "T7C": (
        "Compare forward and reflected waves",
        "A dummy load terminates the transmitter in a known resistance and dissipates test power. "
        "On a nearly lossless line, SWR = (1 + |Γ|)/(1 − |Γ|), where Γ is reflected voltage "
        "divided by incident voltage. At 2:1, |Γ| = 1/3 and the reflected power fraction is 1/9. "
        "Inspect connectors and water ingress when readings change unexpectedly. A lossy cable "
        "attenuates the return wave too, so a reassuring meter reading at the radio can coexist "
        "with poor delivery at the antenna.",
        [SWR],
    ),
    "T7D": (
        "Choose how the meter enters the circuit",
        "A voltmeter samples a potential difference in parallel and should draw little current. An "
        "ammeter goes in series and should drop little voltage. Connecting its low-resistance "
        "current input across a supply can draw damaging current. For resistance, de-energize the "
        "circuit and discharge stored energy first. Parallel paths can lower the in-circuit "
        "reading. A capacitor may initially pass the meter's charging current and then appear to "
        "increase in resistance as it charges.",
        [OPENSTAX + "10-4-electrical-measuring-instruments"],
    ),
    "T8A": (
        "Budget bandwidth for the information",
        "A voice tone at frequency fa modulating a carrier at fc produces AM sidebands at fc ± fa. "
        "Single sideband transmits one sideband and suppresses the carrier. A voice SSB signal "
        "typically occupies about 3 kHz. A narrow receive filter admits less noise power for "
        "roughly flat noise spectral density, one reason SSB is useful for weak voice signals. FM "
        "varies instantaneous frequency with the audio waveform and is common on local repeaters. "
        "Fast-scan television needs far more bandwidth than speech. For scale, the pool uses about "
        "150 Hz for CW, 10–15 kHz for repeater FM voice and 6 MHz for AM fast-scan television.",
        ["https://www.arrl.org/voice-modes"],
    ),
    "T8B": (
        "Predict the sign of satellite Doppler",
        "The uplink runs from Earth to spacecraft and the downlink returns to Earth. With closing "
        "radial speed v much smaller than c, the downlink shift is approximately +fv/c. At 435 MHz "
        "and 6 km/s closing speed this is +8.7 kHz. As the satellite recedes, the sign reverses. "
        "The same pass produces a smaller shift at 145 MHz. Track the pass, listen to the downlink "
        "and use only enough uplink power for reliable access to the shared satellite. U/V denotes "
        "a UHF uplink and VHF downlink. Compare your returned signal to the beacon when setting "
        "power on a linear transponder.",
        [AMSAT],
    ),
    "T8C": (
        "Use direction and position as information",
        "Rotate a directional antenna and note the bearing of a peak or null. One bearing defines "
        "a line of possible transmitter locations. Bearings from other positions can narrow it to "
        "an intersection. A grid locator encodes an area of latitude and longitude for a compact "
        "on-air exchange. In contests, listen for the required exchange and keep it brief. "
        "Internet-linked systems such as EchoLink can bridge radio coverage areas through an "
        "internet connection.",
        [],
    ),
    "T8D": (
        "Distinguish modulation, framing and application",
        "Phase-shift keying conveys information through carrier phase changes. Packet protocols "
        "organize bits into frames with addresses and error checks. A receiver can detect a "
        "damaged frame and request retransmission in a connected link. Forward error correction "
        "adds redundancy that allows some errors to be repaired locally. APRS carries reports such "
        "as position and weather. FT8 is a weak-signal digital mode with structured exchanges. A "
        "waterfall plots frequency along one axis and time along the other, with intensity "
        "indicating signal strength.",
        ["https://wsjt.sourceforge.io/wsjtx-main_en.html"],
    ),
    "T9A": (
        "Translate wavelength into antenna geometry",
        "At 146 MHz the free-space wavelength is about 2.05 m. An idealized half-wave dipole "
        "therefore spans about 1.03 m tip to tip, with each arm about 0.51 m. End effects usually "
        "shorten the resonant physical length. Current is greatest near the center of a thin "
        "center-fed half-wave dipole. Radiation is strongest broadside in free space, with nulls "
        "along the wire. A directional antenna concentrates radiation into some angles. Gain "
        "relates that intensity to a reference antenna for the same input power.",
        [WAVES],
    ),
    "T9B": (
        "Distinguish matching from efficiency",
        "A coaxial line's characteristic impedance sets the voltage-to-current ratio of a "
        "traveling wave. For a 50 Ω line with a 100 Ω resistive termination, Γ = (100 − 50)/(100 + "
        "50) = 1/3 and SWR = 2. A tuner can transform the impedance seen by the transmitter while "
        "the antenna-side line still has standing waves and loss. Even a matched dummy load has "
        "1:1 SWR. Choose cable by attenuation at the operating frequency and protect outdoor "
        "connectors against water.",
        [SWR],
    ),
    "T0A": (
        "Trace fault current and stored energy",
        "A low-voltage battery can still supply enough short-circuit current to heat wiring "
        "intensely because heating scales as I²R. Correctly sized overcurrent protection "
        "interrupts a fault before conductors overheat. A fuse of higher rating can defeat that "
        "protection. The equipment grounding conductor provides a fault-current path. Stored "
        "energy can persist after unplugging a supply: a 100 µF capacitor charged to 300 V stores "
        "½CV² = 4.5 J. Treat charged capacitors as energized components.",
        [OPENSTAX + "8-3-energy-stored-in-a-capacitor"],
    ),
    "T0B": (
        "Consider the whole fall radius",
        "Before locating a mast, consider where the antenna and support could land if they fell in "
        "any direction. Maintain clearance from power lines throughout raising, lowering and a "
        "possible fall. Never climb an unguyed tower designed to be guyed. Inspect the climbing "
        "equipment and use appropriate fall protection and a ground helper. Ground and bond the "
        "tower system according to applicable electrical requirements. A lightning path includes "
        "its conductors and connections as well as its ground electrodes.",
        [],
    ),
    "T0C": (
        "Relate exposure to power, geometry and time",
        "RF photons have energy hf. At 146 MHz this is about 6 × 10⁻⁷ eV, far below typical "
        "ionization energies. Absorption of RF power can still heat tissue. For a far-field "
        "free-space estimate in the direction of linear gain G, average power density is Pavg "
        "G/(4πr²). Doubling distance quarters this estimate. Account for both modulation duty "
        "factor and fraction of time transmitting. Actual exposure evaluations also depend on "
        "frequency, environment, antenna pattern and near-field geometry.",
        [EXPOSURE, WAVES],
    ),
}
