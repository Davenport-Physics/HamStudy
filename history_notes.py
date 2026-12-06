"""Verified historical, etymological, and practical reference tooltips for HamStudy."""

from dataclasses import dataclass
import html
import re


@dataclass(frozen=True)
class ContextNote:
    id: str
    title: str
    subtitle: str
    explanation: str
    patterns: tuple[str, ...]
    sources: tuple[tuple[str, str], ...]
    sections: tuple[str, ...] = ()
    details: tuple[str, ...] = ()


NOTES: tuple[ContextNote, ...] = (
    # =========================================================================
    # T1: FCC Rules & Licensing
    # =========================================================================
    ContextNote(
        id="ham_radio",
        title="“Ham” Radio",
        subtitle="Why amateur radio operators are called hams",
        explanation=(
            "In late 19th-century landline telegraphy, professional wire operators mocked clumsy or "
            "sloppy Morse senders as “ham-fisted” or simply “hams.” When early amateur wireless "
            "experimenters began crowding the airwaves alongside commercial stations, pros revived "
            "the insult—and amateurs defiantly adopted it as a badge of pride by the 1920s. "
            "Popular acronyms like “Hertz-Armstrong-Marconi” or “Hyman-Almy-Murray” are later folklore."
        ),
        patterns=(r"\bham radio\b",),
        sources=(
            ("Wikipedia · Etymology of “ham radio”", "https://en.wikipedia.org/wiki/Etymology_of_ham_radio"),
            ("ARRL · What is Ham Radio?", "https://www.arrl.org/what-is-ham-radio"),
        ),
        sections=("T1",),
    ),
    ContextNote(
        id="fcc_part97",
        title="FCC & 47 CFR Part 97",
        subtitle="Where US amateur radio law lives",
        explanation=(
            "The Communications Act of 1934 created the Federal Communications Commission (FCC) to "
            "replace the earlier Federal Radio Commission. In the Code of Federal Regulations (CFR), "
            "Title 47 covers Telecommunication, and Part 97 is the dedicated rulebook governing the "
            "U.S. Amateur Radio Service."
        ),
        patterns=(r"\b47 CFR Part 97\b", r"\bPart 97\b"),
        sources=(
            ("eCFR · 47 CFR Part 97", "https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-97"),
            ("Wikipedia · Federal Communications Commission", "https://en.wikipedia.org/wiki/Federal_Communications_Commission"),
        ),
        sections=("T1", "T2"),
    ),
    ContextNote(
        id="csce_ve",
        title="CSCE & Volunteer Examiner Coordinators (VECs)",
        subtitle="What happens right after you pass your exam",
        explanation=(
            "Volunteer Examiners (VEs) administer exams under an FCC-accredited VEC and hand you a "
            "Certificate of Successful Completion of Examination (CSCE) as proof of passing."
        ),
        patterns=(r"\bCertificate of Successful Completion of Examination\b", r"\bVolunteer Examiners\b"),
        sources=(
            ("eCFR · 47 CFR § 97.509 (Administering exams)", "https://www.ecfr.gov/current/title-47/section-97.509"),
            ("ARRL · Exam Sessions & VEC", "https://www.arrl.org/exam-sessions"),
        ),
        sections=("T1",),
        details=(
            "CSCE validity: 365 days from the exam date for exam-element credit.",
            "Major U.S. VECs include ARRL VEC, W5YI, GLAARG (online exams), and Laurel VEC (free sessions).",
            "For your first license, wait for your call sign in ULS before transmitting; for an upgrade, a valid CSCE lets you use new privileges right away with /AG or /AE.",
        ),
    ),
    ContextNote(
        id="uls_database",
        title="FCC ULS Database & Application Fee",
        subtitle="How your license actually gets issued",
        explanation=(
            "The Universal Licensing System (ULS) is the FCC’s authoritative public license "
            "registry. Before taking your exam, you create a free FCC Registration Number (FRN) "
            "in CORES so your VEC can file your passing exam electronically."
        ),
        patterns=(r"\bULS database\b", r"\bUniversal Licensing System\b"),
        sources=(
            ("ARRL · FCC Application Fee", "https://www.arrl.org/fcc-application-fee"),
            ("eCFR · 47 CFR § 97.5 (Station license grant)", "https://www.ecfr.gov/current/title-47/section-97.5"),
        ),
        sections=("T1",),
        details=(
            "FCC application fee: $35 for a new license, renewal, or vanity call sign (administrative address/email updates are free).",
            "After your VEC submits your paperwork, the FCC emails a payment link—licenses typically post in ULS within 1–2 business days after payment.",
        ),
    ),
    ContextNote(
        id="phonetic_alphabet",
        title="Standard Phonetic Alphabet (ICAO / ITU)",
        subtitle="Why operators say Alfa, Bravo, Charlie",
        explanation=(
            "Developed by the International Civil Aviation Organization (ICAO) in the 1950s and "
            "adopted by the ITU and NATO, the spelling alphabet assigns each letter a distinct "
            "codeword tested across accents and noisy radio links so similar-sounding letters like "
            "B, D, P, and T are never confused on weak voice circuits."
        ),
        patterns=(r"\bphonetic alphabet\b",),
        sources=(
            ("Wikipedia · NATO phonetic alphabet", "https://en.wikipedia.org/wiki/NATO_phonetic_alphabet"),
            ("ARRL · Phonetics", "https://www.arrl.org/phonetics"),
        ),
        sections=("T1", "T2"),
        details=(
            "A Alfa · B Bravo · C Charlie · D Delta · E Echo · F Foxtrot · G Golf · H Hotel · I India",
            "J Juliett · K Kilo · L Lima · M Mike · N November · O Oscar · P Papa · Q Quebec · R Romeo",
            "S Sierra · T Tango · U Uniform · V Victor · W Whiskey · X X-ray · Y Yankee · Z Zulu",
        ),
    ),
    ContextNote(
        id="cw",
        title="CW — Continuous Wave (Morse Code)",
        subtitle="Why “Continuous Wave” means Morse code",
        explanation=(
            "Early spark-gap transmitters (1890s–1920s) sent broad, noisy bursts of decaying “damped "
            "waves” that splattered across wide swaths of spectrum. When vacuum-tube oscillators "
            "arrived after World War I, they generated a clean, steady, single-frequency “continuous "
            "wave” (CW) that operators switched on and off with a telegraph key. Because CW was "
            "almost exclusively used for on-off keyed Morse code, the name CW permanently stuck—and "
            "explains why Morse has the narrowest bandwidth (~150 Hz) of common modes."
        ),
        patterns=(r"\bCW\b",),
        sources=(
            ("Wikipedia · Continuous wave", "https://en.wikipedia.org/wiki/Continuous_wave"),
            ("ARRL · Learning Morse Code (CW)", "https://www.arrl.org/learning-morse-code"),
        ),
    ),
    ContextNote(
        id="phone_mode",
        title="Phone (Radiotelephony)",
        subtitle="Why voice radio is called “phone”",
        explanation=(
            "“Phone” is traditional radio shorthand for radiotelephony—transmitting human speech "
            "(from Greek phōnē, meaning voice or sound)—as distinguished from radiotelegraphy "
            "(sending Morse code by CW)."
        ),
        patterns=(r"\bphone\b",),
        sources=(
            ("Wikipedia · Radiotelephony", "https://en.wikipedia.org/wiki/Radiotelephony"),
        ),
        sections=("T1",),
    ),
    ContextNote(
        id="tech_hf_subbands",
        title="Exact Technician HF Privileges (47 CFR § 97.301)",
        subtitle="The four HF sub-bands open to Technician licensees",
        explanation=(
            "While Technicians enjoy full privileges on all bands 50 MHz and above, Part 97 also "
            "grants targeted HF privileges (up to 200 W PEP) for worldwide CW and 10-meter voice/data."
        ),
        patterns=(r"\bHF privileges\b", r"\bsegments of 80, 40, 15, and 10 meters\b"),
        sources=(
            ("eCFR · 47 CFR § 97.301 (Authorized frequency bands)", "https://www.ecfr.gov/current/title-47/section-97.301"),
            ("ARRL · US Amateur Radio Bands", "https://www.arrl.org/graphical-frequency-allocations"),
        ),
        sections=("T1",),
        details=(
            "80 meters: 3.525 – 3.600 MHz (CW only)",
            "40 meters: 7.025 – 7.125 MHz (CW only)",
            "15 meters: 21.025 – 21.200 MHz (CW only)",
            "10 meters: 28.000 – 28.300 MHz (CW, RTTY, Data) · 28.300 – 28.500 MHz (CW, SSB voice)",
        ),
    ),
    ContextNote(
        id="ariss_iss",
        title="Contacting the International Space Station (ARISS)",
        subtitle="Real frequencies to hear or work the ISS with a handheld",
        explanation=(
            "Any Technician can listen to or work through the ISS cross-band FM repeater—or copy "
            "ISS Slow-Scan TV (SSTV) events—using a 2m/70cm handheld and a modest directional antenna "
            "during a 10-minute overhead pass."
        ),
        patterns=(r"\bInternational Space Station\b", r"\bISS\b"),
        sources=(
            ("ARISS · Contacting the ISS & Frequencies", "https://www.ariss.org/contact-the-iss.html"),
            ("Wikipedia · ARISS", "https://en.wikipedia.org/wiki/Amateur_Radio_on_the_International_Space_Station"),
        ),
        sections=("T1",),
        details=(
            "Cross-band FM repeater: Uplink 145.990 MHz (67.0 Hz CTCSS) → Downlink 437.800 MHz FM.",
            "Direct astronaut voice & SSTV downlink: 145.800 MHz FM worldwide.",
            "APRS packet digipeater: 145.825 MHz FM (1200-baud packet).",
            "Tip: Adjust the 70 cm downlink by up to ±10 kHz across the pass for Doppler shift.",
        ),
    ),
    ContextNote(
        id="secondary_allocations",
        title="Secondary Allocations in Practice",
        subtitle="Real primary services sharing Technician bands",
        explanation=(
            "Where amateurs hold a secondary allocation under 47 CFR § 97.303, primary government or "
            "commercial services have priority and amateurs must avoid causing harmful interference."
        ),
        patterns=(r"\bsecondary allocations\b", r"\bsecondary\b"),
        sources=(
            ("eCFR · 47 CFR § 97.303 (Frequency sharing)", "https://www.ecfr.gov/current/title-47/section-97.303"),
        ),
        sections=("T1",),
        details=(
            "70 cm (420–450 MHz): U.S. military radiolocation (such as PAVE PAWS missile-warning radars) is primary—some regions near radar sites cap amateur power at 50 W.",
            "33 cm (902–928 MHz) & 23 cm (1240–1300 MHz): Shared with federal radiolocation and unlicensed ISM devices.",
            "60 m (5 MHz, General/Extra): Shared with federal fixed/mobile stations on five discrete channels.",
        ),
    ),
    ContextNote(
        id="rtty",
        title="RTTY — Radioteletype",
        subtitle="Teleprinters over shortwave radio",
        explanation=(
            "Radioteletype grew out of mechanical Baudot teleprinter machines wired to HF radios "
            "beginning in the 1920s–1940s. Shifting a carrier slightly between two tones (“mark” "
            "and “space”—frequency-shift keying) typed live text across oceans decades before "
            "personal computers existed."
        ),
        patterns=(r"\bRTTY\b",),
        sources=(
            ("Wikipedia · Radioteletype", "https://en.wikipedia.org/wiki/Radioteletype"),
        ),
        sections=("T1",),
    ),
    ContextNote(
        id="pep",
        title="PEP — Peak Envelope Power",
        subtitle="Why transmitters are rated by envelope peaks",
        explanation=(
            "Voice modes like SSB have huge swings between silent pauses and loud syllables, so "
            "average power varies constantly with how you speak. The FCC measures legal limits in "
            "Peak Envelope Power—the average RF power during one RF cycle at the crest of the "
            "modulation envelope—so every mode is judged on a consistent physical ceiling."
        ),
        patterns=(r"\bPeak Envelope Power\b", r"\bPEP\b"),
        sources=(
            ("Wikipedia · Peak envelope power", "https://en.wikipedia.org/wiki/Peak_envelope_power"),
        ),
        sections=("T1",),
    ),
    ContextNote(
        id="call_sign",
        title="Amateur Call Signs (Groups A–D & US Call Areas)",
        subtitle="Why US call signs use K, N, W, AA–AL and digits 0–9",
        explanation=(
            "International ITU treaties (starting in 1912 and 1927) assigned K, N, W, and AA–AL to "
            "the United States so every station’s country is recognizable on the air. Sequential "
            "formats map to license classes, though vanity rules let you keep or pick eligible calls."
        ),
        patterns=(r"\bGroup D\b", r"\bcall sign\b"),
        sources=(
            ("Wikipedia · Amateur radio call signs", "https://en.wikipedia.org/wiki/Amateur_radio_call_signs"),
            ("ARRL · Amateur Call Sign Systems", "https://www.arrl.org/amateur-call-sign-systems"),
        ),
        sections=("T1",),
        details=(
            "Group A (Extra): 1×2 (W1AW), 2×1 (AA1A), or 2×2 starting with AA–AL.",
            "Group B (Advanced): 2×2 starting with K, N, or W (e.g., KB1AA).",
            "Group C (General / Tech): 1×3 (e.g., K1ABC).",
            "Group D (Technician sequential): 2×3 (e.g., KF1XXX); digit 0–9 reflects the mailing district at issuance.",
        ),
    ),
    ContextNote(
        id="legacy_classes",
        title="Legacy Novice & Advanced Classes",
        subtitle="Why no new ones are issued since April 2000",
        explanation=(
            "On April 15, 2000, the FCC streamlined six U.S. amateur license classes down to three "
            "(Technician, General, and Amateur Extra), stopping new Novice and Advanced grants "
            "while grandfathering existing licensees so they can renew and keep their privileges."
        ),
        patterns=(r"\bNovice and Advanced\b",),
        sources=(
            ("Wikipedia · Amateur radio licensing in the United States", "https://en.wikipedia.org/wiki/Amateur_radio_licensing_in_the_United_States"),
        ),
        sections=("T1",),
    ),
    ContextNote(
        id="prohibited_countries",
        title="Prohibited Countries (ITU RR No. 25.1 / § 97.111)",
        subtitle="Which countries actually object today—and historically",
        explanation=(
            "Under 47 CFR § 97.111, U.S. amateurs may contact stations in any country except those "
            "whose government has formally notified the ITU that it objects. Today, zero countries "
            "have an active ITU objection filed against general U.S. amateur contacts."
        ),
        patterns=(
            r"\bProhibited countries\b",
            r"\bAvoid contacting countries\b",
            r"\bnotified the International Telecommunication Union\b",
        ),
        sources=(
            ("eCFR · 47 CFR § 97.111 (Authorized transmissions)", "https://www.ecfr.gov/current/title-47/section-97.111"),
            ("ARRL · International Operating & Third-Party Traffic", "https://www.arrl.org/third-party-operating-agreements"),
        ),
        sections=("T1",),
        details=(
            "Current ITU objection list: 0 countries (unlike the Cold War era, when nations such as Cambodia, Iraq, Libya, and Vietnam appeared on the FCC/ITU ban list).",
            "Domestic bans still exist: countries such as North Korea (P5) prohibit their own citizens from holding amateur licenses, so you won’t hear legal resident stations there.",
            "Do not confuse general contacts (open worldwide) with international third-party traffic (allowed only with countries holding a bilateral U.S. agreement).",
        ),
    ),
    ContextNote(
        id="itu",
        title="ITU — International Telecommunication Union",
        subtitle="Global radio treaty body founded in 1865",
        explanation=(
            "Originally founded in Paris in 1865 as the International Telegraph Union (one of the "
            "world’s oldest surviving intergovernmental organizations, now a UN agency), the ITU "
            "coordinates international spectrum allocations, call-sign prefix blocks, and global "
            "radio regulations so nations don’t jam one another."
        ),
        patterns=(r"\bInternational Telecommunication Union\b", r"\bITU\b"),
        sources=(
            ("ITU · About ITU & History", "https://www.itu.int/en/about/Pages/default.aspx"),
            ("Wikipedia · International Telecommunication Union", "https://en.wikipedia.org/wiki/International_Telecommunication_Union"),
        ),
        sections=("T1",),
    ),
    ContextNote(
        id="spacecraft_music",
        title="Manned Spacecraft Music Exception",
        subtitle="Why NASA wake-up songs needed an FCC carve-out",
        explanation=(
            "Since the Gemini and Apollo eras, NASA Mission Control has played wake-up music to "
            "crewed spacecraft. Because amateur clubs regularly retransmitted NASA Space Shuttle "
            "and ISS audio (SAREX / ARISS) for schools and listeners, Part 97 includes a narrow "
            "exception so incidental spaceflight music doesn’t violate the ban on music."
        ),
        patterns=(r"\bmanned[- ]spacecraft\b",),
        sources=(
            ("eCFR · 47 CFR § 97.113", "https://www.ecfr.gov/current/title-47/section-97.113"),
            ("Wikipedia · ARISS (Amateur Radio on the ISS)", "https://en.wikipedia.org/wiki/Amateur_Radio_on_the_International_Space_Station"),
        ),
        sections=("T1",),
    ),
    ContextNote(
        id="model_craft_telecommand",
        title="Model-Craft Telecommand (47 CFR § 97.215)",
        subtitle="Why RC planes/boats get a special no-ID exemption",
        explanation=(
            "Part 97 lets amateurs fly radio-controlled models on amateur frequencies without "
            "pausing control signals to send a call sign over the air—subject to strict low-power "
            "and labeling rules."
        ),
        patterns=(r"\bmodel[- ]craft\b", r"\bcontrol model craft\b"),
        sources=(
            ("eCFR · 47 CFR § 97.215 (Telecommand of model craft)", "https://www.ecfr.gov/current/title-47/section-97.215"),
        ),
        sections=("T1",),
        details=(
            "Maximum transmitter output power: 1 watt.",
            "No on-air station ID required, provided a label with your call sign, name, and address is attached to the transmitter.",
            "Control signals are explicitly exempt from the rule against obscured/encoded messages.",
        ),
    ),
    ContextNote(
        id="stroke_slant_slash",
        title="“Stroke,” “Slant,” or “Slash”",
        subtitle="Portable call-sign separator from Morse code",
        explanation=(
            "In Morse code, the fraction bar `/` is sent as the procedural sign DN (-..-.) to append "
            "portable or location indicators such as KL7CC/W3. When spoken on voice (phone), the "
            "FCC allows “stroke” (traditional British/Commonwealth usage), “slant,” or “slash.”"
        ),
        patterns=(r"“stroke,” “slant,” or “slash”", r"“stroke,” “slant,”"),
        sources=(
            ("eCFR · 47 CFR § 97.119", "https://www.ecfr.gov/current/title-47/section-97.119"),
        ),
        sections=("T1",),
    ),
    ContextNote(
        id="third_party_agreements",
        title="U.S. Third-Party Traffic Agreements (§ 97.115)",
        subtitle="Which countries allow unlicensed guests to talk across borders",
        explanation=(
            "Domestic third-party traffic is always allowed, but letting an unlicensed person talk "
            "to—or passing messages on behalf of someone to—a foreign amateur station requires an "
            "active bilateral third-party agreement with the United States."
        ),
        patterns=(r"\bthird-party agreement\b", r"\bthird-party traffic\b"),
        sources=(
            ("ARRL · Third-Party Operating Agreements", "https://www.arrl.org/third-party-operating-agreements"),
            ("eCFR · 47 CFR § 97.115 (Third party communications)", "https://www.ecfr.gov/current/title-47/section-97.115"),
        ),
        sections=("T1",),
        details=(
            "Includes ~48 nations/entities: Canada (VE/VA), Mexico (XE), most of Central & South America and the Caribbean, Australia (VK), Israel (4X/4Z), Philippines (DU), South Africa (ZS), Turkey (TA), UK special/territorial frameworks, plus ITU Geneva (4U1ITU) & VIC Vienna (4U1VIC).",
            "Notable omissions: Most continental European nations (e.g., Germany, France, Italy) and Japan do NOT have U.S. third-party agreements.",
            "ID rule: At the end of international third-party traffic, transmit both your call sign and the foreign station’s call sign.",
        ),
    ),
    ContextNote(
        id="club_stations",
        title="Club Station Licenses & Trustees",
        subtitle="How amateur radio clubs get their own call sign",
        explanation=(
            "A club with at least four members, a club name, bylaws/organization document, and a "
            "licensed trustee (Technician or higher) can obtain a free club station grant through "
            "a Club Station Call Sign Administrator (CSCSA)—the best-known club call is ARRL’s W1AW."
        ),
        patterns=(r"\bclub station license\b", r"\bClub stations\b"),
        sources=(
            ("eCFR · 47 CFR § 97.5 (Club stations)", "https://www.ecfr.gov/current/title-47/section-97.5"),
            ("ARRL · Club Station Call Signs", "https://www.arrl.org/club-call-signs"),
        ),
        sections=("T1",),
    ),
    ContextNote(
        id="races",
        title="RACES — Radio Amateur Civil Emergency Service",
        subtitle="Cold War civil defense service created in 1952",
        explanation=(
            "Established by the FCC in 1952 alongside U.S. civil defense agencies during the Cold "
            "War, RACES created a legal framework for pre-enrolled amateur operators to support "
            "government emergency management—even if regular amateur bands were temporarily "
            "restricted during a national emergency."
        ),
        patterns=(r"\bRACES\b",),
        sources=(
            ("eCFR · 47 CFR § 97.407 (RACES)", "https://www.ecfr.gov/current/title-47/section-97.407"),
            ("Wikipedia · Radio Amateur Civil Emergency Service", "https://en.wikipedia.org/wiki/Radio_Amateur_Civil_Emergency_Service"),
        ),
        sections=("T1", "T2"),
    ),
    ContextNote(
        id="ares",
        title="ARES — Amateur Radio Emergency Service",
        subtitle="Volunteer public-service network founded in 1935",
        explanation=(
            "Founded by the American Radio Relay League (ARRL) in 1935 (originally as the Amateur "
            "Radio Emergency Corps), ARES organizes licensed volunteers who register their gear "
            "and skills to support shelters, hospitals, and public-service events without requiring "
            "government civil-defense enrollment."
        ),
        patterns=(r"\bARES\b",),
        sources=(
            ("ARRL · Amateur Radio Emergency Service (ARES)", "https://www.arrl.org/ares"),
            ("Wikipedia · Amateur Radio Emergency Service", "https://en.wikipedia.org/wiki/Amateur_Radio_Emergency_Service"),
        ),
        sections=("T2",),
    ),

    # =========================================================================
    # T2: Operating Procedures
    # =========================================================================
    ContextNote(
        id="simplex",
        title="Simplex vs. Duplex",
        subtitle="One-channel direct radio terminology from telegraphy",
        explanation=(
            "Borrowed from 19th-century telegraphy, “simplex” means stations take turns transmitting "
            "and receiving on a single frequency, whereas “duplex” (used by repeaters) transmits "
            "and receives on two separate frequencies simultaneously."
        ),
        patterns=(r"\bsimplex\b",),
        sources=(
            ("Wikipedia · Simplex communication", "https://en.wikipedia.org/wiki/Simplex_communication"),
        ),
        sections=("T2",),
    ),
    ContextNote(
        id="repeater_offsets",
        title="Repeater Offset Polarity Rules (2 m & 70 cm)",
        subtitle="How to tell whether a repeater uses + or − offset",
        explanation=(
            "Most modern radios select standard offset direction automatically (“ARS”), following "
            "the ARRL/regional band plan so repeater inputs and outputs stay neatly grouped."
        ),
        patterns=(r"\brepeater offset\b", r"\b±600 kHz\b"),
        sources=(
            ("ARRL · Band Plan (2m & 70cm)", "https://www.arrl.org/band-plan"),
        ),
        sections=("T2",),
        details=(
            "2 meters (±600 kHz): 145.1–145.5 MHz and 146.61–146.99 MHz usually use −600 kHz; 147.00–147.39 MHz usually use +600 kHz.",
            "70 centimeters (±5 MHz): 440–445 MHz usually use +5 MHz; 445–450 MHz usually use −5 MHz (varies slightly by region).",
        ),
    ),
    ContextNote(
        id="band_plan",
        title="2-Meter Band Plan Snapshot",
        subtitle="How the voluntary gentlemen’s agreement divides 144–148 MHz",
        explanation=(
            "While the FCC allows most modes across 144.1–148 MHz, operators follow the voluntary "
            "ARRL band plan so weak-signal CW/SSB, satellites, APRS, simplex, and FM repeaters "
            "never step on one another."
        ),
        patterns=(r"\bband plan\b",),
        sources=(
            ("ARRL · Band Plan", "https://www.arrl.org/band-plan"),
        ),
        sections=("T2",),
        details=(
            "144.00–144.10 MHz: CW only (FCC rule) · 144.200 MHz: Weak-signal USB calling.",
            "144.390 MHz: North American APRS packet channel · 145.80–146.00 MHz: Amateur satellites.",
            "146.520 MHz: National FM simplex calling · 145.1–145.5 & 146.6–147.9 MHz: FM repeaters.",
        ),
    ),
    ContextNote(
        id="cq",
        title="CQ — Calling Any Station",
        subtitle="From 19th-century telegraphy and French “sécurité”",
        explanation=(
            "Long before wireless radio, European and British landline telegraphers sent CQ to mean "
            "“all stations,” linked to the French sécurité (an alert to everyone on the line). "
            "Marconi operators carried CQ to sea—even adding D for distress in CQD (1904) before "
            "SOS replaced it. English speakers later adopted “seek you” as a handy memory aid."
        ),
        patterns=(r"\bCQ\b",),
        sources=(
            ("Wikipedia · CQ (call)", "https://en.wikipedia.org/wiki/CQ_(call)"),
            ("Wikipedia · CQD", "https://en.wikipedia.org/wiki/CQD"),
        ),
        sections=("T2",),
    ),
    ContextNote(
        id="q_signals",
        title="Q-Signals (QRM, QSY & Everyday On-Air Codes)",
        subtitle="1909 British maritime shorthand standardized in 1912",
        explanation=(
            "Created around 1909 by the British Postmaster General and adopted internationally at the "
            "1912 London International Radiotelegraph Convention, three-letter Q-codes let ships "
            "speaking different languages exchange urgent operational messages rapidly in Morse code."
        ),
        patterns=(r"\bQ-signals\b", r"\bQRM\b", r"\bQSY\b"),
        sources=(
            ("Wikipedia · Q code", "https://en.wikipedia.org/wiki/Q_code"),
        ),
        sections=("T2",),
        details=(
            "QRM: Interference from other stations · QRN: Natural static/atmospheric noise.",
            "QSY: Change frequency · QTH: Station location · QSO: Two-way contact.",
            "QSL: I confirm/acknowledge · QSB: Signal fading · QRT: Stopping transmission · QRP: Low power (≤5 W CW / ≤10 W SSB).",
        ),
    ),
    ContextNote(
        id="squelch",
        title="Squelch",
        subtitle="Silencing harsh FM static between transmissions",
        explanation=(
            "FM receivers amplify open-channel noise loudly when no carrier is present. Starting in "
            "the 1930s, engineers added carrier-operated muting circuits to “squelch” (suppress) "
            "that rushing static automatically until a real signal rises above the threshold."
        ),
        patterns=(r"\bsquelch\b",),
        sources=(
            ("Wikipedia · Squelch", "https://en.wikipedia.org/wiki/Squelch"),
        ),
        sections=("T2", "T4"),
    ),
    ContextNote(
        id="ctcss",
        title="CTCSS — Continuous Tone-Coded Squelch System",
        subtitle="Pioneered by Motorola as “Private Line” (PL) in the 1950s",
        explanation=(
            "Developed in the 1950s and popularized by Motorola under the trademark “Private Line” "
            "(PL), CTCSS rides a low sub-audible tone underneath your voice so neighboring "
            "repeaters sharing a frequency don’t key each other up."
        ),
        patterns=(r"\bCTCSS\b",),
        sources=(
            ("Wikipedia · Continuous Tone-Coded Squelch System", "https://en.wikipedia.org/wiki/Continuous_Tone-Coded_Squelch_System"),
        ),
        sections=("T2",),
        details=(
            "Standard EIA tones span 67.0 Hz to 254.1 Hz (common examples: 67.0, 88.5, 100.0, 123.0, 141.3, 156.7 Hz).",
            "Receiver audio high-pass filters roll off below ~300 Hz, keeping the access tone inaudible in your speaker.",
        ),
    ),
    ContextNote(
        id="dtmf",
        title="DTMF — Dual-Tone Multi-Frequency",
        subtitle="Bell Labs’ 1963 “Touch-Tone” signaling",
        explanation=(
            "Introduced by Bell Laboratories in 1963 to replace slow rotary telephone dialing, DTMF "
            "sends two carefully chosen, non-harmonically related audio tones at once for each key. "
            "Because human speech rarely mimics those exact frequency pairs, repeaters and IRLP "
            "nodes can reliably decode keypad commands over noisy radio links."
        ),
        patterns=(r"\bDTMF\b",),
        sources=(
            ("Wikipedia · DTMF", "https://en.wikipedia.org/wiki/DTMF"),
        ),
        sections=("T2", "T8"),
    ),
    ContextNote(
        id="dmr_color_code",
        title="DMR “Color Code” & Talkgroups",
        subtitle="Why a digital repeater access ID is called a color",
        explanation=(
            "DMR uses a number from 0 to 15 to separate overlapping digital repeaters on the same "
            "frequency—analogous to CTCSS on analog FM. Radio planners borrowed “color code” from "
            "map coloring and commercial land-mobile systems (like P25): adjacent coverage areas "
            "get different “colors” so transmissions don’t collide."
        ),
        patterns=(r"\bcolor code\b",),
        sources=(
            ("Wikipedia · Digital mobile radio", "https://en.wikipedia.org/wiki/Digital_mobile_radio"),
        ),
        sections=("T2", "T4"),
    ),
    ContextNote(
        id="linked_repeaters",
        title="Linked Repeater Networks in Practice",
        subtitle="How local handhelds talk across entire states or continents",
        explanation=(
            "Repeaters can be linked over hilltop RF microwave/UHF links or internet VoIP backbones "
            "so a 5-watt handheld reaches hundreds of miles."
        ),
        patterns=(r"\blinked repeater network\b",),
        sources=(
            ("Wikipedia · Amateur radio repeater", "https://en.wikipedia.org/wiki/Amateur_radio_repeater"),
        ),
        sections=("T2",),
        details=(
            "Examples: AllStarLink (Asterisk VoIP), BrandMeister (global DMR), and regional mountain-top RF systems like the WIN System or Cactus Intertie.",
            "Etiquette tip: Pause 1–2 seconds after keying up and between overs so linked transmitters and VoIP buffers don’t clip your first words.",
        ),
    ),
    ContextNote(
        id="directed_net",
        title="Directed Nets & Check-In Etiquette",
        subtitle="What a real net check-in sounds like",
        explanation=(
            "During busy nets, crisp, predictable check-ins let the Net Control Station (NCS) log "
            "dozens of operators quickly without doubles."
        ),
        patterns=(r"\bdirected net\b", r"\bNet Control Station\b"),
        sources=(
            ("ARRL · Public Service & Net Operations", "https://www.arrl.org/public-service"),
        ),
        sections=("T2",),
        details=(
            "Typical check-in: “This is W1AW—Whiskey One Alfa Whiskey—Emma in Columbus, no traffic.”",
            "Only interrupt uninvited by saying “Priority” or “Emergency” for urgent life/property traffic.",
        ),
    ),
    ContextNote(
        id="radiogram_traffic",
        title="Traffic, Preamble, and Check",
        subtitle="Western Union telegraph roots & ARRL’s “Relay” heritage",
        explanation=(
            "In 1914, Hiram Percy Maxim founded the American Radio Relay League to relay formal "
            "messages (“traffic”) across the country hop by hop. Formats like the preamble and "
            "word-count “check” came straight from Western Union and railway telegrams—where "
            "messages were billed per word and every missing word had to be caught immediately."
        ),
        patterns=(r"\bpreamble\b", r"\bradiograms\b"),
        sources=(
            ("Wikipedia · ARRL Radiogram", "https://en.wikipedia.org/wiki/ARRL_Radiogram"),
            ("ARRL · National Traffic System", "https://www.arrl.org/nts"),
        ),
        sections=("T2",),
    ),
    ContextNote(
        id="winlink",
        title="Winlink Radio Email",
        subtitle="From 1980s maritime HF links to disaster email",
        explanation=(
            "Winlink evolved from Victor Poor’s (W5SMM) early-1980s Aplink HF messaging software "
            "(used on ships and during the 1990 Gulf War) into Winlink 2000, bridging HF/VHF radio "
            "links to standard internet email so sailors and emergency responders can send messages "
            "when cell towers and ISPs fail."
        ),
        patterns=(r"\bWinlink\b",),
        sources=(
            ("Wikipedia · Winlink", "https://en.wikipedia.org/wiki/Winlink"),
        ),
        sections=("T2",),
    ),
    ContextNote(
        id="emergency_latitude",
        title="FCC Emergency Distress Rules (§ 97.403 & § 97.405)",
        subtitle="Exact legal scope of out-of-band emergency transmissions",
        explanation=(
            "47 CFR § 97.403 affirms that no Part 97 rule prevents a station from using any means "
            "of radiocommunication at its disposal to provide essential communication needs in "
            "connection with the immediate safety of human life and immediate protection of property "
            "when normal communication systems are unavailable."
        ),
        patterns=(r"\bimmediate safety of human life or protection of property\b",),
        sources=(
            ("eCFR · 47 CFR § 97.403 (Safety of life and protection of property)", "https://www.ecfr.gov/current/title-47/section-97.403"),
            ("eCFR · 47 CFR § 97.405 (Station in distress)", "https://www.ecfr.gov/current/title-47/section-97.405"),
        ),
        sections=("T2",),
    ),

    # =========================================================================
    # T3: Radio Wave Propagation
    # =========================================================================
    ContextNote(
        id="picket_fencing",
        title="Picket Fencing",
        subtitle="Driving through multipath peaks and nulls",
        explanation=(
            "As a vehicle moves through a city, direct and building-reflected VHF/UHF waves "
            "alternately add and cancel every half-wavelength (~1 meter on 2 m). Driving across "
            "those rapid fades creates a rhythmic flutter—sounding like dragging a stick along a "
            "picket fence."
        ),
        patterns=(r"\bpicket fencing\b",),
        sources=(
            ("Wikipedia · Multipath propagation", "https://en.wikipedia.org/wiki/Multipath_propagation"),
        ),
        sections=("T3",),
    ),
    ContextNote(
        id="elliptical_polarization",
        title="Elliptical Polarization & Faraday Rotation",
        subtitle="Why the ionosphere scrambles vertical vs. horizontal waves",
        explanation=(
            "When an HF wave enters the ionized upper atmosphere in the presence of Earth’s "
            "magnetic field, it splits into two counter-rotating components traveling at slightly "
            "different speeds (Faraday rotation). By the time it returns to Earth, its electric "
            "field rotates continuously—so vertical and horizontal antennas work equally well."
        ),
        patterns=(r"\belliptically polarized\b",),
        sources=(
            ("Wikipedia · Faraday effect", "https://en.wikipedia.org/wiki/Faraday_effect"),
        ),
        sections=("T3",),
    ),
    ContextNote(
        id="ionosphere_layers",
        title="Ionosphere & the D, E, F Regions",
        subtitle="Why the layers start at D instead of A",
        explanation=(
            "In 1924, British physicist Sir Edward Appleton (1947 Nobel Prize) proved the existence "
            "of the upper-atmosphere reflecting layer. In his wave diagrams, he labeled the "
            "reflected wave’s electric vector E—then used F for a higher layer he discovered and D "
            "for a lower layer, leaving A, B, and C unused in case lower layers ever turned up."
        ),
        patterns=(r"\bionosphere\b", r"\bF region\b"),
        sources=(
            ("Nobel Prize · Sir Edward Appleton", "https://www.nobelprize.org/prizes/physics/1947/appleton/facts/"),
            ("Wikipedia · Ionosphere", "https://en.wikipedia.org/wiki/Ionosphere"),
        ),
        sections=("T3",),
        details=(
            "D region (~60–90 km): Daytime only; absorbs lower HF bands (80 m / 160 m) until sunset.",
            "E region (~90–150 km): Daytime refraction + intense seasonal Sporadic E patches.",
            "F region (~150–400 km): Splits into F1/F2 by day, merges at night—main worldwide HF mirror.",
        ),
    ),
    ContextNote(
        id="hf_vhf_uhf",
        title="HF, VHF, and UHF",
        subtitle="ITU decade bands named in the 1920s–1930s",
        explanation=(
            "The ITU divided radio spectrum into neat factor-of-ten decades: HF (3–30 MHz), VHF "
            "(30–300 MHz), and UHF (300–3000 MHz). In the 1920s—when commercial broadcasting lived "
            "below 2 MHz—30 MHz genuinely seemed “Very High” and 300 MHz “Ultra High,” and the "
            "historic names remained standard even as technology pushed into gigahertz."
        ),
        patterns=(r"\bHF \(High Frequency\)\b", r"\bVHF\b"),
        sources=(
            ("Wikipedia · Radio spectrum (ITU bands)", "https://en.wikipedia.org/wiki/Radio_spectrum#ITU"),
        ),
        sections=("T3",),
    ),
    ContextNote(
        id="radio_horizon",
        title="Radio Horizon vs. Visual Horizon Math",
        subtitle="The 4/3 effective Earth radius approximation",
        explanation=(
            "Because air density drops with altitude, the troposphere bends VHF/UHF radio waves "
            "gently downward—extending the radio horizon roughly 15% farther than your eyes can see."
        ),
        patterns=(r"\bradio horizon\b",),
        sources=(
            ("Wikipedia · Horizon (Radio horizon)", "https://en.wikipedia.org/wiki/Horizon#Radio_horizon"),
        ),
        sections=("T3",),
        details=(
            "Visual horizon: d ≈ 1.23 × √(height in feet) miles.",
            "Radio horizon (4/3 Earth model): d ≈ 1.41 × √(height in feet) miles.",
            "Example: A repeater antenna at 400 ft sees ~28 miles to the radio horizon—add your own antenna height’s horizon for total range.",
        ),
    ),
    ContextNote(
        id="tropo_ducting",
        title="Tropospheric Ducting in Practice",
        subtitle="Coastal inversions carrying 2 m signals across oceans",
        explanation=(
            "When warm, dry air traps cooler, moister air beneath it (a temperature inversion), the "
            "sharp refractive boundary acts like a giant fiber-optic pipe for VHF and UHF waves."
        ),
        patterns=(r"\btropospheric ducting\b",),
        sources=(
            ("Wikipedia · Tropospheric propagation", "https://en.wikipedia.org/wiki/Tropospheric_propagation"),
        ),
        sections=("T3",),
        details=(
            "Typical inland openings span 150–400 miles along high-pressure weather fronts.",
            "Famous maritime ducts over the Pacific periodically carry 2-meter signals over 2,500 miles between California and Hawaii.",
        ),
    ),
    ContextNote(
        id="sporadic_e",
        title="Sporadic E Propagation",
        subtitle="Thin clouds of wind-compressed meteoric ions",
        explanation=(
            "Unlike steady solar ionization, Sporadic E consists of dense, patchy clouds in the E "
            "region (~100 km altitude), primarily formed when upper-atmosphere wind shears squeeze "
            "long-lived metallic ions left behind by vaporized meteors into thin mirrors capable of "
            "bouncing 10 m, 6 m, and even 2 m signals over 1,000 miles."
        ),
        patterns=(r"\bSporadic E\b",),
        sources=(
            ("Wikipedia · Sporadic E propagation", "https://en.wikipedia.org/wiki/Sporadic_E_propagation"),
        ),
        sections=("T3",),
    ),
    ContextNote(
        id="meteor_scatter",
        title="Meteor Scatter in Practice",
        subtitle="Bouncing 6-meter bursts off burning space dust",
        explanation=(
            "Millions of sand-grain meteors vaporize daily ~100 km up, leaving brief ionized plasma "
            "trails lasting a fraction of a second to several seconds."
        ),
        patterns=(r"\bmeteor scatter\b",),
        sources=(
            ("Wikipedia · Meteor burst communications", "https://en.wikipedia.org/wiki/Meteor_burst_communications"),
        ),
        sections=("T3",),
        details=(
            "Today’s go-to mode is MSK144 (inside WSJT-X) on 50.260 MHz (6 m), completing full contacts in 15-second pings.",
            "Works every morning around dawn (when Earth’s leading side sweeps up sporadic meteors) and surges during showers like the Perseids (Aug) and Geminids (Dec).",
        ),
    ),
    ContextNote(
        id="aurora_backscatter",
        title="Auroral Backscatter Mechanics",
        subtitle="Why aurora sounds raspy—and where to aim your beam",
        explanation=(
            "During geomagnetic storms, curtains of shimmering ionized particles form around the "
            "auroral oval. Because those curtains move rapidly in turbulent electric fields, "
            "reflected VHF waves suffer heavy multi-directional Doppler spreading—turning clean "
            "CW/SSB tones into a ghostly, raspy whisper."
        ),
        patterns=(r"\bauroral backscatter\b",),
        sources=(
            ("Wikipedia · Radio propagation (Auroral)", "https://en.wikipedia.org/wiki/Radio_propagation"),
            ("NOAA · Aurora 30-Minute Forecast", "https://www.swpc.noaa.gov/products/aurora-30-minute-forecast"),
        ),
        sections=("T3",),
        details=(
            "Operating tip: In the Northern Hemisphere, BOTH stations aim their directional antennas north toward the auroral curtain—not directly at each other!",
        ),
    ),
    ContextNote(
        id="knife_edge",
        title="Knife-Edge Diffraction",
        subtitle="Optical diffraction applied to mountain ridges",
        explanation=(
            "Named after Fresnel’s classic optics experiment showing light bending slightly around "
            "a sharp razor (“knife”) edge, the same wave physics allows VHF/UHF radio waves to bend "
            "down into the shadow zone behind a sharp ridge or tall building."
        ),
        patterns=(r"\bknife-edge diffraction\b",),
        sources=(
            ("Wikipedia · Knife-edge effect", "https://en.wikipedia.org/wiki/Knife-edge_effect"),
        ),
        sections=("T3",),
    ),
    ContextNote(
        id="sunspot_cycle",
        title="The 11-Year Sunspot Cycle",
        subtitle="Discovered by Heinrich Schwabe in 1843",
        explanation=(
            "German amateur astronomer Heinrich Schwabe tracked sunspots daily for 17 years before "
            "reporting their ~11-year cycle in 1843. Active sunspot regions emit intense extreme "
            "ultraviolet radiation that charges Earth’s F region, unlocking worldwide propagation "
            "on 10 meters and 6 meters near solar maximum."
        ),
        patterns=(r"\bsunspot cycle\b", r"\bsunspot activity\b"),
        sources=(
            ("NOAA · Solar Cycle Progression", "https://www.swpc.noaa.gov/products/solar-cycle-progression"),
            ("Wikipedia · Solar cycle", "https://en.wikipedia.org/wiki/Solar_cycle"),
        ),
        sections=("T3",),
    ),

    # =========================================================================
    # T4: Station Setup & Controls
    # =========================================================================
    ContextNote(
        id="voltage_13_8",
        title="Why 13.8 Volts for “12-Volt” Radios?",
        subtitle="Designed around a running car’s alternator",
        explanation=(
            "A 6-cell automotive lead-acid battery rests around 12.6 V, but while a vehicle engine "
            "is running its alternator regulates the electrical bus near 13.8 V (~2.3 V per cell) "
            "to keep the battery charged. Mobile transceivers—and matching bench power supplies—are "
            "therefore engineered around 13.8 V DC."
        ),
        patterns=(r"\b13\.8 volts\b", r"\b13\.8 V\b"),
        sources=(
            ("Wikipedia · Automotive battery", "https://en.wikipedia.org/wiki/Automotive_battery"),
        ),
        sections=("T4",),
    ),
    ContextNote(
        id="dc_wire_gauge",
        title="Mobile DC Wire Gauge & Dual Fusing",
        subtitle="Practical sizing to keep voltage drop under 0.5 V",
        explanation=(
            "At 12–20 A transmit draw, thin wire wastes precious voltage as heat (ΔV = I × R), "
            "causing mobile radios to reboot or distort whenever you key the mic."
        ),
        patterns=(r"\bheavy-gauge wires\b",),
        sources=(
            ("Wikipedia · American wire gauge", "https://en.wikipedia.org/wiki/American_wire_gauge"),
        ),
        sections=("T4",),
        details=(
            "Typical mobile 50 W rig (~12 A): use 10–12 AWG copper wire for a 10–15 ft run.",
            "Vehicle safety: fuse BOTH the positive lead (right at the battery post) and the negative lead (near the chassis ground point) to protect against ground-strap faults.",
        ),
    ),
    ContextNote(
        id="skin_effect_strap",
        title="Why Flat Copper Strap Beats Round Wire (Skin Effect)",
        subtitle="RF travels only on the outermost micrometers of a conductor",
        explanation=(
            "At radio frequencies, opposing eddy currents force current to crowd near the outer "
            "surface of a conductor—the “skin effect.” Wide, flat copper strap maximizes surface "
            "area and minimizes RF inductance far better than round wire or tarnished coax braid."
        ),
        patterns=(r"\bflat copper strap\b",),
        sources=(
            ("Wikipedia · Skin effect", "https://en.wikipedia.org/wiki/Skin_effect"),
        ),
        sections=("T4",),
        details=(
            "Skin depth in copper: ~8.5 mm at 60 Hz AC, ~18 µm at 14 MHz (20 m), and only ~5.5 µm at 146 MHz (2 m)!",
        ),
    ),
    ContextNote(
        id="electronic_keyer",
        title="Electronic Keyers & Iambic Paddles",
        subtitle="How modern operators send crisp high-speed Morse",
        explanation=(
            "Unlike a classic straight key where your wrist times every dot and dash, an electronic "
            "keyer pairs with a dual-lever paddle to generate exact 1:3 dit-to-dah ratios."
        ),
        patterns=(r"\belectronic keyer\b",),
        sources=(
            ("Wikipedia · Telegraph key", "https://en.wikipedia.org/wiki/Telegraph_key"),
        ),
        sections=("T4",),
        details=(
            "Tap the left lever for a stream of dits, the right lever for dahs, or squeeze both (“iambic” keying) to alternate dit-dah automatically.",
        ),
    ),
    ContextNote(
        id="digital_hotspot",
        title="Digital Mode Hotspots in Practice",
        subtitle="A personal 10 mW gateway to worldwide digital voice networks",
        explanation=(
            "If you live out of range of a DMR, D-STAR, or System Fusion repeater, a pocket-sized "
            "digital hotspot bridges your handheld over Wi-Fi to global reflectors and talkgroups."
        ),
        patterns=(r"\bdigital hotspot\b", r"\bDigital mode hotspot\b"),
        sources=(
            ("Wikipedia · Digital mobile radio", "https://en.wikipedia.org/wiki/Digital_mobile_radio"),
        ),
        sections=("T4",),
        details=(
            "Typical build: a Raspberry Pi Zero + MMDVM RF board running open-source Pi-Star or WPSD software (~10 mW UHF output covering your house or car).",
        ),
    ),
    ContextNote(
        id="vfo",
        title="VFO — Variable Frequency Oscillator",
        subtitle="Breaking free from single-frequency quartz crystals",
        explanation=(
            "Many early amateur transmitters were crystal-controlled—locked to one exact frequency "
            "per quartz crystal plugged into the front panel. A Variable Frequency Oscillator let "
            "operators smoothly dial across an entire band with a single tuning knob."
        ),
        patterns=(r"\bVariable Frequency Oscillator\b", r"\bVFO\b"),
        sources=(
            ("Wikipedia · Variable-frequency oscillator", "https://en.wikipedia.org/wiki/Variable-frequency_oscillator"),
        ),
        sections=("T4", "T7"),
    ),
    ContextNote(
        id="rit_clarifier",
        title="RIT / Clarifier",
        subtitle="Receiver Incremental Tuning for off-frequency replies",
        explanation=(
            "Early analog transceivers and crystal-controlled rigs often differed by a few hundred "
            "hertz between stations, making SSB voices sound pitched up or down. RIT (also called a "
            "“Clarifier” on some rigs) shifts only your receive frequency so you can tune in a "
            "reply cleanly without chasing each other up the band."
        ),
        patterns=(r"\bRIT\b",),
        sources=(
            ("Wikipedia · Receiver incremental tuning", "https://en.wikipedia.org/wiki/Receiver_incremental_tuning"),
        ),
        sections=("T4",),
    ),
    ContextNote(
        id="filter_bandwidths",
        title="Typical Receiver Filter Widths by Mode",
        subtitle="Matching filter passband to the signal you want",
        explanation=(
            "Halving a receiver’s noise bandwidth cuts background noise power by 3 dB—so operators "
            "tighten the IF/DSP filter to match the mode without slicing off needed sidebands."
        ),
        patterns=(r"\b2400 Hz\b",),
        sources=(
            ("Wikipedia · Passband", "https://en.wikipedia.org/wiki/Passband"),
        ),
        sections=("T4",),
        details=(
            "CW (Morse): 250 – 500 Hz (down to 50–100 Hz in crowded contests).",
            "SSB voice: 2.4 – 2.8 kHz (2400 Hz is the classic SNR sweet spot).",
            "AM broadcast voice: ~6 kHz · VHF/UHF FM repeater voice: 12 – 15 kHz.",
        ),
    ),
    ContextNote(
        id="code_plug",
        title="Code Plug (DMR)",
        subtitle="From physical Motorola PROM plugs to software files",
        explanation=(
            "Before software-programmable radios, Motorola commercial two-way radios used literal "
            "removable jumper plugs—and in the 1970s–80s, removable PROM/EEPROM memory chips—that "
            "technicians physically plugged in to set frequencies and tones. When Motorola moved "
            "to computer programming software (and later MOTOTRBO DMR), the configuration file kept "
            "the name “code plug.”"
        ),
        patterns=(r"\bcode plug\b",),
        sources=(
            ("Wikipedia · Digital mobile radio", "https://en.wikipedia.org/wiki/Digital_mobile_radio"),
        ),
        sections=("T4",),
    ),
    ContextNote(
        id="dstar",
        title="D-STAR",
        subtitle="Open digital voice protocol created by JARL",
        explanation=(
            "Digital Smart Technologies for Amateur Radio (D-STAR) was developed between 1999 and "
            "2001 by the Japan Amateur Radio League (JARL) as an open amateur digital voice and "
            "data standard, later popularized worldwide in Icom transceivers."
        ),
        patterns=(r"\bD-STAR\b",),
        sources=(
            ("Wikipedia · D-STAR", "https://en.wikipedia.org/wiki/D-STAR"),
        ),
        sections=("T4",),
    ),

    # =========================================================================
    # T5: Electrical Principles
    # =========================================================================
    ContextNote(
        id="si_units_t5a",
        title="Volts, Amperes, Watts, and Hertz",
        subtitle="Named after the pioneers of electricity and radio",
        explanation=(
            "Core electrical units honor their discoverers: Alessandro Volta (first electric "
            "battery, 1800), André-Marie Ampère (electrodynamics), James Watt (mechanical power), "
            "and Heinrich Hertz (first to generate and detect radio waves in 1887–1888—until 1960, "
            "frequency was simply called “cycles per second,” cps)."
        ),
        patterns=(r"\bhertz\b",),
        sources=(
            ("NIST · SI Units", "https://www.nist.gov/pml/owm/metric-si/si-units"),
            ("Wikipedia · Heinrich Hertz", "https://en.wikipedia.org/wiki/Heinrich_Hertz"),
        ),
        sections=("T5",),
    ),
    ContextNote(
        id="conductors_ranking",
        title="Real-World Metal Conductivity (Why Gold Connectors?)",
        subtitle="Silver beats copper, and copper beats gold",
        explanation=(
            "Silver has the highest electrical conductivity of any metal, closely followed by "
            "copper, then gold, then aluminum. RF connectors are often gold-plated not because "
            "gold conducts better than copper, but because gold never forms an insulating oxide "
            "layer in humid air."
        ),
        patterns=(r"\bfree electrons\b",),
        sources=(
            ("Wikipedia · Electrical resistivity and conductivity", "https://en.wikipedia.org/wiki/Electrical_resistivity_and_conductivity"),
        ),
        sections=("T5",),
        details=(
            "Relative conductivity (IACS): Silver ~106% · Copper 100% · Gold ~70% · Aluminum ~61%.",
        ),
    ),
    ContextNote(
        id="ham_metric_anchors",
        title="Everyday Ham-Radio Scale Anchors",
        subtitle="Putting pico, micro, milli, and mega into perspective",
        explanation=(
            "Seeing where each SI prefix shows up inside a real transceiver makes conversions "
            "second nature."
        ),
        patterns=(r"\bmicrovolt\b", r"\bpico \(p\)\b"),
        sources=(
            ("NIST · Metric (SI) Prefixes", "https://www.nist.gov/pml/owm/metric-si-prefixes"),
        ),
        sections=("T5",),
        details=(
            "pF (picofarads): VHF/UHF tuning capacitors (e.g., 10–100 pF).",
            "µV (microvolts): Standard HF S9 receiver signal = 50 µV into 50 Ω.",
            "mW (milliwatts): Digital hotspots (~10 mW) and ultra-QRP beacons.",
            "MHz / GHz: HF (3–30 MHz), VHF (30–300 MHz), UHF/microwave (0.3–10+ GHz).",
        ),
    ),
    ContextNote(
        id="decibel",
        title="Decibel (dB) — History & Power Cheat Sheet",
        subtitle="Bell Labs’ 1924 logarithmic unit honoring Alexander Graham Bell",
        explanation=(
            "Before 1924, telephone engineers measured wire loss in “Miles of Standard Cable” "
            "(MSC). Bell Telephone Laboratories replaced it with a base-10 logarithmic Transmission "
            "Unit so chained gains and losses could be added instead of multiplied, renaming it in "
            "1928 to the bel—and its tenth, the decibel (dB)—in honor of Alexander Graham Bell."
        ),
        patterns=(r"\bdecibels?\b",),
        sources=(
            ("Wikipedia · Decibel (History)", "https://en.wikipedia.org/wiki/Decibel#History"),
        ),
        sections=("T5",),
        details=(
            "+3 dB ≈ ×2 power · +6 dB ≈ ×4 · +10 dB = ×10 · +20 dB = ×100 · +30 dB = ×1,000.",
            "−3 dB ≈ ÷2 (half power) · −6 dB ≈ ÷4 (quarter power) · −10 dB = ÷10.",
            "On an S-meter, 1 S-unit is conventionally 6 dB (a 4× change in received power).",
        ),
    ),
    ContextNote(
        id="farad_henry",
        title="Farads and Henries",
        subtitle="Honoring Michael Faraday and Joseph Henry",
        explanation=(
            "Capacitance is measured in farads after British experimentalist Michael Faraday (who "
            "discovered electromagnetic induction in 1831), while inductance is measured in henries "
            "after American physicist Joseph Henry (who independently discovered self-inductance "
            "and became the first Secretary of the Smithsonian Institution)."
        ),
        patterns=(r"\bfarads?\b", r"\bhenries\b"),
        sources=(
            ("Wikipedia · Michael Faraday", "https://en.wikipedia.org/wiki/Michael_Faraday"),
            ("Wikipedia · Joseph Henry", "https://en.wikipedia.org/wiki/Joseph_Henry"),
        ),
        sections=("T5",),
    ),
    ContextNote(
        id="impedance",
        title="Impedance",
        subtitle="Coined by Oliver Heaviside in 1886",
        explanation=(
            "Self-taught British engineer and physicist Oliver Heaviside coined “impedance” in 1886 "
            "(along with “inductance” and “conductance”) while solving how AC and telegraph pulses "
            "travel down long cables. He also independently predicted the reflecting ionospheric "
            "layer (the Kennelly–Heaviside layer)."
        ),
        patterns=(r"\bimpedance\b",),
        sources=(
            ("Wikipedia · Oliver Heaviside", "https://en.wikipedia.org/wiki/Oliver_Heaviside"),
            ("Wikipedia · Electrical impedance", "https://en.wikipedia.org/wiki/Electrical_impedance"),
        ),
        sections=("T5",),
    ),
    ContextNote(
        id="ohms_law_symbols",
        title="Why E for Voltage and I for Current?",
        subtitle="Electromotive force, “intensité,” and Georg Ohm (1827)",
        explanation=(
            "Georg Simon Ohm published the relationship between voltage, current, and resistance in "
            "1827. Classic radio formulas use E for Electromotive Force (the voltage “push”) and I "
            "from the French intensité du courant (“current intensity”), adopted from André-Marie "
            "Ampère’s foundational papers."
        ),
        patterns=(r"\bOhm['’]s [Ll]aw\b", r"\belectromotive force\b"),
        sources=(
            ("Wikipedia · Ohm's law", "https://en.wikipedia.org/wiki/Ohm%27s_law"),
            ("Wikipedia · Electric current (Symbol)", "https://en.wikipedia.org/wiki/Electric_current#Symbol"),
        ),
        sections=("T5",),
    ),
    ContextNote(
        id="series_parallel_intuition",
        title="Series vs. Parallel in Practical Gear",
        subtitle="How batteries and resistors behave in both arrangements",
        explanation=(
            "Thinking about batteries makes series vs. parallel unforgettable: stacking cells "
            "end-to-end adds voltages, while wiring them side-by-side adds current capacity."
        ),
        patterns=(r"\bSeries circuits?\b", r"\bParallel circuits?\b"),
        sources=(
            ("Wikipedia · Series and parallel circuits", "https://en.wikipedia.org/wiki/Series_and_parallel_circuits"),
        ),
        sections=("T5",),
        details=(
            "Two 12 V 10 Ah batteries in series → 24 V at 10 Ah (same current, voltages add).",
            "Two 12 V 10 Ah batteries in parallel → 12 V at 20 Ah (same voltage, currents add).",
            "Resistors: R_series = R1 + R2 (always larger); two equal resistors in parallel = half the resistance.",
        ),
    ),

    # =========================================================================
    # T6: Electronic Components
    # =========================================================================
    ContextNote(
        id="potentiometer",
        title="Potentiometer",
        subtitle="Originally a 19th-century “potential-meter”",
        explanation=(
            "Literally a “potential-meter,” the potentiometer began as a precision laboratory "
            "voltage divider (developed by Johann Poggendorff in 1841) used to measure unknown "
            "voltages without drawing current. Compact rotary versions later became the classic "
            "radio volume control."
        ),
        patterns=(r"\bpotentiometer\b",),
        sources=(
            ("Wikipedia · Potentiometer", "https://en.wikipedia.org/wiki/Potentiometer"),
        ),
        sections=("T6",),
    ),
    ContextNote(
        id="battery_chemistries",
        title="Battery Chemistries Compared for Field Radio",
        subtitle="Nominal cell voltages & why hams love LiFePO4",
        explanation=(
            "Each battery chemistry has a distinct nominal cell voltage and discharge curve that "
            "determines how well it powers a 13.8 V transceiver in the field."
        ),
        patterns=(r"\bNiMH\b", r"\bRechargeable chemistries\b"),
        sources=(
            ("Wikipedia · Rechargeable battery", "https://en.wikipedia.org/wiki/Rechargeable_battery"),
            ("Wikipedia · Lithium iron phosphate battery", "https://en.wikipedia.org/wiki/Lithium_iron_phosphate_battery"),
        ),
        sections=("T6",),
        details=(
            "LiFePO4 (3.2 V/cell): 4 cells = 12.8–13.3 V flat discharge, lightweight & safe—the top choice for portable (POTA/SOTA) radio.",
            "Lead-acid / AGM (2.0 V/cell): 6 cells = 12.6 V, inexpensive & rugged, but heavy.",
            "Li-ion (3.6–3.7 V/cell): High energy density in handheld packs · NiMH (1.2 V/cell): Safe AA/AAA rechargeables.",
            "Carbon-zinc (1.5 V/cell): Cheap primary (single-use) cell; never recharge.",
        ),
    ),
    ContextNote(
        id="anode_cathode",
        title="Anode and Cathode",
        subtitle="Coined in 1834 by William Whewell for Faraday",
        explanation=(
            "When Michael Faraday needed crisp terminology for his 1834 electrolysis papers, "
            "Cambridge polymath William Whewell coined “anode” (Greek anodos, “way up”) and "
            "“cathode” (kathodos, “way down”)—names still printed on every diode and battery."
        ),
        patterns=(r"\banode\b", r"\bcathode\b"),
        sources=(
            ("Wikipedia · Anode", "https://en.wikipedia.org/wiki/Anode"),
            ("Wikipedia · Cathode", "https://en.wikipedia.org/wiki/Cathode"),
        ),
        sections=("T6",),
    ),
    ContextNote(
        id="diode_voltage_drop",
        title="Forward Voltage Drops by Diode Type",
        subtitle="Real threshold numbers across common semiconductors",
        explanation=(
            "Different semiconductor junctions require different forward voltages before current "
            "flows briskly—which is why Schottky and germanium diodes excel in weak-signal RF detectors."
        ),
        patterns=(r"\bforward voltage drop\b",),
        sources=(
            ("Wikipedia · Schottky diode", "https://en.wikipedia.org/wiki/Schottky_diode"),
        ),
        sections=("T6",),
        details=(
            "Schottky diode: ~0.2 – 0.3 V (fast switching, low loss in power/RF circuits).",
            "Germanium diode (e.g., 1N34A): ~0.3 V (classic crystal-radio AM detector).",
            "Standard silicon diode (e.g., 1N4001): ~0.6 – 0.7 V.",
            "LEDs: Red ~1.8–2.0 V · Green/Yellow ~2.0–2.2 V · Blue/White ~3.0–3.3 V.",
        ),
    ),
    ContextNote(
        id="diode",
        title="Diode",
        subtitle="Coined by William Eccles in 1919",
        explanation=(
            "British physicist William Henry Eccles coined “diode” in 1919 from Greek di- (two) "
            "and hodos (path/way) to describe two-electrode thermionic vacuum tubes (Fleming valves) "
            "that let current pass in only one direction—before semiconductor diodes replaced them."
        ),
        patterns=(r"\bdiode\b",),
        sources=(
            ("Wikipedia · Diode", "https://en.wikipedia.org/wiki/Diode"),
        ),
        sections=("T6",),
    ),
    ContextNote(
        id="transistor",
        title="Transistor (BJT vs. FET)",
        subtitle="“Transfer resistor” — Bell Labs, 1947–1948",
        explanation=(
            "Invented at Bell Laboratories in December 1947 by John Bardeen, Walter Brattain, and "
            "William Shockley (1956 Nobel Prize), the device was named “transistor” in 1948 by "
            "Bell Labs engineer John R. Pierce as a blend of “transfer” and “resistor.”"
        ),
        patterns=(r"\btransistor\b",),
        sources=(
            ("Nobel Prize · 1956 Transistor Discovery", "https://www.nobelprize.org/prizes/physics/1956/summary/"),
            ("Wikipedia · History of the transistor", "https://en.wikipedia.org/wiki/History_of_the_transistor"),
        ),
        sections=("T6",),
        details=(
            "BJT (Emitter, Base, Collector): Current-controlled—a small base current controls a large collector-emitter current.",
            "FET / MOSFET (Gate, Drain, Source): Voltage-controlled with very high gate input impedance—dominant in modern RF power amps and digital logic.",
        ),
    ),
    ContextNote(
        id="zener_diode",
        title="Zener Diode",
        subtitle="Named after physicist Clarence Zener (1934)",
        explanation=(
            "Named for American physicist Clarence Zener, who described the quantum reverse "
            "breakdown mechanism in electrical insulators in 1934. Deliberately operating a diode "
            "in controlled reverse breakdown holds a remarkably steady reference voltage in power "
            "supply regulators."
        ),
        patterns=(r"\bZener diode\b",),
        sources=(
            ("Wikipedia · Zener diode", "https://en.wikipedia.org/wiki/Zener_diode"),
        ),
        sections=("T6",),
    ),
    ContextNote(
        id="schematic",
        title="Schematic Diagram",
        subtitle="Electrical topology stripped of physical layout",
        explanation=(
            "From Greek skhēma (“plan” or “form”), standardized electrical schematics emerged in "
            "the early 20th century so engineers could read how signals and currents connect "
            "regardless of where parts physically sit inside a chassis."
        ),
        patterns=(r"\bschematic\b",),
        sources=(
            ("Wikipedia · Circuit diagram", "https://en.wikipedia.org/wiki/Circuit_diagram"),
        ),
        sections=("T6",),
    ),
    ContextNote(
        id="relay",
        title="Relay",
        subtitle="Borrowed from horse-relay stations in 1830s telegraphy",
        explanation=(
            "In 1830s telegraph lines, signals grew too weak after a few miles. Inventors like "
            "Joseph Henry and Samuel Morse used a weak incoming current to trigger an electromagnet "
            "that switched in a fresh local battery—passing the message onward just like fresh "
            "horses at a stagecoach “relay” station."
        ),
        patterns=(r"\brelay\b",),
        sources=(
            ("Wikipedia · Relay", "https://en.wikipedia.org/wiki/Relay"),
        ),
        sections=("T6",),
    ),
    ContextNote(
        id="integrated_circuit",
        title="Integrated Circuit (IC)",
        subtitle="Independently invented by Jack Kilby (1958) & Robert Noyce (1959)",
        explanation=(
            "Jack Kilby at Texas Instruments (2000 Nobel Prize) built the first working germanium "
            "integrated circuit in 1958, and Robert Noyce at Fairchild Semiconductor invented the "
            "monolithic planar silicon IC in 1959—making modern handheld transceivers and SDRs possible."
        ),
        patterns=(r"\bintegrated circuit\b",),
        sources=(
            ("Nobel Prize · Jack Kilby (2000)", "https://www.nobelprize.org/prizes/physics/2000/kilby/facts/"),
            ("Wikipedia · Integrated circuit", "https://en.wikipedia.org/wiki/Integrated_circuit"),
        ),
        sections=("T6",),
    ),

    # =========================================================================
    # T7: Practical Circuits & Measurements
    # =========================================================================
    ContextNote(
        id="transceiver",
        title="Transceiver",
        subtitle="Transmitter + Receiver in one shared chassis",
        explanation=(
            "A portmanteau of “transmitter” and “receiver” that entered radio use in the 1920s–30s. "
            "Early amateur stations usually had separate receiver and transmitter boxes; combining "
            "them let both share one VFO, power supply, and antenna switch."
        ),
        patterns=(r"\btransceiver\b",),
        sources=(
            ("Wikipedia · Transceiver", "https://en.wikipedia.org/wiki/Transceiver"),
        ),
        sections=("T7",),
    ),
    ContextNote(
        id="superheterodyne_mixer",
        title="Superheterodyne & Mixer",
        subtitle="Fessenden (1901) and Edwin Armstrong (1918)",
        explanation=(
            "Reginald Fessenden coined “heterodyne” (Greek heteros + dynamis, “different force”) "
            "in 1901 for mixing two frequencies to produce a difference beat. In 1918, Edwin "
            "Howard Armstrong built on it to invent the “superheterodyne” receiver—mixing any "
            "incoming band to one fixed intermediate frequency (IF) for razor-sharp filtering."
        ),
        patterns=(r"\bsuperheterodyne\b", r"\bmixer\b"),
        sources=(
            ("Wikipedia · Superheterodyne receiver", "https://en.wikipedia.org/wiki/Superheterodyne_receiver"),
        ),
        sections=("T7",),
    ),
    ContextNote(
        id="ptt",
        title="PTT — Push-To-Talk",
        subtitle="One-thumb switching for half-duplex radio",
        explanation=(
            "Unlike telephones where both people speak at once, simplex and repeater radios share "
            "an antenna between transmit and receive. Grounding the PTT microphone switch flips "
            "internal relays (or solid-state switches) from listening to transmitting."
        ),
        patterns=(r"\bPTT\b",),
        sources=(
            ("Wikipedia · Push-to-talk", "https://en.wikipedia.org/wiki/Push-to-talk"),
        ),
        sections=("T7",),
    ),
    ContextNote(
        id="harmonics_rfi",
        title="Harmonics in Real Radio Bands",
        subtitle="Integer multiples of your fundamental frequency",
        explanation=(
            "Nonlinear amplifier stages distort a pure sine wave, generating weaker copies at exact "
            "integer multiples (2f, 3f, 4f…) that can land in other amateur or commercial bands "
            "unless suppressed by transmitter low-pass filtering."
        ),
        patterns=(r"\bharmonics\b",),
        sources=(
            ("Wikipedia · Harmonic", "https://en.wikipedia.org/wiki/Harmonic"),
        ),
        sections=("T7",),
        details=(
            "Example 1: Transmitting on 40 m (7.1 MHz) produces a 2nd harmonic at 14.2 MHz (20 m) and 3rd at 21.3 MHz (15 m).",
            "Example 2: Transmitting on 2 m (146 MHz) puts a 2nd harmonic at 292 MHz (military airband) and 3rd at 438 MHz (70 cm).",
        ),
    ),
    ContextNote(
        id="filter_types",
        title="RF Filter Types Cheat Sheet",
        subtitle="Choosing low-pass, high-pass, band-pass, or band-reject",
        explanation=(
            "Every RFI filter targets a specific slice of spectrum depending on whether the "
            "unwanted signal sits above, below, or right next to the frequency you want."
        ),
        patterns=(r"\bband-reject filter\b",),
        sources=(
            ("Wikipedia · Band-stop filter", "https://en.wikipedia.org/wiki/Band-stop_filter"),
        ),
        sections=("T7",),
        details=(
            "Low-pass filter: Passes lower frequencies (HF) and blocks higher harmonics (goes on your HF transmitter output).",
            "High-pass filter: Passes VHF/UHF TV and blocks lower HF signals (goes on an affected TV input).",
            "Band-reject (notch) filter: Blocks one narrow band (e.g., 88–108 MHz FM broadcast) while passing 2 meters cleanly.",
            "Band-pass filter: Passes only one desired band (popular at multi-transmitter Field Day sites).",
        ),
    ),
    ContextNote(
        id="ferrite_choke",
        title="Ferrite “Choke”",
        subtitle="Why an RF suppressor is called a choke",
        explanation=(
            "In electronics, a “choke” is an inductor designed to block (“choke off”) high-frequency "
            "AC/RF currents while letting DC or low-frequency audio pass undisturbed. Snapping a "
            "ferrite core around a mic cable raises its RF impedance so stray RF can’t ride into "
            "the audio circuits."
        ),
        patterns=(r"\bferrite\b",),
        sources=(
            ("Wikipedia · Ferrite bead", "https://en.wikipedia.org/wiki/Ferrite_bead"),
        ),
        sections=("T7",),
    ),
    ContextNote(
        id="dummy_load",
        title="Dummy Load",
        subtitle="A non-radiating stand-in for testing transmitters",
        explanation=(
            "Just as a crash-test dummy stands in for a person, a “dummy load” (a non-inductive "
            "50-ohm resistor on a heat sink) mimics a perfectly matched antenna’s impedance while "
            "safely converting transmitter power into heat instead of radiating over the air."
        ),
        patterns=(r"\bdummy load\b",),
        sources=(
            ("Wikipedia · Dummy load", "https://en.wikipedia.org/wiki/Dummy_load"),
        ),
        sections=("T7",),
    ),
    ContextNote(
        id="swr",
        title="SWR — Standing Wave Ratio & Reflected Power",
        subtitle="How much power actually bounces back at each SWR",
        explanation=(
            "When an antenna mismatches the feed line, forward and reflected waves interfere to "
            "form stationary peaks and nulls (“standing waves”). New hams often worry about 1.5:1 "
            "SWR, yet almost all of your power still reaches the antenna!"
        ),
        patterns=(r"\bStanding Wave Ratio\b", r"\bSWR\b"),
        sources=(
            ("Wikipedia · Standing wave ratio", "https://en.wikipedia.org/wiki/Standing_wave_ratio"),
            ("ARRL · Understanding SWR", "https://www.arrl.org/files/file/Technology/tis/info/pdf/q1106037.pdf"),
        ),
        sections=("T7", "T9"),
        details=(
            "1.0:1 SWR → 0% reflected (100% delivered)",
            "1.5:1 SWR → 4% reflected (96% delivered — completely fine in practice!)",
            "2.0:1 SWR → 11% reflected (typical threshold where solid-state rigs start folding back power)",
            "3.0:1 SWR → 25% reflected · 4.0:1 SWR → 36% reflected",
        ),
    ),
    ContextNote(
        id="foam_velocity_factor",
        title="Foam vs. Solid Dielectric Velocity Factor",
        subtitle="Why air bubbles reduce coax loss and speed up waves",
        explanation=(
            "Radio waves travel slower inside solid plastic insulation than in air, and plastic "
            "absorbs more RF energy as dielectric heating. Injecting microscopic air cells into "
            "foam polyethylene cuts loss and raises the cable’s velocity factor (fraction of c)."
        ),
        patterns=(r"\bfoam-dielectric\b", r"\bFoam dielectric\b"),
        sources=(
            ("Wikipedia · Velocity factor", "https://en.wikipedia.org/wiki/Velocity_factor"),
        ),
        sections=("T7",),
        details=(
            "Solid polyethylene (RG-58, RG-213): Velocity Factor ≈ 0.66 (wave travels at 66% of light speed).",
            "Foam polyethylene (LMR-400): Velocity Factor ≈ 0.85 with dramatically lower VHF/UHF attenuation.",
            "Air-spaced hardline: Velocity Factor ≈ 0.88–0.93 (lowest dielectric loss).",
        ),
    ),
    ContextNote(
        id="rosin_solder",
        title="Rosin-Core Solder & Eutectic 63/37 vs. Lead-Free",
        subtitle="Pine resin flux & why tin-lead 63/37 resists cold joints",
        explanation=(
            "Flux cleans metal oxides so molten solder bonds cleanly. Electronics solder uses "
            "rosin—refined pine-tree resin that is mildly active only at soldering heat and stays "
            "non-corrosive once cool—unlike corrosive plumbing acid-core flux."
        ),
        patterns=(r"\bacid-core solder\b", r"\brosin-core\b"),
        sources=(
            ("Wikipedia · Flux (metallurgy)", "https://en.wikipedia.org/wiki/Flux_(metallurgy)"),
            ("Wikipedia · Solder", "https://en.wikipedia.org/wiki/Solder"),
        ),
        sections=("T7",),
        details=(
            "63/37 eutectic tin-lead melts and freezes sharply at 183 °C with no pasty phase—making bright, reliable joints.",
            "Lead-free electronics solder (e.g., SAC305 tin-silver-copper) melts higher (~217 °C) and naturally looks slightly dull/matte even when healthy.",
        ),
    ),

    # =========================================================================
    # T8: Signals & Emissions
    # =========================================================================
    ContextNote(
        id="ssb_usb",
        title="Single Sideband (SSB) & the USB Convention",
        subtitle="John Carson (1915) and 1950s 9 MHz IF rigs",
        explanation=(
            "AT&T engineer John Renshaw Carson patented SSB in 1915 after showing AM’s carrier "
            "carries no audio and its two sidebands are duplicates. The amateur habit of using "
            "LSB below 10 MHz and USB at 10 MHz and above (including 10 m, VHF, and UHF) arose "
            "from 1950s–60s transceivers whose 9 MHz IF mixing math naturally inverted sidebands "
            "across that boundary."
        ),
        patterns=(r"\bSingle sideband\b", r"\bSSB\b"),
        sources=(
            ("Wikipedia · Single-sideband modulation", "https://en.wikipedia.org/wiki/Single-sideband_modulation"),
            ("ARRL · Voice Modes", "https://www.arrl.org/voice-modes"),
        ),
        sections=("T8",),
    ),
    ContextNote(
        id="fm_armstrong",
        title="Frequency Modulation (FM)",
        subtitle="Edwin Armstrong’s 1933 breakthrough against static",
        explanation=(
            "Edwin Howard Armstrong patented wideband FM in 1933 to defeat atmospheric static "
            "that plagued AM radio. Because FM receivers lock onto the strongest signal (“capture "
            "effect”), FM delivers crisp noise-free audio—but also means only one signal can be "
            "heard at a time on a channel."
        ),
        patterns=(r"\bFrequency and phase modulation\b", r"\bFM or PM\b", r"\bFM and PM\b"),
        sources=(
            ("Wikipedia · Frequency modulation", "https://en.wikipedia.org/wiki/Frequency_modulation"),
            ("Wikipedia · Edwin Howard Armstrong", "https://en.wikipedia.org/wiki/Edwin_Howard_Armstrong"),
        ),
        sections=("T8",),
    ),
    ContextNote(
        id="amateur_satellites",
        title="Amateur Satellites (Project OSCAR)",
        subtitle="OSCAR 1 (1961): the world’s first non-governmental satellite",
        explanation=(
            "Just four years after Sputnik, West Coast hams built OSCAR 1 (Orbiting Satellite "
            "Carrying Amateur Radio), which piggybacked into orbit on December 12, 1961—becoming "
            "the world’s first non-governmental satellite. It sent “HI” in Morse code for 22 days "
            "and launched decades of AMSAT/OSCAR spacecraft."
        ),
        patterns=(r"\bamateur radio satellite\b", r"\bamateur satellites\b"),
        sources=(
            ("Wikipedia · OSCAR 1", "https://en.wikipedia.org/wiki/OSCAR_1"),
            ("AMSAT · About AMSAT", "https://www.amsat.org/about-amsat/"),
        ),
        sections=("T8",),
    ),
    ContextNote(
        id="keplerian",
        title="Keplerian Elements (“Keps”)",
        subtitle="Johannes Kepler’s 17th-century orbital geometry",
        explanation=(
            "Named after astronomer Johannes Kepler (whose laws of planetary motion were published "
            "in 1609–1619), Keplerian elements are six orbital parameters—distributed today in "
            "Two-Line Element (TLE) sets—that let tracking apps predict exactly when a satellite "
            "will rise over your horizon."
        ),
        patterns=(r"\bKeplerian elements\b",),
        sources=(
            ("Wikipedia · Orbital elements", "https://en.wikipedia.org/wiki/Orbital_elements"),
        ),
        sections=("T8",),
    ),
    ContextNote(
        id="doppler",
        title="Doppler Shift",
        subtitle="Christian Doppler (1842) — tested with horns on a train",
        explanation=(
            "Austrian physicist Christian Doppler proposed in 1842 that relative motion compresses "
            "or stretches wave frequency (famously verified in 1845 by putting horn players aboard "
            "an open railway car). A Low Earth Orbit satellite moves at ~7.5 km/s, shifting a 70 cm "
            "signal by up to ±10 kHz during a pass."
        ),
        patterns=(r"\bDoppler shift\b",),
        sources=(
            ("Wikipedia · Doppler effect", "https://en.wikipedia.org/wiki/Doppler_effect"),
        ),
        sections=("T8",),
    ),
    ContextNote(
        id="ragchew_foxhunt",
        title="“Ragchew” and “Fox Hunt”",
        subtitle="Colorful amateur radio jargon",
        explanation=(
            "“Ragchewing” comes from 19th-century American slang (“chewing the rag”) for a relaxed, "
            "unhurried conversation—the opposite of rapid contest exchanges. “Fox hunting” borrows "
            "from traditional pursuit games to describe competitive hidden-transmitter radio "
            "direction finding (RDF)."
        ),
        patterns=(r"\bragchews?\b", r"\bfox hunts?\b"),
        sources=(
            ("Wikipedia · Amateur radio direction finding", "https://en.wikipedia.org/wiki/Amateur_radio_direction_finding"),
        ),
        sections=("T8",),
    ),
    ContextNote(
        id="maidenhead",
        title="Maidenhead Grid Locator",
        subtitle="Adopted in Maidenhead, England in 1980",
        explanation=(
            "Devised by British amateur John Morris (G4ANB) and adopted at a 1980 IARU VHF "
            "managers’ meeting in the English town of Maidenhead, the grid system encodes any "
            "location on Earth into a compact letter-number string (like FN31) for rapid VHF/UHF "
            "contest and digital distance reporting."
        ),
        patterns=(r"\bMaidenhead\b", r"\bgrid locator\b"),
        sources=(
            ("Wikipedia · Maidenhead Locator System", "https://en.wikipedia.org/wiki/Maidenhead_Locator_System"),
        ),
        sections=("T8",),
        details=(
            "2-character field (FN) ≈ 20° lon × 10° lat · 4-character square (FN31) ≈ 2° × 1° (~70 × 100 mi) · 6-character subsquare (FN31pr) ≈ ~3 × 4 mi.",
        ),
    ),
    ContextNote(
        id="irlp_echolink",
        title="IRLP vs. EchoLink Pioneers",
        subtitle="Two different philosophies of internet-linked ham radio",
        explanation=(
            "Both networks connect repeaters worldwide via VoIP, but with opposite approaches to "
            "whether an actual radio must be used at your end."
        ),
        patterns=(r"\bIRLP\b", r"\bEchoLink\b"),
        sources=(
            ("Wikipedia · Internet Radio Linking Project", "https://en.wikipedia.org/wiki/Internet_Radio_Linking_Project"),
            ("Wikipedia · EchoLink", "https://en.wikipedia.org/wiki/EchoLink"),
        ),
        sections=("T8",),
        details=(
            "IRLP (created by Dave Cameron, VE7LTD, in 1997): “Keeping the Radio in Amateur Radio”—radio-to-radio via Linux/Pi nodes dialed with 4-digit DTMF codes.",
            "EchoLink (created by Jonathan Taylor, K1RFD, in 2002): Lets validated licensed operators connect directly from a PC or smartphone app to RF repeaters worldwide.",
        ),
    ),
    ContextNote(
        id="aprs",
        title="APRS — Automatic Packet Reporting System",
        subtitle="Created by Bob Bruninga (WB4APR) in 1992",
        explanation=(
            "Created by U.S. Naval Academy engineer Bob Bruninga (WB4APR) and introduced in 1992 "
            "(building on his 1980s real-time ship- and race-tracking software), APRS turns AX.25 "
            "packet radio into live tactical maps carrying GPS coordinates, weather telemetry, "
            "and short text messages."
        ),
        patterns=(r"\bAPRS\b",),
        sources=(
            ("Wikipedia · Automatic Packet Reporting System", "https://en.wikipedia.org/wiki/Automatic_Packet_Reporting_System"),
        ),
        sections=("T8",),
    ),
    ContextNote(
        id="ft8_wsjtx",
        title="FT8 & WSJT-X",
        subtitle="Franke–Taylor 8-FSK by K9AN and Nobel laureate K1JT (2017)",
        explanation=(
            "FT8 stands for “Franke–Taylor design, 8-frequency-shift keying,” released in 2017 by "
            "Steven Franke (K9AN) and Nobel laureate astrophysicist Joe Taylor (K1JT) inside the "
            "WSJT-X suite (“Weak Signal communication by K1JT”). Its forward error correction "
            "decodes signals far below what human ears can hear."
        ),
        patterns=(r"\bFT8\b", r"\bWSJT-X\b"),
        sources=(
            ("Wikipedia · WSJT (amateur radio software)", "https://en.wikipedia.org/wiki/WSJT_(amateur_radio_software)"),
            ("WSJT-X · Official User Guide", "https://wsjt.sourceforge.io/wsjtx-main_en.html"),
        ),
        sections=("T1", "T4", "T8"),
    ),
    ContextNote(
        id="eme_moonbounce",
        title="Earth–Moon–Earth (EME) Moonbounce",
        subtitle="A 770,000 km round trip with a 2.5-second echo",
        explanation=(
            "Moonbounce uses the Moon as a passive RF reflector—letting VHF/UHF stations talk "
            "halfway around Earth whenever both stations can see the Moon at once."
        ),
        patterns=(r"\bEarth-Moon-Earth\b", r"\bEME\b"),
        sources=(
            ("Wikipedia · Earth–Moon–Earth communication", "https://en.wikipedia.org/wiki/Earth%E2%80%93Moon%E2%80%93Earth_communication"),
        ),
        sections=("T8",),
        details=(
            "Round-trip path: ~770,000 km (~2.5-second speed-of-light echo) with >250 dB of path loss.",
            "Modern WSJT-X modes (JT65 / Q65) make 2-meter EME achievable with a single Yagi and ~100 W.",
        ),
    ),
    ContextNote(
        id="dmr_tdma",
        title="How DMR Squeezes Two Conversations Into 12.5 kHz",
        subtitle="30-millisecond two-slot TDMA framing",
        explanation=(
            "DMR splits a single narrow 12.5 kHz channel into two alternating 30-millisecond time "
            "slots (Time Slot 1 and Time Slot 2)—like two trains sharing one track in rapid turns."
        ),
        patterns=(r"\bDMR\b",),
        sources=(
            ("Wikipedia · Digital mobile radio", "https://en.wikipedia.org/wiki/Digital_mobile_radio"),
        ),
        sections=("T8",),
        details=(
            "Your handheld transmits only during its assigned ~27.5 ms burst every 60 ms—roughly doubling talk-time battery life compared to continuous analog FM!",
        ),
    ),
    ContextNote(
        id="mesh_aredn",
        title="Amateur Radio Mesh Networks (AREDN)",
        subtitle="Repurposed Wi-Fi dishes for high-speed emergency IP links",
        explanation=(
            "The Amateur Radio Emergency Data Network (AREDN) flashes open-source firmware onto "
            "commercial outdoor wireless routers (Ubiquiti, MikroTik, TP-Link) to run Part 97 "
            "self-healing microwave mesh networks independent of the public internet."
        ),
        patterns=(r"\bmesh network\b",),
        sources=(
            ("AREDN · Amateur Radio Emergency Data Network", "https://www.arednmesh.org/"),
            ("Wikipedia · High-speed multimedia radio", "https://en.wikipedia.org/wiki/High-speed_multimedia_radio"),
        ),
        sections=("T8",),
        details=(
            "Operates on amateur allocations in 2.4 GHz (Part 97 channels −2 to 0 outside crowded consumer Wi-Fi), 3.4 GHz, and 5.8 GHz.",
            "Carries high-speed VoIP phones, Winlink email servers, live security cameras, and emergency web dashboards across miles of mountain links.",
        ),
    ),
    ContextNote(
        id="ntsc",
        title="NTSC Analog Television",
        subtitle="National Television System Committee (1940 / 1953)",
        explanation=(
            "Named for the U.S. committee that standardized monochrome TV in 1941 and compatible "
            "color TV in 1953, NTSC uses a 6 MHz channel—thousands of times wider than CW—and "
            "remains the classic analog fast-scan television format on amateur UHF/microwave bands."
        ),
        patterns=(r"\bNTSC\b",),
        sources=(
            ("Wikipedia · NTSC", "https://en.wikipedia.org/wiki/NTSC"),
        ),
        sections=("T8",),
    ),

    # =========================================================================
    # T9: Antennas & Feed Lines
    # =========================================================================
    ContextNote(
        id="quarter_wave_19in",
        title="Why a 2-Meter Quarter-Wave Is 19″ (Not 20.5″)",
        subtitle="End-effect capacitive loading & the 234 / f formula",
        explanation=(
            "In free space, a quarter-wavelength at 146 MHz is 20.2 inches. Inside a real metal "
            "rod, finite conductor diameter and end-effect capacitance slow the wave by ~5%—giving "
            "the classic practical amateur formula 234 / f(MHz) feet."
        ),
        patterns=(r"\b19-inch\b",),
        sources=(
            ("Wikipedia · Monopole antenna", "https://en.wikipedia.org/wiki/Monopole_antenna"),
        ),
        sections=("T9",),
        details=(
            "Quarter-wave vertical: L(ft) ≈ 234 / f(MHz) → at 146 MHz, 1.60 ft ≈ 19.2 inches.",
            "Half-wave dipole: L(ft) ≈ 468 / f(MHz) → at 146 MHz, ~38.5 inches tip-to-tip.",
        ),
    ),
    ContextNote(
        id="five_eighths_whip",
        title="5/8-Wave vs. 1/4-Wave Mobile Whip",
        subtitle="Flatter horizon pattern + base matching coil",
        explanation=(
            "Stretching a vertical mobile whip from 1/4 λ (~19″ on 2 m) to 5/8 λ (~48″) compresses "
            "energy that would otherwise shoot skyward down toward the horizon, yielding roughly "
            "+3 dB of gain over a quarter-wave whip."
        ),
        patterns=(r"\b5/8-wave(?:length)?\b",),
        sources=(
            ("Wikipedia · Whip antenna", "https://en.wikipedia.org/wiki/Whip_antenna"),
        ),
        sections=("T9",),
        details=(
            "Because a 5/8-wave element isn’t naturally 50 Ω resonant on its own, it includes a small base matching coil to cancel capacitive reactance.",
        ),
    ),
    ContextNote(
        id="isotropic_dbi_dbd",
        title="Isotropic Reference: dBi vs. dBd",
        subtitle="Why the same antenna’s gain differs by 2.15 dB",
        explanation=(
            "Antenna manufacturers quote gain relative to either a theoretical point source radiating "
            "equally in all directions (isotropic = dBi) or a real half-wave dipole (dBd)."
        ),
        patterns=(r"\bisotropic\b", r"\bAntenna gain\b"),
        sources=(
            ("Wikipedia · Isotropic radiator", "https://en.wikipedia.org/wiki/Isotropic_radiator"),
        ),
        sections=("T9",),
        details=(
            "A half-wave dipole already focuses energy broadside (+2.15 dBi), so 0 dBd = +2.15 dBi.",
            "Always check units when shopping: a “5.15 dBi” whip and a “3.0 dBd” whip have the exact same gain!",
        ),
    ),
    ContextNote(
        id="yagi",
        title="Yagi (Yagi–Uda) Antenna",
        subtitle="Invented by Shintaro Uda and Hidetsugu Yagi in 1926",
        explanation=(
            "Invented in 1926 by Shintaro Uda with his professor Hidetsugu Yagi at Tohoku Imperial "
            "University in Japan. Because Yagi published the first English-language paper on the "
            "directional parasitic-element beam in 1928, Western engineers shortened the name to "
            "“Yagi”—though it is more accurately called the Yagi–Uda antenna."
        ),
        patterns=(r"\bYagi\b",),
        sources=(
            ("Wikipedia · Yagi–Uda antenna", "https://en.wikipedia.org/wiki/Yagi%E2%80%93Uda_antenna"),
        ),
        sections=("T9",),
    ),
    ContextNote(
        id="rubber_duck",
        title="“Rubber Duck” Antenna",
        subtitle="Coil-loaded flexible whip for handhelds",
        explanation=(
            "A full quarter-wave 2-meter whip is ~19 inches long—awkward on a pocket handheld. "
            "Winding the wire into a compact helix (inductive loading) inside flexible rubber "
            "shrinks it to a stubby, bendable “rubber ducky,” trading radiation efficiency for "
            "portability."
        ),
        patterns=(r"“rubber duck”", r"\bshort flexible handheld antennas\b"),
        sources=(
            ("Wikipedia · Rubber ducky antenna", "https://en.wikipedia.org/wiki/Rubber_ducky_antenna"),
        ),
        sections=("T9",),
    ),
    ContextNote(
        id="coax_50_ohm",
        title="Why 50-Ohm Coax, “RG” Numbers & Real VHF Losses",
        subtitle="1929 Bell Labs compromise + WWII “Radio Guide” spec",
        explanation=(
            "In 1929, Bell Labs researchers Lloyd Espenscheid and Herman Affel showed air-core coax "
            "handles peak power best near 30 Ω and has lowest loss near 77 Ω (rounded to 75 Ω for "
            "TV/telecom); the geometric mean (~48 Ω → 50 Ω) became the RF compromise. WWII military "
            "JAN specs numbered cables as “RG” (Radio Guide)."
        ),
        patterns=(r"\b50 ohms\b", r"\b50-ohm\b", r"\bRG-213\b", r"\bRG-58\b"),
        sources=(
            ("Wikipedia · Coaxial cable", "https://en.wikipedia.org/wiki/Coaxial_cable"),
            ("Microwaves101 · Why Fifty Ohms?", "https://www.microwaves101.com/encyclopedias/why-fifty-ohms"),
        ),
        sections=("T9",),
        details=(
            "Typical loss per 100 ft at 146 MHz (2 m):",
            "RG-58: ~5.6–6.1 dB (loses ~75% of your power!) · RG-213: ~2.5–2.8 dB (~45% lost).",
            "LMR-400 (foam): ~1.5 dB (~29% lost) · 7/8″ hardline: ~0.45 dB (~10% lost).",
        ),
    ),
    ContextNote(
        id="pl259",
        title="PL-259 (“UHF” Connector)",
        subtitle="1930s Signal Corps “Plug 259” from when 30 MHz was “UHF”",
        explanation=(
            "Designated PL-259 (Plug #259) by the U.S. Signal Corps in the 1930s–40s, this rugged "
            "threaded connector was nicknamed the “UHF connector” back when anything above 30 MHz "
            "was considered ultra-high frequency. Because its geometry doesn’t hold a strict 50 Ω "
            "impedance at modern UHF/microwave frequencies, it shines on HF and VHF instead."
        ),
        patterns=(r"\bPL-259\b",),
        sources=(
            ("Wikipedia · UHF connector", "https://en.wikipedia.org/wiki/UHF_connector"),
        ),
        sections=("T9",),
    ),
    ContextNote(
        id="type_n_bnc",
        title="Type N and BNC Connectors",
        subtitle="Paul Neill (Bell Labs) & Carl Concelman (Amphenol), 1940s",
        explanation=(
            "Bell Labs engineer Paul Neill developed the weather-resistant Type N connector in the "
            "1940s as one of the first constant-50 Ω microwave connectors—ideal above 400 MHz. The "
            "compact twist-lock BNC (Bayonet Neill–Concelman) grew out of wartime Navy work pairing "
            "Neill’s constant-impedance design with Amphenol’s Carl Concelman."
        ),
        patterns=(r"\bType N\b", r"\bBNC\b"),
        sources=(
            ("Wikipedia · N connector", "https://en.wikipedia.org/wiki/N_connector"),
            ("Wikipedia · BNC connector", "https://en.wikipedia.org/wiki/BNC_connector"),
        ),
        sections=("T9",),
    ),
    ContextNote(
        id="weatherproofing_tape",
        title="How Hams Weatherproof Outdoor Connectors",
        subtitle="The three-layer “roof shingle” wrap technique",
        explanation=(
            "Even a tiny pinhole lets capillary action wick rainwater deep into braided coax, "
            "permanently skyrocketing loss."
        ),
        patterns=(r"\bweatherproof\b", r"\bcarefully taped\b"),
        sources=(
            ("Wikipedia · Coaxial cable", "https://en.wikipedia.org/wiki/Coaxial_cable"),
        ),
        sections=("T9",),
        details=(
            "1. First wrap quality vinyl tape (adhesive-out or normal) so you can remove it cleanly years later.",
            "2. Wrap self-amalgamating butyl or silicone tape bottom-to-top like roof shingles so rain sheds off.",
            "3. Finish with an overlapping layer of UV-resistant vinyl electrical tape (e.g., 3M Super 88) to shield the seal from sunlight.",
        ),
    ),

    # =========================================================================
    # T0: Safety
    # =========================================================================
    ContextNote(
        id="shack",
        title="The Radio “Shack”",
        subtitle="From early 1900s U.S. Navy spark-gap deckhouses",
        explanation=(
            "Early U.S. Navy warships housed their loud, ozone-smelling spark-gap wireless gear "
            "inside a small wooden deckhouse bolted onto the upper deck—nicknamed the “radio shack” "
            "by sailors. Amateur operators adopted the name for their own operating rooms (and in "
            "1921 a Boston radio-parts shop borrowed it as Radio Shack)."
        ),
        patterns=(r"\bshack\b",),
        sources=(
            ("Wikipedia · Radio shack", "https://en.wikipedia.org/wiki/Radio_shack"),
        ),
        sections=("T0",),
    ),
    ContextNote(
        id="shock_thresholds",
        title="60 Hz Electric Shock Current Thresholds",
        subtitle="Why less than 0.1 ampere can stop a heart",
        explanation=(
            "It is the current flowing through your chest—not voltage alone—that disrupts the "
            "heart’s pacemaker rhythm, though higher voltage drives more current across skin resistance."
        ),
        patterns=(r"\binvoluntary muscle contractions\b",),
        sources=(
            ("Wikipedia · Electrical injury", "https://en.wikipedia.org/wiki/Electrical_injury"),
        ),
        sections=("T0",),
        details=(
            "~1 mA: Faint tingle (threshold of perception).",
            "6–16 mA: “Let-go” threshold—muscles lock onto the conductor.",
            "50–150 mA: Extreme pain, respiratory arrest, and potential fatal ventricular fibrillation (especially ≥75–100 mA across the chest).",
        ),
    ),
    ContextNote(
        id="capacitor_discharge",
        title="Discharging High-Voltage Filter Capacitors Safely",
        subtitle="Why power supplies stay lethal after unplugging",
        explanation=(
            "Large electrolytic filter capacitors in tube amplifiers and linear power supplies can "
            "hold hundreds or thousands of volts long after the switch is off—especially if an "
            "internal bleeder resistor has opened."
        ),
        patterns=(r"\bhigh-voltage (?:DC |filter )?capacitors\b",),
        sources=(
            ("OpenStax · Energy Stored in a Capacitor", "https://openstax.org/books/university-physics-volume-2/pages/8-3-energy-stored-in-a-capacitor"),
        ),
        sections=("T0",),
        details=(
            "Unplug the rig, verify voltage with a properly rated voltmeter, and discharge through an insulated high-wattage bleed resistor—never short terminals directly with a screwdriver (which can weld metal and spray molten sparks).",
        ),
    ),
    ContextNote(
        id="nec_codes",
        title="Local Electrical Codes & the NEC",
        subtitle="Why building grounding follows the National Electrical Code",
        explanation=(
            "First published in 1897 by the National Fire Protection Association (NFPA), the "
            "National Electrical Code (NEC) sets U.S. wiring standards—including 120 V AC wire "
            "colors (black hot, white neutral, green/bare ground) and lightning ground-rod bonding. "
            "Because cities and states adopt the NEC into local law, local electrical codes govern "
            "tower and station grounding rather than FCC Part 97."
        ),
        patterns=(r"\blocal electrical codes\b", r"\bUS 120 V AC\b"),
        sources=(
            ("Wikipedia · National Electrical Code", "https://en.wikipedia.org/wiki/National_Electrical_Code"),
        ),
        sections=("T0",),
    ),
    ContextNote(
        id="lightning_bends",
        title="Why Lightning Ground Wires Must Avoid Sharp Bends",
        subtitle="Lightning surges behave like high-frequency RF",
        explanation=(
            "A lightning strike rises to tens of thousands of amperes in just a few microseconds, "
            "giving it massive energy around ~1 MHz. Sharp 90° corners add inductance (X_L = 2πfL) "
            "that opposes that fast pulse—causing lightning to arc straight through walls or gear "
            "instead of turning the corner!"
        ),
        patterns=(r"\bsharp bends\b",),
        sources=(
            ("Wikipedia · Lightning rod", "https://en.wikipedia.org/wiki/Lightning_rod"),
        ),
        sections=("T0",),
    ),
    ContextNote(
        id="mpe_50mhz",
        title="Why 50 MHz Has the Lowest MPE Limit & Averaging Rules",
        subtitle="Whole-body resonance + Controlled vs. Uncontrolled limits",
        explanation=(
            "At 50 MHz, λ = 6 meters, so a grounded quarter-wave monopole is 1.5 meters—matching "
            "adult human height and maximizing whole-body RF absorption (SAR). FCC OET Bulletin 65 "
            "and 47 CFR § 1.1310 therefore set their strictest limits in the 30–300 MHz range."
        ),
        patterns=(r"\b50 MHz\b", r"\bOET Bulletin 65\b", r"\baveraging period\b", r"\baveraging time\b"),
        sources=(
            ("eCFR · 47 CFR § 1.1310", "https://www.ecfr.gov/current/title-47/section-1.1310"),
            ("ARRL · RF Exposure Calculator & Model", "https://www.arrl.org/rf-exposure-calculator"),
        ),
        sections=("T0",),
        details=(
            "Controlled (operators/household aware of RF): 6-minute average · 1.0 mW/cm² limit (30–300 MHz).",
            "Uncontrolled (neighbors/general public): 30-minute average · 0.2 mW/cm² limit (5× stricter!).",
        ),
    ),
)

