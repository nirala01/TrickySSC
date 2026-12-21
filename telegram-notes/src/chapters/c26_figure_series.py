from lib import *
import math

N_ = "#1F2A44"; O_ = "#F26B1D"


def arrow(a, l=34, cx=50, cy=50, col=N_, w=5):
    """Arrow from the centre pointing at angle a (0 = up, clockwise)."""
    r = math.radians(a); x2, y2 = cx + l * math.sin(r), cy - l * math.cos(r)
    x1, y1 = cx - l * 0.6 * math.sin(r), cy + l * 0.6 * math.cos(r)
    hx1, hy1 = x2 - 12 * math.sin(r - 0.5), y2 + 12 * math.cos(r - 0.5)
    hx2, hy2 = x2 - 12 * math.sin(r + 0.5), y2 + 12 * math.cos(r + 0.5)
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {hx1:.1f},{hy1:.1f} {hx2:.1f},{hy2:.1f}" fill="{col}"/>')


CORNER = [(18, 18), (82, 18), (82, 82), (18, 82)]  # TL, TR, BR, BL


def dot(k, col=O_, r=8):
    x, y = CORNER[k % 4]
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'


def poly(n, r=34, cx=50, cy=52, fill="#fff3ea"):
    pts = " ".join(f"{cx + r * math.sin(2 * math.pi * i / n):.1f},{cy - r * math.cos(2 * math.pi * i / n):.1f}" for i in range(n))
    return f'<polygon points="{pts}" fill="{fill}" stroke="{N_}" stroke-width="4"/>'


def quarters(k):
    """Circle in four parts, quarter k shaded (0 = top-right, clockwise)."""
    s = f'<circle cx="50" cy="50" r="36" fill="#fff" stroke="{N_}" stroke-width="4"/>'
    p = [(50, 14, 86, 50), (86, 50, 50, 86), (50, 86, 14, 50), (14, 50, 50, 14)][k % 4]
    s += f'<path d="M50,50 L{p[0]},{p[1]} A36,36 0 0,1 {p[2]},{p[3]} Z" fill="{O_}"/>'
    s += f'<line x1="14" y1="50" x2="86" y2="50" stroke="{N_}" stroke-width="3"/><line x1="50" y1="14" x2="50" y2="86" stroke="{N_}" stroke-width="3"/>'
    return s


def arrow_dot(a, side):
    """Arrow with a dot beside its tail, on the arrow's left (side=-1) or right (side=1)."""
    r = math.radians(a); px, py = math.cos(r), math.sin(r)  # perpendicular (right of arrow)
    return arrow(a) + f'<circle cx="{50 + side * 20 * px - 14 * math.sin(r):.1f}" cy="{50 + side * 20 * py + 14 * math.cos(r):.1f}" r="7" fill="{O_}"/>'


def shape(kind, x=50, y=50, s=1.0, fill="#fff3ea"):
    if kind == "circle":
        return f'<circle cx="{x}" cy="{y}" r="{22*s}" fill="{fill}" stroke="{N_}" stroke-width="4"/>'
    if kind == "square":
        return f'<rect x="{x-20*s}" y="{y-20*s}" width="{40*s}" height="{40*s}" fill="{fill}" stroke="{N_}" stroke-width="4"/>'
    if kind == "triangle":
        return f'<polygon points="{x},{y-24*s} {x+24*s},{y+18*s} {x-24*s},{y+18*s}" fill="{fill}" stroke="{N_}" stroke-width="4"/>'


def dots(n, y=88):
    xs = {1: [50], 2: [40, 60], 3: [32, 50, 68]}[n]
    return "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{O_}"/>' for x in xs)


def cell(kind, n):
    return shape(kind, 50, 44, 0.9) + dots(n)


Q = '<text x="50" y="66" font-size="44" text-anchor="middle" fill="#F26B1D" font-weight="700">?</text>'

