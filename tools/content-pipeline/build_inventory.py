"""Build the EKSU material inventory from scan.json + manual identification.

Usage: python -I build_inventory.py <scan.json> <out_dir>
Annotations below were made by reading each document's actual content
(OCR text and/or page images), not from filenames. Where a filename
disagrees with the content, the content wins and the conflict is noted.
Fields: type, code, title, level, sem, session, q (approx. questions present),
key (answer-key availability), quality, notes.
"""
import json, sys, os, collections

EXAM = "Past exam paper (photo scan)"
A = {}
def a(sha, type, code=None, title=None, level=None, sem=None, session=None, q=None, key="None", quality="Fair", notes=""):
    A[sha] = dict(type=type, code=code, title=title, level=level, sem=sem, session=session, q=q, key=key, quality=quality, notes=notes)

# ---------------- 100 level ----------------
a("49a3b29a6ea96414", EXAM, "GST 118", "History and Philosophy of Science", 100, 2, "2011/2012", 50, "Student pen marks only (unofficial)", "Good", "Complete 50-question paper. Fold obscures Q42 stem. STRUCTURED (pilot).")
a("497f219a3684cf93", EXAM, "GST 116", "Introduction to Entrepreneurial Skills", 100, 2, "2016/2017", 70, "Student pen marks only (unofficial)", "Good", "Complete 70-question paper. Same scan family as GST 112 2016/2017. STRUCTURED (pilot).")
a("9d5638b866e3ffa5", EXAM, "GST 112", "Use of Library and Study Skills", 100, 2, "2010/2011", 50, "Student pen marks only (unofficial)", "Fair", "Directorate of Part-Time Programmes paper. Left edge of page 1 clipped (question numbers/first words lost on ~17 items). Next batch.")
a("19a78aa3cbc7a285", EXAM, "GST 112", "Use of Library and Study Skills", 100, 2, "2016/2017", 34, "Student pen marks only (unofficial)", "Fair", "Answer grid has 70 rows but only ~34 questions are in the scan: paper is INCOMPLETE. Left-column question numbers cut off; fold across page 2.")
a("ff799dbaa3f84f3d", EXAM, "GST 112", "Use of Library and Study Skills", 100, 2, "2016/2017", 34, "Student pen marks only (unofficial)", "Fair", "DUPLICATE CONTENT of 'GST 112 PART 1' (same pages, different file). Filename 'Part 4' is misleading.")
a("2be14ed469b4a91c", EXAM, "GST 112", "Use of Library and Study Skills", 100, 2, "2014/2015", 40, "Student pen marks only (unofficial)", "Poor", "Left margin cut, torn corners. PRIVACY: a student's full name, matric number and department are handwritten on page 1, so never publish the image.")
a("b54f54dda7b8e8c6", EXAM, "GST 114", "Philosophy and Human Existence (title partly legible)", 100, 2, "2008/2009", 50, "Student pen marks only (unofficial)", "Poor", "Issued as 'University of Ado-Ekiti' (EKSU's former name). Very faint print, left edge cut. Manual transcription needed; many stems unrecoverable.")
a("4fb9effbf2a4f663", EXAM, "GST 116", "Introduction to Entrepreneurial Skills", 100, 2, "2014/2015", 40, "Student pen marks only (unofficial)", "Poor", "Page skewed; right column cut off on every page. Many options unreadable.")
a("06a31cd13bdc2cd1", "Compiled past-question booklet (printed, 3rd-party)", "GST 111 / GST 113 / GST 115", "Communication in English / Nigerian Peoples and Culture / Information and Communication Technology", 100, 1, None, 700, "Printed answer key per set", "Good", "Commercial booklet 'SUS to GST' (11 sets: GST 111 x6, GST 113 x3, GST 115 x2, ~60-70 Q each). No examination sessions stated, so it cannot be labelled as a specific EKSU paper. Keys are the publisher's, not EKSU's, and must be verified. Copyright: the publisher's work.")
a("c4986f8912321a43", "Compiled Q&A (individual, typed)", "GST 112 (as labelled)", "Nigeria People and Culture", 100, None, None, None, "Inline answers", "Good", "CODE CONFLICT: content is Nigerian Peoples & Culture, which the booklet above lists as GST 113, while EKSU papers in this set use GST 112 for Use of Library. Compiled by a named individual; StuDocu watermark. Not an exam paper; supplementary at best.")
a("fb6085dfbc11e261", "Study/prep questions (typed)", "CHM 108", "General Chemistry Practical (prep questions)", 100, 2, None, None, "None", "Good", "Short-answer practical prep questions; not an exam paper; no key.")
a("7c88e2c73f175768", EXAM, "POS 108", "Introduction to Management", 100, 2, "2023/2023 (sic, as printed)", 5, "None (theory)", "Fair", "Theory/essay paper. Printed session '2023/2023' is ambiguous.")
a("0ded2cd430f9c670", EXAM, "POS 108", "Introduction to Management", 100, 2, "2023/2024", 5, "None (theory)", "Poor", "Theory paper; page photographed at an angle. Overlaps heavily with the 2023/2023 paper.")
a("310d3a55a39f1743", "Exam paper fragment (no header)", "MAT 102 (filename only)", None, None, None, "2021 (filename only)", 9, "None", "Fair", "LABEL CONFLICT: no header page; content (triple integrals, Green's theorem, cylindrical coordinates) is not 100-level material. Level/code UNVERIFIED. Manual review.")
a("6ea6ea8516fb8f31", "Exam paper fragment (no header)", "FMS 101 (filename only)", None, None, None, "2021 (filename only)", 7, "None", "Fair", "LABEL CONFLICT: no header; content is numerical methods with BASIC programming (interpolation, Euler's method). Level/code UNVERIFIED.")
a("25438300af659b79", "Handwritten lecture notes", "GST 116 (filename) / library & IT content", "Use of Library & Information Technology notes", 100, None, None, None, "None", "Fair", "MISLABELLED: filename says 'GST 116 simplified Q&A' but content is handwritten notes on the library and IT. 59 pages, only first 4 OCR'd. Supplementary reference only.")