NOTES_BY_ID: dict[str, ContextNote] = {note.id: note for note in NOTES}

# Precompile patterns per note for fast matching.
_COMPILED_NOTES: list[tuple[ContextNote, re.Pattern[str]]] = [
    (note, re.compile("|".join(f"(?:{pat})" for pat in note.patterns), re.IGNORECASE))
    for note in NOTES
]


def _link_style(text_color: str = "#182f31") -> str:
    return (
        f"color:{text_color}; text-decoration:underline; "
        "text-decoration-color:#5e9d91;"
    )


def _annotate_plain_segment(
    segment: str,
    linked_ids: set[str],
    section_code: str,
    text_color: str = "#182f31",
) -> str:
    """Wrap first occurrences of eligible context terms in a plain text segment."""
    if not segment:
        return ""

    candidates: list[tuple[int, int, ContextNote, str]] = []
    for note, regex in _COMPILED_NOTES:
        if note.id in linked_ids:
            continue
        if note.sections and section_code and section_code not in note.sections:
            continue
        match = regex.search(segment)
        if match is not None:
            candidates.append((match.start(), -(match.end() - match.start()), note, match.group(0)))

    if not candidates:
        return html.escape(segment)

    candidates.sort(key=lambda item: (item[0], item[1]))
    style = _link_style(text_color)
    out: list[str] = []
    cursor = 0
    for start, neg_len, note, matched_text in candidates:
        if note.id in linked_ids or start < cursor:
            continue
        end = start - neg_len
        if start > cursor:
            out.append(html.escape(segment[cursor:start]))
        linked_ids.add(note.id)
        out.append(
            f'<a href="note:{note.id}" style="{style}">{html.escape(matched_text)}</a>'
        )
        cursor = end

    if cursor < len(segment):
        out.append(html.escape(segment[cursor:]))
    return "".join(out)


def annotate_inline_html(
    text: str,
    *,
    linked_ids: set[str] | None = None,
    section_code: str = "",
    text_color: str = "#182f31",
) -> str:
    """Convert **bold** / *italic* to HTML and annotate first-occurrence history terms."""
    parts = re.split(r"(\*\*[^*]+\*\*|\*[^*\n]+\*)", text)
    out: list[str] = []
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            inner = part[2:-2]
            rendered = (
                _annotate_plain_segment(inner, linked_ids, section_code, text_color)
                if linked_ids is not None
                else html.escape(inner)
            )
            out.append(f"<b>{rendered}</b>")
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            inner = part[1:-1]
            rendered = (
                _annotate_plain_segment(inner, linked_ids, section_code, text_color)
                if linked_ids is not None
                else html.escape(inner)
            )
            out.append(f"<i>{rendered}</i>")
        else:
            rendered = (
                _annotate_plain_segment(part, linked_ids, section_code, text_color)
                if linked_ids is not None
                else html.escape(part)
            )
            out.append(rendered)
    return "".join(out)