# Example 1: arrow turns 45 degrees clockwise
S1 = svg_frames([arrow(0), arrow(45), arrow(90), arrow(135), "?"], ["1", "2", "3", "4", "5"])
O1 = svg_frames([arrow(225), arrow(180), arrow(90), arrow(0)], ["(a)", "(b)", "(c)", "(d)"], sz=56)
# Example 2: arrow +90 cw, dot one corner anticlockwise
S2 = svg_frames([arrow(0) + dot(0), arrow(90) + dot(3), arrow(180) + dot(2), arrow(270) + dot(1), "?"], ["1", "2", "3", "4", "5"])
O2 = svg_frames([arrow(0) + dot(1), arrow(90) + dot(0), arrow(0) + dot(0), arrow(180) + dot(3)], ["(a)", "(b)", "(c)", "(d)"], sz=56)
# Example 3: sides grow
S3 = svg_frames([poly(3), poly(4), poly(5), poly(6), "?"], ["1", "2", "3", "4", "5"])
O3 = svg_frames([poly(6), poly(8), poly(7), poly(5)], ["(a)", "(b)", "(c)", "(d)"], sz=56)
# Example 4: shaded quarter moves clockwise
S4 = svg_frames([quarters(3), quarters(0), quarters(1), "?"], ["1", "2", "3", "4"])
O4 = svg_frames([quarters(3), quarters(1), quarters(2), quarters(0)], ["(a)", "(b)", "(c)", "(d)"], sz=56)

# Example 5: missing quarter (pattern turns 90 degrees round the centre)
QUAD = (f'<rect x="2" y="2" width="96" height="96" fill="#fff" stroke="{N_}" stroke-width="3"/>'
        f'<line x1="50" y1="2" x2="50" y2="98" stroke="#9aa7b8" stroke-width="1.5" stroke-dasharray="4 3"/>'
        f'<line x1="2" y1="50" x2="98" y2="50" stroke="#9aa7b8" stroke-width="1.5" stroke-dasharray="4 3"/>'
        f'<line x1="2" y1="2" x2="50" y2="50" stroke="{N_}" stroke-width="4"/><circle cx="35" cy="15" r="6" fill="{O_}"/>'
        f'<line x1="98" y1="2" x2="50" y2="50" stroke="{N_}" stroke-width="4"/><circle cx="85" cy="35" r="6" fill="{O_}"/>'
        f'<line x1="2" y1="98" x2="50" y2="50" stroke="{N_}" stroke-width="4"/><circle cx="15" cy="65" r="6" fill="{O_}"/>'
        f'<rect x="52" y="52" width="45" height="45" fill="#fff3ea"/>'
        f'<text x="74" y="84" font-size="30" text-anchor="middle" fill="{O_}" font-weight="700">?</text>')
S5 = svg_frames([QUAD], [""], sz=120)


def qpiece(diag, dx, dy):
    d = '<line x1="4" y1="4" x2="96" y2="96"' if diag == 1 else '<line x1="96" y1="4" x2="4" y2="96"'
    return (f'<rect x="2" y="2" width="96" height="96" fill="#fff" stroke="{N_}" stroke-width="3"/>'
            + d + f' stroke="{N_}" stroke-width="6"/><circle cx="{dx}" cy="{dy}" r="11" fill="{O_}"/>')


O5 = svg_frames([qpiece(1, 70, 30), qpiece(1, 30, 70), qpiece(2, 30, 30), qpiece(2, 70, 70)], ["(a)", "(b)", "(c)", "(d)"], sz=56)
# Example 6: odd figure — dot on the arrow's left in all but one
S6 = svg_frames([arrow_dot(0, -1), arrow_dot(90, -1), arrow_dot(200, 1), arrow_dot(300, -1)], ["(a)", "(b)", "(c)", "(d)"])
# Example 7: analogy — inside/outside swap
S7 = svg_frames([shape("square") + shape("circle", s=0.45), shape("circle") + shape("square", s=0.42),
                 shape("triangle", y=56) + shape("circle", y=60, s=0.35), "?"], ["A", "B", "C", "D"])
O7 = svg_frames([shape("circle") + shape("triangle", y=54, s=0.42), shape("triangle", y=56) + shape("circle", y=60, s=0.35),
                 shape("circle") + shape("square", s=0.42), shape("square") + shape("triangle", y=54, s=0.42)], ["(a)", "(b)", "(c)", "(d)"], sz=56)
# Example 8: 3 x 3 matrix
M = [[("circle", 1), ("square", 2), ("triangle", 3)], [("square", 3), ("triangle", 1), ("circle", 2)], [("triangle", 2), ("circle", 3), None]]