# ---------------- 200 level ----------------
a("c8d3cb25576c20e4", "Compiled MCQ (typed)", "GST 212", "Logic, Philosophy and Human Existence", 200, None, None, None, "Check", "Good", "Typed objective questions, 'PLENZZY TV' watermark. Session not stated.")
a("a3fb05f7d89bfae3", "Compiled MCQ (typed)", "ENT 211", "Entrepreneurship and Innovation", 200, None, None, 100, "Answer key", "Good", "'100 Objective Questions' plus a key. Not stated to be an exam paper.")
a("82c4a2efdb2c95cb", "Study questions (typed)", "ESC 211", "Process of Entrepreneurship", 200, None, None, None, "Check", "Good", "Study questions; not an exam paper.")
a("75492bceaa33e692", "Test paper", "ENG 201", "Introduction to Science of Materials (test)", 200, None, None, None, "None", "Fair", "Class test, Mechanical Eng.")
a("1a9f3b523e52fbf2", "Lecture notes (DOCX)", "ENG 201", "Material Science and Engineering", 200, None, None, None, "-", "Good", "Notes.")
a("ef873518e5753b9a", "Exam paper + solutions", "ENG 211", "Fluid Mechanics I", 200, 1, "2008/2009", None, "Worked solutions", "Fair", "Civil Eng paper with handwritten solutions.")
a("32f4fa1b187b2de3", "Handwritten solutions", "ENG 211", "Fluid Mechanics", 200, None, None, None, "Solutions", "Fair", "Solutions fragment; question paper not attached.")
a("2f51761c79656253", EXAM, "ENG 211", "Fluid Mechanics", 200, 1, "2019/2020", None, "None", "Fair", "")
a("44313ccfe3dc80cb", "Textbook (3rd-party)", "ENG 211", "Fluid Mechanics textbook", 200, None, None, None, "-", "Good", "Commercial textbook scan (92 pp). Do NOT publish.")
a("ffe71b2d8d31a260", EXAM, "ENG 221", "Basic Electrical Engineering I", 200, 1, "2017/2018", None, "None", "Fair", "")
a("f022245189f314e3", "Textbook chapter (3rd-party)", "ENG 221", "Magnetic circuits (textbook chapter)", 200, None, None, None, "-", "Good", "Commercial textbook chapter. Do NOT publish.")
a("943d54afbbf2516b", EXAM, "ENG 223", "Basic Computer Principles and Systems", 200, 1, "2008/2009", None, "None", "Fair", "University of Ado-Ekiti era.")
a("913e8eef449f75aa", "Textbook page (3rd-party)", "ENG 231", "Engineering drawing: sectional views", 200, None, None, None, "-", "Fair", "Single textbook page.")
a("94f24241f3d4b223", EXAM, "ENG 231", "Engineering Drawing I", 200, 1, "2020/2021 (OCR uncertain)", None, "None", "Poor", "Header largely unreadable by OCR; drawing questions need diagrams.")
a("88dbd2ca4cb7e112", "Textbook (3rd-party)", "ENG 235", "Basic Engineering Thermodynamics (S. 'Tunde Adeyemo)", 200, None, None, None, "-", "Good", "Commercial textbook (59 pp). Do NOT publish.")
a("9679f8f6bec539d9", "Video lecture", "ENG 235", "Lecture video part 1", 200, None, None, None, "-", "-", "Video (42 MB). Not processed: no transcript tooling in scope.")
a("41ef428f97979040", "Video lecture", "ENG 235", "Lecture video part 2", 200, None, None, None, "-", "-", "Video (66 MB). Not processed.")
a("654fa3d54c76013c", "Lecture notes (scanned)", "ENG 261", "Workshop Technology practical material", 200, None, None, None, "-", "Fair", "24 pp.")
a("14ef36f41c4436ff", EXAM, "GEY 202", "Optical Mineralogy", 200, 2, "2022/2023", None, "None", "Good", "")
a("7ddbbdfdf86c796b", EXAM, "GEY 204", "Paleontology", 200, 2, "2022/2023", None, "None", "Fair", "Section A objective + Section B theory.")
a("6dd601a61ec738c7", EXAM, "GEY 206", "Introductory Petrology", 200, 2, "2023/2024", None, "None", "Good", "")