def matrix():
    s = []; c = 64; x0 = 260 - 1.5 * c
    for i, row in enumerate(M):
        for j, v in enumerate(row):
            x, y = x0 + j * c, 6 + i * c
            s.append(f'<rect x="{x}" y="{y}" width="{c}" height="{c}" fill="#fff" stroke="{N_}" stroke-width="1.3"/>')
            inner = cell(*v) if v else Q
            s.append(f'<g transform="translate({x},{y}) scale({c/100})">{inner}</g>')
    return svg_shape("".join(s), 520, 3 * c + 12)


S8 = matrix()
O8 = svg_frames([cell("square", 2), cell("square", 1), cell("circle", 1), cell("triangle", 1)], ["(a)", "(b)", "(c)", "(d)"], sz=56)

# Practice figures
FSHAPE = ('<g stroke="#1F2A44" stroke-width="6" fill="none" stroke-linecap="round"><line x1="34" y1="84" x2="34" y2="18"/>'
          '<line x1="34" y1="18" x2="72" y2="18"/><line x1="34" y1="48" x2="60" y2="48"/></g>')
rot = lambda a: f'<g transform="rotate({a} 50 50)">{FSHAPE}</g>'
P_ODD = svg_frames([rot(0), rot(90), f'<g transform="translate(100,0) scale(-1,1)">{FSHAPE}</g>', rot(180)], ["(a)", "(b)", "(c)", "(d)"], sz=56)
P_SER = svg_frames([quarters(0), quarters(3), quarters(2), "?"], ["1", "2", "3", "4"], sz=56)
P_SER_O = svg_frames([quarters(0), quarters(1), quarters(2), quarters(3)], ["(a)", "(b)", "(c)", "(d)"], sz=48)

MOVES_EN = table(["Change", "What to track", "Example"], [
  ["Rotation", "Angle per step (45°, 90°, 135°) and direction", "Arrow: up → up-right → right (45° clockwise)"],
  ["Movement round corners", "How many corners per step, which way", "Dot: TL → BL → BR → TR (one corner anticlockwise)"],
  ["Adding / removing parts", "Count lines, sides, dots", "3, 4, 5, 6 sides → 7"],
  ["Shading", "Which part is shaded, how it moves", "Shaded quarter moves one place clockwise"],
  ["Alternate figures", "Figures 1, 3, 5 and 2, 4, 6 follow separate rules", "Big figure turns; small figure swaps sides"]])
MOVES_HI = table(["बदलाव", "क्या देखें", "उदाहरण"], [
  ["घुमाव", "हर चरण का कोण (45°, 90°, 135°) और दिशा", "तीर: ऊपर → ऊपर-दाएँ → दाएँ (45° दक्षिणावर्त)"],
  ["कोनों में चलना", "हर चरण में कितने कोने, किस ओर", "बिंदु: ऊपर-बाएँ → नीचे-बाएँ → नीचे-दाएँ → ऊपर-दाएँ (एक कोना वामावर्त)"],
  ["भाग जुड़ना / घटना", "रेखाएँ, भुजाएँ, बिंदु गिनिए", "3, 4, 5, 6 भुजाएँ → 7"],
  ["छायांकन", "कौन-सा भाग रंगा है, कैसे खिसकता है", "रंगा चौथाई भाग एक स्थान दक्षिणावर्त"],
  ["एकांतर आकृतियाँ", "आकृति 1, 3, 5 और 2, 4, 6 अलग नियम पर", "बड़ी आकृति घूमती है; छोटी आकृति ओर बदलती है"]])