# ---------------- 300 level ----------------
for sha, code, title, sem, ses, q in [
    ("f57789530df92f81", "ACC 313", "Advanced Cost Accounting", 1, "2024/2025", None),
    ("37400d2d80fc6898", "BUS 305", "Human Resources Management", 1, "2024/2025", None),
    ("5b3faa151c02f027", "BUS/MKT/IRP 312", "Research Methodology", 2, "2025/2025 (sic, as printed)", None),
    ("46a8826003832c7e", "BUS 313 / MKT 313 / IRP 313 / IRM 313", "Marketing Management", 1, "2024/2025", None),
    ("83b7c1ea7cbd1cc3", "BUS 317 / MKT 307 / IRP 307", "Business Law", 1, "2021/2022", None),
    ("6ffe7f7cca2fa31d", "BUS 319", "Management Information System I", 1, "2023/2024", None),
    ("f996cdc77af271cb", "BUS 316", "Marketing Research", 2, "2024/2025", None),
    ("8b908b72f1f1b497", "FIN 325", "Financial Management I", 1, "2024/2025", None),
    ("8d2ca7a137de14f4", "FMS 311", "Entrepreneurship Study I", 1, "2023/2024", None),
    ("471a02f6f4a7d42b", "POS 305", "Political Behaviour", 1, "2022/2023", None),
    ("d7c271330a6f7a9d", "POS 311", "Public Administration in Nigeria", 1, "2024/2025", None),
    ("bcff518a9e5d5ee8", "SOC 303", "Methods of Sociological Inquiry", 1, "2023/2024", None),
    ("a8fba41854c719dc", "SOC 305", "Sociology of Knowledge, Science and Technology", 1, "2023/2024", None),
    ("22d7f8d8c2fc1aab", "SOC 309", "Industrial Sociology", 1, None, None),
    ("173aa0dff66bd022", "SOC 311", "Social and Cultural Change", 1, "2023/2024", None),
    ("42ba9880b0d471b0", "SOC 313", "Sociology of Social Work and Social Problem", 1, "2023/2024", 5),
    ("ed17cd0e04e530f9", "SLT 301", "General Laboratory Techniques II", 1, "2022/2023", None),
    ("c56a7e385bcc9c18", "STB 305", "(title not legible)", 1, "2022/2023", None),
    ("b151ca3ec57010b2", "STB 315", "Plant Taxonomy", 1, "2022/2023", None),
    ("7503ba105c3f6c0a", "MCB 311", "(title not captured)", 1, "2015/2016", None),
    ("12cf2ba0ec2cb4db", "MCB 311", "(title not captured)", 1, "2019/2020", None),
    ("250f8b76330620a2", "GEY 302", "Introductory Engineering Geology/Hydrogeology", 2, "2022/2023", None),
    ("10170c3d31ae2b00", "GEY 302 / 304 / 306", "Engineering Geology/Hydrogeology and others", 2, "2020/2021", None),
    ("d3b932b71975aee5", "GEY 310", "Geology of Ore Deposits and Fossil Fuels", 2, "2022/2023", None),
    ("cc71accc1368eb09", "ENG 381", "Engineering Maths (title as printed: 'Engineering Maths IV')", 1, "2022/2023", None),
]:
    a(sha, EXAM, code, title, 300, sem, ses, q, "None (theory)", "Fair", "")
A["8d2ca7a137de14f4"]["notes"] = "FILENAME CONFLICT: file says 'Fin 311' but header reads FMS 311 Entrepreneurship Study I."
A["5b3faa151c02f027"]["notes"] = "Printed session '2025/2025' is ambiguous."
A["42ba9880b0d471b0"]["notes"] = "Header confirmed visually as SOC 313 (OCR misread '113')."
a("f2196183a4c0ab20", EXAM, "AGP 302 and other 300L geophysics", "Magnetic Method in Prospecting and others", 300, 2, "2022/2023", None, "None", "Good", "9-page compilation of geophysics papers.")
a("f346025b34fd5e47", EXAM, "AGP 302", "Magnetic Method in Prospecting", 300, 2, "2022/2023", None, "None", "Good", "DUPLICATE CONTENT: pages identical to first 3 pages of the 9-page geophysics compilation.")
a("1df2be55b07c3704", "Compiled Q&A (typed)", "GEY 314", "(Quaternary geology)", 300, None, "2019/2020/2021", None, "Model answers", "Fair", "Text layer has a font-encoding fault ('a' renders as '(' or '/'). Needs re-OCR.")
a("7b15583e4b993bf0", "Compiled Q&A (typed)", "GEY 314", "(Quaternary geology)", 300, None, "2019/2020/2021", None, "Model answers", "Fair", "DUPLICATE CONTENT of the other GEY 314 Q&A file (same text, different PDF build).")
a("e68d439bd7228e0a", EXAM, "SLT 301", "General Laboratory Techniques II", 300, None, "2020/2021 (OCR uncertain)", None, "None", "Poor", "Very poor scan.")
a("bca1f35fead1d29e", EXAM, "SLT 301", "General Laboratory Techniques", 300, 1, "2024 (filename; header partly legible)", None, "None", "Fair", "")
a("d721e30e5f493b07", EXAM, "STB 313", "Bacteriology", 300, 1, "(not legible)", None, "None", "Poor", "Session text garbled.")
a("5a4ca028df5e3d24", EXAM, "EEE 351", "(not legible)", 300, 1, "2022/2023 (filename)", None, "None", "Unreadable", "OCR could not read header or questions; needs manual inspection.")
a("729893d78afa3cff", EXAM, "ENG 381", "Engineering Mathematics", 300, None, "2021 (filename)", None, "None", "Poor", "Header not legible; questions partly legible.")
a("64984207a74d0d4c", "Exam paper + worked answers", "ENG 382", "Engineering Mathematics IV", 300, 2, "2020/2021", None, "Worked solutions (Engr. Incredible)", "Fair", "")
a("f8f49df20ce8ce64", "Exam paper + worked answers", "ENG 382", "Engineering Mathematics IV", 300, 2, "2021/2022", None, "Worked solutions (Engr. Incredible)", "Fair", "Civil Eng paper.")
a("2e14463365cfb554", "Test + answers", "ENG 382", "Engineering Maths (test)", 300, 2, "2024/2025", None, "Answers", "Fair", "End-of-semester test, Civil Eng.")
a("93b5b02de81867ea", "Handwritten solutions", "ENG 382", "Test solution", 300, 2, "2024/2025", None, "Solutions", "Fair", "")
a("b167f6600b021c5b", "Solutions (encrypted PDF)", "ENG 382", "MBT tutorial solutions", 300, None, "2023/2024", None, "?", "Unreadable", "PDF is password-protected: COULD NOT BE INSPECTED.")
a("c2422bfd71ed21ee", "Lecture notes (scanned)", "ENG 382", "Probability (Akinola)", 300, None, None, None, "-", "Fair", "36 pp; only first 4 pages OCR'd for identification.")
a("132eef0097ad6d27", "Handwritten notes", "ENG 382 (inferred)", "Fourier analysis", 300, None, None, None, "-", "Fair", "56 pp; only first 4 pages OCR'd.")
a("6999e52a3f000d97", "Handwritten notes", "ENG 382 (inferred)", "Laplace transforms", 300, None, None, None, "-", "Fair", "85 pp; only first 4 pages OCR'd.")
a("9ee7c844c8bed6dd", "Textbook (scanned)", "ENG 384", "Engineering law: common law and law of contract", 300, None, None, None, "-", "Good", "126 pp; only first 4 pages OCR'd. Do NOT publish.")
a("f3041021f2b6d213", "Exam paper + worked answers", "MEE 312", "Mechanics of Machines I", 300, 2, "2020/2021", None, "Worked solutions (Engr. Incredible)", "Fair", "")
a("43b57c41cfecd3dd", "Exam paper compilation", "MEB 322 and other Mech 300L", "Mechanical Eng 300L second semester", 300, 2, "2023/2024", None, "None", "Good", "")