EN = f"""
{box("key","Where it comes","<b>SSC CGL / CHSL:</b> 2–3 picture questions in every Tier 1 shift — figure series, completing a figure, odd figure out and figure analogy. "
 "<b>UP Police Constable:</b> 79 questions in 21 papers (2018–2026), about <b>4 per paper</b> — the most common non-verbal chapter there. "
 "<b>UP Police SI:</b> 46 questions in 27 papers (2021 and 2026), about <b>2 per paper</b> — figure series and figure completion. "
 "Target time: <b>20–40 seconds per question</b>.")}

<h2>1. How to attack any figure question</h2>
{steps(["List the <b>elements</b> in the figure: arrow, dot, line, shaded part, small shape.",
        "Track <b>one element at a time</b> across the figures. Write its change in a word: '+45° cw', 'one corner acw', '+1 side'.",
        "Check every element — the answer must satisfy <b>all</b> of them.",
        "Use options early: cut every option that breaks one rule.",
        "If nothing changes step by step, try alternate figures (1, 3, 5 and 2, 4, 6)."])}
{MOVES_EN}
{box("trick","Angles in one look","45° = one-eighth turn (to the next diagonal), 90° = quarter turn, 135° = three-eighths, 180° = half turn. Clockwise ↻ = the way clock hands move.")}

<h2>2. Type 1 — Figure series</h2>
{ul(["Most series use rotation, movement round the corners, or adding a part each step.",
     "Two or more elements usually follow <b>different</b> rules (the arrow turns, the dot moves).",
     "When the angle grows (45°, 90°, 135°…), count it like a number series.",
     "After four quarter turns an element is back where it started — use this to jump ahead."])}
{box("trap","Trap","An option often gets one element right and the other wrong. Check every element before you mark.")}

<h2>3. Type 2 — Figure completion (missing part)</h2>
{ul(["The full figure is usually <b>symmetric</b>: a mirror (left–right or up–down) or a turn round the centre.",
     "Find how one quarter becomes the next (mirror or 90° turn) and apply the same to the missing quarter.",
     "Check lines first (which diagonal), then small marks (dots, shading)."])}

<h2>4. Type 3 — Odd figure out</h2>
{ul(["Figures that are the <b>same figure turned</b> belong together. A <b>mirror image</b> of them is the odd one.",
     "Other bases: number of lines, sides or dots; inside/outside position; direction of an arrow compared with another mark."])}

<h2>5. Type 4 — Figure analogy</h2>
{ul(["Find what changes from A to B (turn, mirror, swap inside/outside, add a part) and apply the same change to C.",
     "Check the size and shading too — the change is usually the same in every detail."])}

<h2>6. Type 5 — Figure matrix (3 × 3)</h2>
{ul(["Each row (and column) often contains every shape once and every count once (like a Sudoku).",
     "Read the row with the missing cell: which shape and which count are not used yet?"])}

<h2>7. Type 6 — Forming a figure from pieces</h2>
{ul(["Count the pieces and the total area; a square made of pieces must have equal sides.",
     "Match long edges first, then corners. A piece that can't fit anywhere is the answer to 'which piece is not needed'."])}

<div class="keep"><h2>Common traps</h2>
{table(["Trap", "How to avoid it"], [
  ["Following only one element", "Write a rule for every element"],
  ["Clockwise vs anticlockwise", "Mark the direction with an arrow on paper"],
  ["Mirror taken as a turn", "A turned figure is alike; a mirrored one is odd"],
  ["Counting steps wrongly", "Figure 5 is 4 steps after figure 1"],
  ["Ignoring alternate figures", "Try 1-3-5 and 2-4-6 when nothing fits"]])}</div>

<h2>Solved examples</h2>
<div class="keep">{box("key","Example 1 — Rotation","Which figure comes next?")}
{S1}{O1}
<p>The arrow turns 45° clockwise each step: up, up-right, right, down-right → <b>down</b>. Answer: <b>(b)</b>.</p></div>
<div class="keep">{box("key","Example 2 — Two elements","Which figure comes next?")}
{S2}{O2}
<p>Arrow: 90° clockwise each step → after left it points up. Dot: one corner anticlockwise (top-left → bottom-left → bottom-right → top-right) → back to top-left. Only <b>(c)</b> has both.</p></div>
<div class="keep">{box("key","Example 3 — Adding a part","Which figure comes next?")}
{S3}{O3}
<p>Sides grow by one: 3, 4, 5, 6 → 7 (heptagon). Answer: <b>(c)</b>.</p></div>
<div class="keep">{box("key","Example 4 — Shading","Which figure comes next?")}
{S4}{O4}
<p>The shaded quarter moves one place clockwise: top-left → top-right → bottom-right → <b>bottom-left</b>. Answer: <b>(c)</b>.</p></div>
<div class="keep">{box("key","Example 5 — Missing quarter","Which piece completes the figure?")}
{S5}{O5}
<p>Each quarter is the one before it turned 90° clockwise round the centre (top-left → top-right → bottom-right → bottom-left). The bottom-right quarter must have its line from the centre to its outer corner, with the dot in its lower-left part. Answer: <b>(b)</b>.</p></div>
<div class="keep">{box("key","Example 6 — Odd figure","Which figure is different?")}
{S6}
<p>In (a), (b) and (d) the dot sits on the <b>left</b> of the arrow (seen in the arrow's direction). In (c) it is on the right. Answer: <b>(c)</b>.</p></div>
<div class="keep">{box("key","Example 7 — Analogy","A is to B as C is to ?")}
{S7}{O7}
<p>The outer and inner shapes swap: square with circle inside → circle with square inside. So triangle with circle inside → circle with triangle inside. Answer: <b>(a)</b>.</p></div>
<div class="keep">{box("key","Example 8 — Matrix","Which figure fills the empty cell?")}
{S8}{O8}
<p>Every row and column has a circle, a square and a triangle, and 1, 2 and 3 dots. Row 3 still needs a square with 1 dot. Answer: <b>(b)</b>.</p></div>

<h2 class="pb">Practice questions</h2>
{practice([
 f"Which figure is the odd one out?{P_ODD}",
 f"Which figure comes next?{P_SER}{P_SER_O}",
 "An arrow points up (North) and turns 45° clockwise in every figure. Where does it point in the 6th figure?",
 "A dot starts in the top-left corner and moves one corner clockwise each step. Where is it in the 10th figure?",
 "The number of lines in a series is 1, 3, 6, 10. How many lines in the next figure?",
 "A big arrow turns 90° clockwise and a small arrow 45° anticlockwise each step. Both start pointing up. Where do they point after 4 steps?",
 "In a 3 × 3 figure matrix, each row has 1, 2 and 3 dots once. Row 3 has 3 dots and 1 dot. How many dots in its missing cell?",
 "In a figure series, figures 1, 3, 5 show a star moving one corner clockwise and figures 2, 4 show a circle that does not move. What is figure 6?"],
 "Answers:", ["(c) — it is a mirror image; the others are the same figure turned", "(b) — the shaded quarter moves one place anticlockwise",
              "South-West (5 × 45° = 225°)", "Top-right (9 moves; 9 = 8 + 1)", "15 (+2, +3, +4, +5)", "Big: up again (360°); small: down (180°)", "2",
              "The same circle (even figures don't change)"])}

<h2>Time strategy</h2>
{ul(["Give a figure question 20–40 seconds. If no rule appears in 30 seconds, eliminate options that break the clearest rule and choose from the rest.",
     "Track elements in a fixed order (big shape → arrow → dot → shading) so you never miss one.",
     "Practise with drawn papers — speed comes from seeing turns at a glance."])}
"""