# ---------------- 400 level ----------------
for sha, code, title, sem, ses in [
    ("99ad1068db013c79", "BUS 412 / MKT 406", "International Business", 2, "2023/2024"),
    ("ce5ead8eff2a16d1", "BUS 413 / IRP 403 / MKT 403", "Analysis for Business Decision I", 1, "2023/2024"),
    ("31169b575aeb725c", "BUS 415", "Business Social Responsibility", 1, "2023/2024"),
    ("d2a5094a2c06f0b4", "BUS 421", "Project Analysis and Feasibility Study", 1, "2024/2025"),
    ("9d5eb619667c7199", "BUS 429", "Small Scale Business", 1, "2024/2025"),
    ("c2a6d3959e138fc8", "BUS 429", "Small Scale Business", 1, "2024/2025"),
    ("4bb2aaed08dfadad", "CHM 401", "Inorganic Chemistry III", 1, "2022/2023"),
    ("f2bec2b8ae3a9c5f", "CHM 409", "Organometallic Chemistry", 1, "2023/2024"),
    ("fc3cd373819c836e", "CHM 413", "Transition Metal Chemistry", 1, "2023/2024"),
    ("c85b095ca34199c6", "CHM 422", "Physical Organic Chemistry", 2, "2022/2023"),
    ("0e266560b4eb195b", "CHM 435", "Food and Nutrition Chemistry", 1, "2018/2019"),
    ("07455cb5a344c40b", "CHM 435", "Food and Nutritional Chemistry", 1, "2023/2024"),
    ("363539a4d8f18944", "ICH 405", "Chemical Raw Materials", 1, "2023/2024"),
    ("eb3130b4e48a0c9b", "ENT 402", "Organisational Behaviour", 2, "2023/2024"),
    ("fc0d0cabbafdbb99", "ENT 408", "Venture Creation and Growth", 2, "2023/2024"),
    ("910e13b4af998b4a", "FIN 425", "Finance of International Trade", 1, "2022/2023"),
    ("099687742cd9d0e7", "GEY 401 / GEY 403", "Economic/Mining Geology and other", 1, "2021/2022"),
    ("db70ee18fb655ff5", "SOC 401", "Special Problems in Theory Building", 1, "2022/2023"),
    ("2f24ffc733caea79", "SOC 407", "Sociology of the Aged", 1, "2022/2023"),
    ("3c4e709dd0bae309", "SOC 409", "Deviance and Social Control", 1, "2022/2023"),
    ("7b45a224f45b7ffe", "SOC 416", "Sociology of Health and Illness Behaviours", 2, "2023/2024"),
]:
    a(sha, EXAM, code, title, 400, sem, ses, None, "None (theory)", "Fair", "")
A["4bb2aaed08dfadad"]["notes"] = "FILENAME CONFLICT: file says 'CHM 409 2023' but header reads CHM 401 Inorganic Chemistry III."
A["c2a6d3959e138fc8"]["notes"] = "Near-duplicate rescan of the other BUS 429 file (text overlap 87%)."
A["c85b095ca34199c6"]["notes"] = "2022/2023 session paper sat in April/May 2024."

# Rescans of the same paper (different photos), detected by OCR text overlap / identical headers
for sha, of in [("385891ecd7ec8227", "SOC 303"), ("6de9c163e7fb0d66", "SOC 311"), ("56edc6b8dada1b01", "SOC 401"),
                ("fa2858ea435e5ffc", "SOC 407"), ("0343f6e6f2e3b89d", "SOC 407"), ("aae36018ec359fd8", "SOC 409"),
                ("efdd7cd875752ccc", "SOC 309")]:
    a(sha, EXAM, of, None, 400 if of[4] == "4" else 300, 1, None, None, "None (theory)", "Fair", f"DUPLICATE CONTENT: rescan of the main {of} paper.")
for sha in ("a906433efa51d0b6", "c3ab6fe6ca145bc2"):
    a(sha, EXAM, "SOC 309 (probable)", "Industrial Sociology", 300, 1, None, None, "None (theory)", "Poor", "Very blurry rescan; OCR reads 'SOC 301' but title matches SOC 309. Probable duplicate.")
for sha, ses, n in [("88a47ed66af52054", "2024/2025", ""), ("0d0d8602cea2b390", "2024/2025", "Header also says 'TEST'. Possibly the same paper as 'POS 303 PQ 2': compare manually.")]:
    a(sha, EXAM, "POS 303", "Logics and Methods of Political Inquiry", 300, 1, ses, None, "None (theory)", "Fair", n)
a("c094bcff7881cf45", EXAM, "(code not legible)", "Risk Management and Insurance", None, 2, "2023/2024", None, "None (theory)", "Fair", "Filename is a timestamp. Entrepreneurship Unit, Dept of Accounting. Course code and level UNVERIFIED.")
a("2f7ae3231021f9a4", "Examination timetable", None, "100-500L first-semester exam timetable", None, 1, "2025/2026", None, "-", "Good", "Not question content. Useful later for the course catalogue (code-title mapping).")
a("c7c4ca0aa720be8c", "Examination timetable", None, "200-500L first-semester exam timetable", None, 1, "2024 (memo dated April 2025)", None, "-", "Good", "Not question content.")

rows = json.load(open(sys.argv[1])); out = sys.argv[2]
seen = {}; inv = []
for r in rows:
    m = A.get(r["sha"])
    if m is None: raise SystemExit("unannotated: " + r["file"])
    dup_of = seen.get(r["sha"])
    seen.setdefault(r["sha"], r["file"])
    inv.append(dict(file=r["file"], sha=r["sha"], pages=r.get("pages"), size_kb=r["size_kb"], exact_duplicate_of=dup_of, **m))
json.dump(inv, open(os.path.join(out, "inventory.json"), "w"), indent=1, ensure_ascii=False)

def cell(v): return "–" if v in (None, "") else str(v).replace("|", "/")
L = ["# EKSU material inventory", "", f"{len(inv)} files · {len(seen)} unique by content hash. Sorted by level, then course.", "",
     "| Level | Course | Title | Sem | Session | Type | Q | Answer key | Quality | File | Notes |", "|---|---|---|---|---|---|---|---|---|---|---|"]
for x in sorted(inv, key=lambda x: (x["level"] or 999, x["code"] or "~", x["session"] or "", x["file"])):
    notes = (f"EXACT DUPLICATE of '{x['exact_duplicate_of']}'. " if x["exact_duplicate_of"] else "") + x["notes"]
    L.append("| " + " | ".join(cell(v) for v in [x["level"], x["code"], x["title"], x["sem"], x["session"], x["type"], x["q"], x["key"], x["quality"], x["file"], notes]) + " |")
open(os.path.join(out, "INVENTORY.md"), "w").write("\n".join(L) + "\n")
c = collections.Counter(x["level"] for x in inv if not x["exact_duplicate_of"])
print("files", len(inv), "unique", len(seen), "by level (unique)", dict(c))
print("exact dup files", sum(1 for x in inv if x["exact_duplicate_of"]))
print("content dups", sum(1 for x in inv if not x["exact_duplicate_of"] and "DUPLICATE CONTENT" in x["notes"]))