HI = f"""
{box("key","कहाँ आता है","<b>SSC CGL / CHSL:</b> हर Tier 1 शिफ्ट में 2–3 चित्र वाले प्रश्न — आकृति श्रेणी, आकृति पूरी करना, विषम आकृति और आकृति सादृश्यता। "
 "<b>UP पुलिस कांस्टेबल:</b> 21 पेपर (2018–2026) में 79 प्रश्न, लगभग <b>हर पेपर में 4</b> — वहाँ का सबसे आम अशाब्दिक अध्याय। "
 "<b>UP पुलिस SI:</b> 27 पेपर (2021 और 2026) में 46 प्रश्न, लगभग <b>हर पेपर में 2</b> — आकृति श्रेणी और आकृति पूर्ति। "
 "लक्ष्य समय: <b>हर प्रश्न 20–40 सेकंड</b>।")}

<h2>1. किसी भी आकृति प्रश्न को कैसे हल करें</h2>
{steps(["आकृति के <b>तत्व</b> लिखिए: तीर, बिंदु, रेखा, रंगा भाग, छोटी आकृति।",
        "आकृतियों में <b>एक समय में एक तत्व</b> देखिए। उसका बदलाव एक शब्द में लिखिए: '+45° दक्षिणावर्त', 'एक कोना वामावर्त', '+1 भुजा'।",
        "हर तत्व जाँचिए — उत्तर <b>सभी</b> नियमों पर खरा उतरना चाहिए।",
        "विकल्प जल्दी लगाइए: जो विकल्प एक भी नियम तोड़े उसे काटिए।",
        "यदि चरण-दर-चरण कुछ न बदले, तो एकांतर आकृतियाँ (1, 3, 5 और 2, 4, 6) देखिए।"])}
{MOVES_HI}
{box("trick","कोण एक नज़र में","45° = आठवाँ भाग (अगले विकर्ण तक), 90° = चौथाई चक्कर, 135° = तीन-आठवाँ, 180° = आधा चक्कर। दक्षिणावर्त ↻ = घड़ी की सुइयों की दिशा।")}

<h2>2. प्रकार 1 — आकृति श्रेणी</h2>
{ul(["ज़्यादातर श्रेणियों में घुमाव, कोनों में चलना, या हर चरण में एक भाग जुड़ना होता है।",
     "दो या अधिक तत्व आमतौर पर <b>अलग</b> नियम पर चलते हैं (तीर घूमता है, बिंदु चलता है)।",
     "जब कोण बढ़ता जाए (45°, 90°, 135°…), तो उसे संख्या श्रेणी की तरह गिनिए।",
     "चार चौथाई चक्करों के बाद तत्व वापस शुरुआत पर आ जाता है — आगे छलांग लगाने में इसका उपयोग कीजिए।"])}
{box("trap","जाल","अक्सर किसी विकल्प में एक तत्व सही और दूसरा गलत होता है। मार्क करने से पहले हर तत्व जाँचिए।")}

<h2>3. प्रकार 2 — आकृति पूर्ति (लुप्त भाग)</h2>
{ul(["पूरी आकृति आमतौर पर <b>सममित</b> होती है: दर्पण (बाएँ–दाएँ या ऊपर–नीचे) या केंद्र के चारों ओर घुमाव।",
     "देखिए एक चौथाई भाग अगले में कैसे बदलता है (दर्पण या 90° घुमाव) और वही लुप्त भाग पर लगाइए।",
     "पहले रेखाएँ जाँचिए (कौन-सा विकर्ण), फिर छोटे निशान (बिंदु, छायांकन)।"])}

<h2>4. प्रकार 3 — विषम आकृति</h2>
{ul(["जो आकृतियाँ <b>एक ही आकृति को घुमाकर</b> बनी हैं, वे एक समूह हैं। उनका <b>दर्पण प्रतिबिंब</b> विषम होता है।",
     "अन्य आधार: रेखाओं, भुजाओं या बिंदुओं की संख्या; अंदर/बाहर की स्थिति; किसी दूसरे निशान की तुलना में तीर की दिशा।"])}

<h2>5. प्रकार 4 — आकृति सादृश्यता</h2>
{ul(["A से B में क्या बदला (घुमाव, दर्पण, अंदर/बाहर की अदला-बदली, एक भाग जुड़ा) देखिए और वही बदलाव C पर लगाइए।",
     "आकार और छायांकन भी जाँचिए — बदलाव आमतौर पर हर विवरण में एक-सा होता है।"])}

<h2>6. प्रकार 5 — आकृति आव्यूह (3 × 3)</h2>
{ul(["हर पंक्ति (और स्तंभ) में अक्सर हर आकृति एक बार और हर संख्या एक बार होती है (सुडोकू जैसा)।",
     "लुप्त खाने वाली पंक्ति पढ़िए: कौन-सी आकृति और कौन-सी संख्या अभी नहीं आई?"])}

<h2>7. प्रकार 6 — टुकड़ों से आकृति बनाना</h2>
{ul(["टुकड़े और कुल क्षेत्रफल गिनिए; टुकड़ों से बने वर्ग की सभी भुजाएँ बराबर होनी चाहिए।",
     "पहले लंबे किनारे मिलाइए, फिर कोने। जो टुकड़ा कहीं फिट न हो, वही 'किस टुकड़े की ज़रूरत नहीं' का उत्तर है।"])}

<div class="keep"><h2>आम जाल</h2>
{table(["जाल", "कैसे बचें"], [
  ["केवल एक तत्व देखना", "हर तत्व का नियम लिखिए"],
  ["दक्षिणावर्त बनाम वामावर्त", "कागज़ पर तीर से दिशा चिह्नित कीजिए"],
  ["दर्पण को घुमाव मानना", "घुमाई आकृति समान है; दर्पण वाली विषम"],
  ["चरण गलत गिनना", "आकृति 5, आकृति 1 के 4 चरण बाद है"],
  ["एकांतर आकृतियाँ अनदेखी", "कुछ न बैठे तो 1-3-5 और 2-4-6 देखिए"]])}</div>

<h2>हल उदाहरण</h2>
<div class="keep">{box("key","उदाहरण 1 — घुमाव","अगली आकृति कौन-सी है?")}
{S1}{O1}
<p>तीर हर चरण में 45° दक्षिणावर्त घूमता है: ऊपर, ऊपर-दाएँ, दाएँ, नीचे-दाएँ → <b>नीचे</b>। उत्तर: <b>(b)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 2 — दो तत्व","अगली आकृति कौन-सी है?")}
{S2}{O2}
<p>तीर: हर चरण 90° दक्षिणावर्त → बाएँ के बाद ऊपर। बिंदु: एक कोना वामावर्त (ऊपर-बाएँ → नीचे-बाएँ → नीचे-दाएँ → ऊपर-दाएँ) → फिर ऊपर-बाएँ। दोनों केवल <b>(c)</b> में हैं।</p></div>
<div class="keep">{box("key","उदाहरण 3 — भाग जुड़ना","अगली आकृति कौन-सी है?")}
{S3}{O3}
<p>भुजाएँ एक-एक बढ़ती हैं: 3, 4, 5, 6 → 7 (सप्तभुज)। उत्तर: <b>(c)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 4 — छायांकन","अगली आकृति कौन-सी है?")}
{S4}{O4}
<p>रंगा चौथाई भाग एक स्थान दक्षिणावर्त खिसकता है: ऊपर-बाएँ → ऊपर-दाएँ → नीचे-दाएँ → <b>नीचे-बाएँ</b>। उत्तर: <b>(c)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 5 — लुप्त चौथाई","कौन-सा टुकड़ा आकृति पूरी करता है?")}
{S5}{O5}
<p>हर चौथाई पिछले को केंद्र के चारों ओर 90° दक्षिणावर्त घुमाकर बना है (ऊपर-बाएँ → ऊपर-दाएँ → नीचे-दाएँ → नीचे-बाएँ)। नीचे-दाएँ भाग में रेखा केंद्र से उसके बाहरी कोने तक होगी और बिंदु उसके निचले-बाएँ भाग में। उत्तर: <b>(b)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 6 — विषम आकृति","कौन-सी आकृति अलग है?")}
{S6}
<p>(a), (b) और (d) में बिंदु तीर के <b>बाईं</b> ओर है (तीर की दिशा में देखने पर)। (c) में वह दाईं ओर है। उत्तर: <b>(c)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 7 — सादृश्यता","A का B से वही संबंध है जो C का ? से")}
{S7}{O7}
<p>बाहरी और भीतरी आकृतियाँ अदला-बदली होती हैं: वृत्त वाला वर्ग → वर्ग वाला वृत्त। तो वृत्त वाला त्रिभुज → त्रिभुज वाला वृत्त। उत्तर: <b>(a)</b>।</p></div>
<div class="keep">{box("key","उदाहरण 8 — आव्यूह","खाली खाने में कौन-सी आकृति आएगी?")}
{S8}{O8}
<p>हर पंक्ति और स्तंभ में वृत्त, वर्ग और त्रिभुज, तथा 1, 2 और 3 बिंदु हैं। पंक्ति 3 में अभी 1 बिंदु वाला वर्ग चाहिए। उत्तर: <b>(b)</b>।</p></div>

<h2 class="pb">अभ्यास प्रश्न</h2>
{practice([
 f"कौन-सी आकृति विषम है?{P_ODD}",
 f"अगली आकृति कौन-सी है?{P_SER}{P_SER_O}",
 "एक तीर ऊपर (उत्तर) की ओर है और हर आकृति में 45° दक्षिणावर्त घूमता है। 6वीं आकृति में वह किस ओर होगा?",
 "एक बिंदु ऊपर-बाएँ कोने से शुरू होकर हर चरण में एक कोना दक्षिणावर्त चलता है। 10वीं आकृति में वह कहाँ होगा?",
 "एक श्रेणी में रेखाओं की संख्या 1, 3, 6, 10 है। अगली आकृति में कितनी रेखाएँ होंगी?",
 "बड़ा तीर हर चरण में 90° दक्षिणावर्त और छोटा तीर 45° वामावर्त घूमता है। दोनों ऊपर से शुरू होते हैं। 4 चरणों के बाद वे किस ओर होंगे?",
 "3 × 3 आकृति आव्यूह की हर पंक्ति में 1, 2 और 3 बिंदु एक-एक बार हैं। पंक्ति 3 में 3 बिंदु और 1 बिंदु हैं। लुप्त खाने में कितने बिंदु होंगे?",
 "एक आकृति श्रेणी में आकृति 1, 3, 5 में तारा एक कोना दक्षिणावर्त चलता है और आकृति 2, 4 में एक वृत्त है जो नहीं हिलता। आकृति 6 क्या होगी?"],
 "उत्तर:", ["(c) — यह दर्पण प्रतिबिंब है; बाकी एक ही आकृति को घुमाकर बनी हैं", "(b) — रंगा चौथाई एक स्थान वामावर्त खिसकता है",
             "दक्षिण-पश्चिम (5 × 45° = 225°)", "ऊपर-दाएँ (9 चाल; 9 = 8 + 1)", "15 (+2, +3, +4, +5)", "बड़ा: फिर ऊपर (360°); छोटा: नीचे (180°)", "2",
             "वही वृत्त (सम आकृतियाँ नहीं बदलतीं)"])}

<h2>समय रणनीति</h2>
{ul(["आकृति प्रश्न को 20–40 सेकंड दीजिए। 30 सेकंड में नियम न दिखे, तो सबसे साफ़ नियम तोड़ने वाले विकल्प काटिए और बचे में से चुनिए।",
     "तत्वों को एक तय क्रम में देखिए (बड़ी आकृति → तीर → बिंदु → छायांकन), ताकि कोई छूटे नहीं।",
     "चित्र वाले पेपर से अभ्यास कीजिए — घुमाव एक नज़र में पहचानने से ही गति आती है।"])}
"""

CHAPTER = {
  "slug": "figure-series", "subject": "reasoning",
  "title": {"en": "Figure Series and Completion — Tricky Notes", "hi": "आकृति श्रेणी और पूर्ति — ट्रिकी नोट्स"},
  "sub": {"en": "Figure series, missing parts, odd figure out, figure analogy, figure matrix and forming figures from pieces — rules, traps, solved examples and practice",
          "hi": "आकृति श्रेणी, लुप्त भाग, विषम आकृति, आकृति सादृश्यता, आकृति आव्यूह और टुकड़ों से आकृति — नियम, जाल, हल उदाहरण और अभ्यास"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-figure-series-classification-analogy-questions.html",
  "notes": "figure-series-notes.html", "hub": {"section": "reasoning", "name": "Figure Series & Completion", "icon": "🔷"},
  "caption": {
    "en": ["Track one element at a time: arrow, dot, line, shading",
           "45° = next diagonal · 90° = quarter turn",
           "Turned figures are alike — the mirror one is odd",
           "Nothing fits? Check figures 1-3-5 and 2-4-6"],
    "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "An arrow points North and turns 90° clockwise in each figure. Where does it point in the 4th figure?",
           "hi": "एक तीर उत्तर की ओर है और हर आकृति में 90° दक्षिणावर्त घूमता है। चौथी आकृति में वह किस ओर होगा?"},
     "o": ["North", "East", "South", "West"], "a": 3, "e": "Three turns of 90° = 270° clockwise from North = West."},
    {"q": {"en": "A dot starts top-left and moves one corner clockwise each step. Where is it in the 5th figure?",
           "hi": "एक बिंदु ऊपर-बाएँ से शुरू होकर हर चरण में एक कोना दक्षिणावर्त चलता है। 5वीं आकृति में वह कहाँ होगा?"},
     "o": ["Top-left", "Top-right", "Bottom-right", "Bottom-left"], "a": 0, "e": "4 moves = one full round, so it is back at top-left."},
    {"q": {"en": "Three figures are the same shape turned; the fourth is its mirror image. The fourth is…",
           "hi": "तीन आकृतियाँ एक ही आकृति को घुमाकर बनी हैं; चौथी उसका दर्पण प्रतिबिंब है। चौथी आकृति…"},
     "o": ["Same as the others", "The odd one", "Also a turned copy", "Cannot be said"], "a": 1, "e": "Turning keeps a figure the same; a mirror image is a different figure."}],
}
