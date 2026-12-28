"""Render the ten-page synthesis from the concordance, survey image and Study 22 data.

Requires ReportLab with Pillow WebP support and the fonts listed in README.md.
Run 'python3 -B build.py' in a checkout after 'verify_synthesis.py'.
"""
import csv
import math
import os
from pathlib import Path

from reportlab import rl_config
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fonts
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader

HERE = Path(__file__).resolve().parent
GRAV = HERE.parents[2]/'gravity'
ROOT = 'https://github.com/fielddynamics/research/tree/acb8e486a7422867c1479013a0c8f89b1c307f51/'
STUDIES = ['hexagram-controls', 'trigram-routes', 'tetb-transfer', 'native-transfer',
           'pascal-selection', 'tetrad-comparisons', 'aperture-source']
HISTORY = [
    ('Zhu Xi, Introduction to the Study of the Changes, tr. J. Adler, pp. 64–67',
     'https://www2.kenyon.edu/Depts/Religion/Fac/Adler/Writings/Qimeng-3.pdf#page=67'),
    ('HPM Newsletter 22(2), p. 5, fig. 3. The diagram and its Chinese predecessors',
     'https://math.ntnu.edu.tw/~horng/letter/hpmletter22(2).pdf#page=5'),
    ('University of St Andrews, MacTutor. Zhu Shijie and the transmission of the text',
     'https://mathshistory.st-andrews.ac.uk/Biographies/Zhu_Shijie/'),
    ('University of St Andrews, MacTutor. Blaise Pascal, born 19 June 1623',
     'https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/'),
    ('A. Bréard, Incognito, fig. 2 and notes 32–35. Jiao Xun and the 64 hexagrams',
     'https://journals.sagepub.com/doi/10.1177/20966083251411941'),
    ('Comparison reproduction. See the note on the fourth entry of the penultimate row',
     'https://commons.wikimedia.org/wiki/File:Yanghui_triangle.gif'),
]
with (HERE/'concordance.csv').open(encoding='utf-8') as f:
    rows = list(csv.DictReader(f))
with (GRAV/'aperture-source'/'sampling.csv').open(encoding='utf-8') as f:
    samples = [(float(r['linear_fraction']), float(r['signed_mean_flux_per_GM']))
               for r in csv.DictReader(f)]
font_dir = Path(os.getenv('SYNTHESIS_FONTS', '/usr/share/fonts/truetype'))
for name, file in [('S','IBMPlexSans_400Regular.ttf'), ('B','IBMPlexSans_700Bold.ttf'),
                   ('D','Lora_400Regular.ttf'), ('U','DejaVuSans.ttf')]:
    fonts.registerFont(TTFont(name, str(next(font_dir.rglob(file)))))

W, H = 600, 802
ink, teal, red = '#142F39', '#10665D', '#A84224'
mint, sand, soft = '#DFF0EB', '#F9EADC', '#F5F6F2'
gray, line, white = '#47616A', '#CBDBD7', '#FFFFFF'
rl_config.useA85 = False  # Store compressed binary streams directly.
pdf = canvas.Canvas(str(HERE/'Chinese-Triangle-and-the-I-Ching.pdf'),
                    pagesize=(W, H), invariant=1, pageCompression=1)
pdf.setTitle('320 years before Pascal | The Chinese triangle and the I Ching')
pdf.setAuthor('Field Dynamics Research')
pdf.setCreator('Field Dynamics Research / build.py')
pdf.setDateFormatter(lambda *args: 'D:20261228170000Z')
pdf.setSubject('Gravity Field Dynamics • synthesis of the Pascal note and Studies 16–22')
page = 0


def width(s, font, size):
    return fonts.stringWidth(str(s), font, size)


def text(x, y, s, size=11.5, font='S', col=ink, align='l'):
    s = str(s)
    if any(ord(ch) not in fonts.getFont(font).face.charWidths for ch in s):
        font = 'U'
    assert all(ord(ch) in fonts.getFont(font).face.charWidths for ch in s), (font, s)
    length = width(s, font, size)
    start = x - {'l': 0, 'r': length, 'c': length/2}[align]
    assert start >= 26 and start+length <= 574, (page, x, y, s, length)
    pdf.setFillColor(HexColor(col))
    pdf.setFont(font, size)
    pdf.drawString(start, H-y, s)


def box(x, y, w, h, color, radius=0):
    pdf.setFillColor(HexColor(color))
    pdf.roundRect(x, H-y-h, w, h, radius, fill=1, stroke=0)


def rule(x, y, u, v, color=line, weight=.7):
    pdf.setStrokeColor(HexColor(color))
    pdf.setLineWidth(weight)
    pdf.line(x, H-y, u, H-v)


def para(y, s, x=40, w=520, size=11.8, lead=16.5, color=ink, font='S'):
    if any(ord(ch) not in fonts.getFont(font).face.charWidths for ch in s):
        font = 'U'
    row = ''
    for word in s.split():
        candidate = (row+' '+word).strip()
        if width(candidate, font, size) > w:
            text(x, y, row, size, font, color)
            y += lead
            row = word
        else:
            row = candidate
    text(x, y, row, size, font, color)
    return y+lead


def link(x, y, label, url, size=10.2):
    text(x, y, label, size, 'B', teal)
    w = width(label, 'B', size)
    rule(x, y+2.1, x+w, y+2.1, teal, .4)
    pdf.linkURL(url, (x, H-y-3, x+w, H-y+size), relative=0, thickness=0)


def head(title, section, lead):
    global page
    page += 1
    dest = f'page-{page}'
    pdf.bookmarkPage(dest)
    pdf.addOutlineEntry(title, dest)
    text(40, 32, 'F I E L D   D Y N A M I C S    /    S Y N T H E S I S', 8.3, 'B', teal)
    text(560, 32, section.upper(), 9.2, 'B', gray, 'r')
    rule(40, 43, 560, 43, ink, 1.1)
    text(40, 86, title, 26, 'D')
    return para(114, lead, size=12.55, lead=17.5, color=gray)


def end(y, label, studies=()):
    print('Page', page, 'last block ends at', round(y))
    assert y <= 755, (page, y)
    rule(40, 759, 560, 759)
    text(40, 778, label, 9.2, 'S', gray)
    assert 40+width(label, 'S', 9.2) < 488-48*len(studies), (page, label)
    x = 500
    for num in reversed(studies):
        x -= 48
        link(x, 778, f'Study {num}', ROOT+'research/gravity/'+STUDIES[num-16]+'/', 9.1)
    text(560, 778, f'{page:02d}   /   10', 9.5, 'B', teal, 'r')
    pdf.showPage()


def sub(y, s, x=40):
    text(x, y, s, 15, 'B', teal)
    return y+21


def eq(y, s, size=13.4):
    text(300, y, s, size, 'U', ink, 'c')
    return y+23


def panel(y, heading, body, hot=False):
    size = 11.6
    label = red if hot else teal
    box(40, y, 520, 3, label)
    text(40, y+22, heading, 11.5, 'B', label)
    return para(y+42, body, size=size, lead=16)


def table(y, data, widths, x=40, step=25, size=10.8, hi=(), warm=()):
    for n, row in enumerate(data):
        bg = ink if not n else mint if n in hi else sand if n in warm else soft if n%2 else white
        box(x, y, sum(widths), step, bg)
        dx = x
        for j, (s, w) in enumerate(zip(row, widths)):
            f = 'B' if j == 0 or n == 0 else 'U'
            fs = size if n else size-.4
            assert width(s, f, fs) < w-5, (page, s, w, width(s, f, fs))
            text(dx+8 if not j else dx+w/2, y+step/2+3.6, s, fs, f,
                 white if not n else ink, 'l' if j == 0 else 'c')
            dx += w
        y += step
    rule(x, y, x+sum(widths), y)
    return y+18


def hexagram(x, y, bits):
    for i, bit in enumerate(bits):
        h = y+(5-i)*9.6
        color = teal if i < 3 else red
        if bit == '1':
            box(x, h, 53, 6, color)
        else:
            box(x, h, 22, 6, color)
            box(x+31, h, 22, 6, color)


def grid(y, kind):
    for n in range(8):
        text(68+n*24, y-6, n, 9, 'B', gray, 'c')
        text(48, y+15+n*24, n, 9, 'B', gray, 'r')
    for item in rows:
        bits = item['lines_bottom_up']
        a, b = int(bits[:3], 2), int(bits[3:], 2)
        v = int(item[kind])
        shade = {1: ink, 7:'#306F70', 21:'#92C9C4', 35:mint, 105:red}
        if kind == 'chi':
            shade = {0: '#E7EEED', -1:teal, 1:red}
            label, fg = {-1:'−', 1:'+', 0:''}[v], white
        else:
            label, fg = str(v), (white if v in (1,7,105) else ink)
        box(56+b*24, y+a*24, 23, 23, shade[v], 1)
        text(67.5+b*24, y+15+a*24, label, 12 if kind == 'chi' else 9.25, 'U', fg, 'c')
    text(151, y+207, 'Lower trigram down, upper across', 9.5, 'S', gray, 'c')


# 1. The source as supplied and a numerical reconstruction.
y = head('320 years before Pascal', 'The Chinese triangle and the I Ching',
         'Zhu Shijie included this triangle in his 1303 treatise Siyuan yujian. Blaise Pascal was born in 1623. The date belongs to the treatise. The edition of this reproduction is unknown.')
img = ImageReader(str(HERE/'chinese-triangle.webp'))
dx, dy = img.getSize()
height = 218*dy/dx
pdf.drawImage(img, 40, H-y-height-9, 218, height)
text(149, y+height+25, 'The supplied reproduction, preserved in full', 9.1, 'S', gray, 'c')
text(418, y+24, 'THE SAME ARRAY IN MODERN NUMERALS', 9.6, 'B', teal, 'c')
for n in range(9):
    baseline = y+55+n*28
    if n >= 6:
        box(279, baseline-16, 281, 23, [mint, sand, soft][n-6], 2)
    for k in range(n+1):
        text(420+30*(k-n/2), baseline, math.comb(n, k), 11.8, 'B' if n >= 6 else 'S',
             red if n == 7 else teal if n == 6 else ink, 'c')
para(y+307, 'Start with row zero at the top. In the penultimate row, the fourth entry from the left appears to read 34 in this copy. Addition gives 15 + 20 = 35, the value used throughout.', x=283, w=274, size=10.8, lead=14.6, color=gray)
y = sub(y+height+61, 'A Chinese connection to the hexagrams')
y = para(y, 'The diagram belongs to a tradition associated with Jia Xian and Yang Hui. In 1186 Zhu Xi had grouped changes to a hexagram by the number of changing lines. In the 1790s Jiao Xun explicitly connected the sixth row of the arithmetic triangle to the 64 hexagrams.')
y = panel(y+14, 'Three rows guide the investigation',
          'Row six counts paths. The seventh power locates each path in a tetrahedron. Row eight counts the pairs and triples of trigrams. The question for Gravity Field Dynamics is what the order of those paths can tell us about a field passing through a shared aperture.')
end(y, 'Historical sources are linked on page 10. The mathematical model begins on page 2.')

# 2. Follow the same two words throughout.
y = head('What the number 15 forgets', 'Six line choices',
         'Choose a broken line for a left turn and a solid line for a right turn. Stack each new line above the last. Six turns draw one hexagram. Fifteen paths have exactly two solid lines.')
for x, bits, name, w in [(40, '010001', 'Water below Mountain', '021'),
                         (306, '001010', 'Mountain below Water', '012')]:
    box(x, y+7, 254, 94, soft, 3)
    hexagram(x+15, y+27, bits)
    text(x+82, y+34, name, 11.2, 'B')
    text(x+82, y+55, bits[:3]+'  |  '+bits[3:], 11.7, 'U', gray)
    text(x+82, y+79, 'Paired word   '+w, 11.8, 'B', teal)
y = para(y+124, 'Read from the bottom. The lower trigram is teal, the upper one rust. Interchanging them preserves the line count and changes the address. To see the difference, pair line 1 with 4, line 2 with 5 and line 3 with 6. Each pair names one of four corners.')
y = eq(y+10, '00 → 0         01 → 1         10 → 2         11 → 3')
y = sub(y+8, 'One cube, two tetrahedra')
y = para(y, 'A trigram has three bits. Map each zero to +1 and each one to −1 to get a cube corner. Any two distinct triples of equal parity differ in two places. Their separation is always 2√2. The four odd triples form TetA and the four even triples form TetB in the trigram convention.')
y = para(y+5, 'Now keep the paired word. Separate words with three distinct digits from those with a repeat. Here is the full count, grouped by solid lines.')
counts = [[sum(int(r['solid_lines']) == k and filt(r) for r in rows) for k in range(7)]
          for filt in (lambda r: True, lambda r: r['chi']=='0', lambda r: r['chi']!='0')]
y = table(y+5, [['Solid lines', *range(7), 'Total']]+[[name, *vals, sum(vals)] for name, vals in zip(
    ['All paths', 'Repeated digit', 'Three distinct'], counts)],
    [136]+[46]*7+[62], hi=(3,), step=25)
y = panel(y+4, 'Look again at the two examples',
          'Nine of the fifteen paths have a repeated digit. The other six include both examples above. They agree on the number of solid lines and use the same three corners. What could distinguish the two orders?')
end(y, 'Each bit string is written bottom first. A solid line is 1.', [16])

# 3. Lift the binomial coefficients.
y = head('Why 105 finds the inner shell', 'From two variables to four',
         'Give the three paired digits weights 4, 2 and 1 in that order. Each weight goes to its named corner. The four resulting totals add to seven, which explains the exponent.')
y = eq(y+9, '(x₀ + x₁ + x₂ + x₃)⁷  ≡  (Σ xᵢ⁴)(Σ xᵢ²)(Σ xᵢ)     mod 2')
y = para(y, 'Squaring modulo two removes cross terms. Each of the three factors chooses a corner. The binary expansion of the totals recovers every choice, so exactly 64 terms have odd coefficients. The table gives their original integer coefficients.')
y += 16
grid(y, 'multinomial')
t = table(y, [['Totals', 'Value', '64r²', 'Cells'], ['7 0 0 0', 1,147,4], ['6 1 0 0',7,99,12],
             ['5 2 0 0',21,67,12], ['4 3 0 0',35,51,12], ['4 2 1 0',105,35,24]],
          [86,68,64,64], x=278, size=10.5, step=24, warm=(5,))
para(t, 'Write e for the corner totals. Each TetB cell centre is the weighted sum of its tips divided by eight. Their Gram matrix gives', x=278, w=282, size=10.8, lead=14.5)
text(418, y+221, '64r² = 4 Σ eᵢ² − 49', 12, 'U', teal, 'c')
y = sub(y+254, 'Two tests find the very same 24 addresses')
y = para(y, 'The words 021 and 012 give corner totals (4, 1, 2, 0) and (4, 2, 1, 0). Choose four of seven places and two of the three remaining. The final weight has one place left. Both words give 35 × 3 × 1 = 105, the coefficient of every cell nearest the centre.')
y = para(y+7, 'For an independent test, let a and b be the two three-bit numbers. Colour odd entries of the binomial array C(a,b), then reflect it horizontally, vertically and both ways. An entry is odd when every set bit of b also occurs in a. This excludes 01. The three reflections exclude 11, 00 and 10 in turn. The number of coloured views at a word is exactly the number of unused digits.')
y = eq(y+9, 'One hit   =   three distinct digits   =   coefficient 105   =   smallest radius', 12.6)
end(y, 'The four-variable expansion is the modern extension of the pictured triangle.', [20])

# 4. Orbit and routing counts.
y = head('How 24 becomes four pairs', 'The shared zone and the routes',
         'Start with lower and upper trigrams a and b. Replace them with b and their bitwise exclusive OR. One more turn gives the third pairing. The next brings both trigrams home.')
y = eq(y+10, '(a, b)    →    (b, a XOR b)    →    (a XOR b, a)    →    (a, b)')
y = para(y, 'Only Earth with Earth stays fixed. All other addresses move in triples. For the Heaven mark 111, a word has a repeated digit exactly when a, b or their XOR is 000 or 111. This identifies the 40 shared addresses. The 24 outside this set are the innermost cells in space.')
y = table(y+6, [['Addresses', 'Count', 'Turn orbits', 'Reduced coordinates'],
                ['Shared', 40, '1 + 13', '13'],
                ['Inner shell', 24, '8', '4 sums + 4 differences'],
                ['Together', 64, '22', '21']], [133,72,108,207], step=26, hi=(3,))
y = para(y, 'An invariant amplitude takes one value per orbit. Remove the common direction f = [a = 0] + [b = 0] + [a = b] from the shared sector. It is spread across multiple addresses. Trigram exchange pairs the eight inner orbits, giving four sums and four differences.')
y = eq(y+9, '13 + 4 + 4s  =  17 + 4s      for s = −1, 0, +1      →      13, 17, 21', 12.8)
y = para(y, 'This is the coupling polynomial 1 + sK + K² at K = 4, realized as a trace. The shared projector has rank 13. The signed operation has trace 13 because it has 17 positive directions and four negative ones. Those are distinct measurements.')
y = para(y+4, 'There is a choice here. Sum and difference across a physical contact can give the same 13, 17 and 21 as trigram exchange. Study 18 supplies two inputs on which those choices disagree.')
y = sub(y+13, 'Row eight counts trigrams taken two or three at a time')
y = eq(y+4, '1       8       28       56       70       56       28       8       1')
y = para(y, 'The eight trigrams give 28 unordered channels and 56 unordered triples. Study 17 acts on them by all 56 affine maps x → ax + b over the field of eight elements, with a nonzero. Each input channel visits every output twice. Each starting triple visits every triple exactly once.')
y = para(y+5, 'A map that preserves a triple also fixes its XOR. Move that point to zero. Any nonidentity multiplier cycles the seven nonzero points, so it cannot preserve a triple. This proves the route count for every starting triple.')
end(y, 'The 56 settings require a controlled schedule.', [16,17,18])

# 5. The determinant and the two tests.
y = head('The sign hidden in a count', 'Oriented volume',
         'Return to Water and Mountain. Write the missing corner after each word. The sequence 0213 has one inversion. Its partner 0123 has none. A single exchange has reversed the sign.')
y += 22
grid(y, 'chi')
sub(y+10, 'An orientation for every inner word', x=276)
t = para(y+35, 'For three different digits, call the sign of the completed permutation χ. Set χ to zero on repeats. The twelve negative signs match Study 16’s M sector, the twelve positive signs its partner 2M.', x=276, w=282)
t = para(t+9, 'The order-three turn preserves this sign. Trigram exchange reverses it. The geometry supplies the same answer. For the ordered TetA tips used in Study 20, the signed determinant is', x=276, w=282)
text(418, t+9, 'det(vᵢ, vⱼ, vₖ) = 4χ(i, j, k).', 13, 'U', teal, 'c')
y = sub(max(y+236, t+44), 'Two tests isolate one line in 24 dimensions')
y = para(y, 'Let W apply the same normalized four-by-four Walsh matrix in each of the three slots. Before the read, the contact map L holds the first two digits fixed and sums over the third. Ask which signals remain inside the 24 cells after W and also vanish under direct loading L.')
y = table(y+6, [['Requirement', 'Independent constraints', 'Directions left'],
               ['Only the 24 inner words may be used', 0, 24],
               ['Walsh output vanishes on all 40 others', 20, 4],
               ['Add cancellation at each direct contact', 23, 1]],
          [260,153,107], size=10.6, step=24, hi=(3,))
y = para(y, 'Confinement forces a sign reversal under every exchange of two occupied slots. The four free coefficients correspond to the four possible missing digits. Contact cancellation also reverses the sign on swapping the last digit with the missing one. Those swaps generate every permutation.')
y = panel(y+9, 'The two conditions select a shape',
          'Only multiples of χ pass both tests. Zero is one of those multiples. We still need to explain what could give the shape a nonzero amplitude.')
end(y, 'The volume passes both tests. Both are needed for uniqueness.', [16,20])

# 6. Combine the early note with the independent Study 19 triangle.
y = head('How an invisible signal returns', 'A result from combining the studies',
         'The two records at a shared point cancel in a direct read. Apply one Walsh transform first and a directed triangle appears. We can now see exactly why.')
y = para(y+4, 'The matrix for one slot has +1 in row zero, column zero and on the diagonal, with −1 elsewhere, all divided by two. Its square is the identity. On three slots, Wχ is zero except on the six permutations of 123. There it equals −2χ. The squared norm stays at 24.')
y = eq(y+8, 'χ⁺ = (χ + Wχ) / 2                χ⁻ = (χ − Wχ) / 2')
y = para(y, 'W preserves the first component and reverses the second. As eigenvectors with different eigenvalues of a symmetric matrix, they are perpendicular. Since the inner product of χ and Wχ is −12, their squared norms are 6 and 18. Their contact readings have exactly the same size.')
y = table(y+5, [['Component', 'Squared norm', 'Direct read', 'Walsh first'],
                ['Preserved part  χ⁺',6,'+v','+v'], ['Reversed part  χ⁻',18,'−v','+v'],
                ['Combined pattern  χ',24,0,'2v']], [184,118,105,113], step=27, hi=(3,))
# Directed triangle v. Arrowheads point 1 to 2 to 3 to 1.
pts = [(131, y+10), (194, y+106), (68, y+106)]
for (x1, y1), (x2, y2) in zip(pts, pts[1:]+pts[:1]):
    angle = math.atan2(y2-y1, x2-x1)
    dx, dy = math.cos(angle), math.sin(angle)
    x2, y2 = x2-16*dx, y2-16*dy
    rule(x1+16*dx, y1+16*dy, x2, y2, teal, 2)
    for sign in (-1, 1):
        rule(x2, y2, x2-9*dx+sign*4*dy, y2-9*dy-sign*4*dx, teal, 2)
for n, (x, yy) in enumerate(pts):
    box(x-13, yy-13, 26, 26, mint, 13)
    text(x, yy+4, n+1, 12, 'B', teal, 'c')
text(131, y+77, 'v', 19, 'D', teal, 'c')
sub(y+14, 'The triangle from Study 19', x=241)
t = para(y+38, 'The lateral array v is +1 along the arrows, −1 on their reverses and zero elsewhere. Study 19 built it directly from the 36-site cell. The signal 2v is also the exact load from the Y probe in Study 18.', x=241, w=317)
t = para(t+5, 'The direct readings cancel. Walsh reverses the second reading, making them add. This identity needs no new dynamics.', x=241, w=317)
y = sub(max(y+158,t+18), 'What moves between the chambers?')
y = para(y, 'For the stated preparation, the fraction of this contrast on TetA is sin²(t). At t = π/2 the transfer is complete. All filtered ports stay silent. The full cell has five independent balanced TetB starts with this property. The directed triangle is one example.')
y = para(y+6, 'In a separate driven model the added contrast changes TetA occupation while the outlet flux stays fixed. A change in tile occupation alone cannot identify what went down the throat.')
end(y, 'The signals use the Study 18 loader. All times and amplitudes are in model units.', [18,19])

# 7. A static selection can coexist with a conservation law.
y = head('What selects the signed pattern?', 'The shared aperture',
         'Recognizing a pattern in a readout is harder than identifying it on paper. Reverse the six signs on words beginning with zero. The ordinary direct and Walsh-first loads stay exactly the same.')
y = table(y+6, [['Input', 'Direct load', 'Walsh-first load', 'Walsh leakage'],
                ['Oriented volume',0,24,0], ['Six signs flipped',0,24,12]],
          [164,106,130,120], step=27, warm=(2,))
text(40, y-3, 'The entries are squared norms. The two load vectors agree component by component.', 10, 'S', gray)
y = para(y+21, 'A separate stationary example from Study 20 fails both tests. Under the chosen field-to-word map, an affine field sends 5/8 of its squared norm outside the 24 cells. Geometry alone does not guarantee the required field response.')
y = sub(y+14, 'Three comparisons at one fixed interface')
y = para(y, 'Hold slots 12, 31 and 23 in turn and sum over the remaining slot. The common invisible space falls from 12 dimensions to 4 to 1. Study 21 showed how two reflections at the boundary can cycle these comparisons while the physical sensor stays in place.')
y = eq(y+9, '012   →   201   →   120   →   012')
y = para(y, 'Two other exchanges occur at the same point. They answer different questions about which record we are comparing with 012.')
y = table(y+4, [['Starting word', 'Where the partner lies', 'Partner', 'Slot swap'],
                ['012', 'Adjoining face of the same TetB', '013', '3 and 4'],
                ['012', 'Opposing TetA across this aperture', '210', '1 and 3']],
          [113,242,77,88], step=25, size=10.5)
y = para(y, 'Crossing to TetA reverses the outward normal and interchanges the two tangents. Their effects on the oriented area cancel. Both local calculations agree in a common frame.')
y = panel(y+8, 'Selection still leaves the amplitude free',
          'With strengths u > 0 and 1 and real local coupling g ≠ 0, the signed line is the sole static direction away from 8g² = 3(u + 1). At resonance a second solution appears. In both cases the linear Hamiltonian annihilates the signed vector. Its amplitude is conserved, even when it starts at zero.', True)
end(y, 'The two face records are additional boundary variables in this model.', [20,21,22])

# 8. A dynamic source in the proposed model.
y = head('What gives the mode amplitude?', 'A conditional mechanism',
         'Imagine two equal and opposite amplitudes meeting at one contact. Their average vanishes. Does the pair still use some of the available capacity?')
y = para(y+5, 'Study 22 assigns a local vacancy to each of the twelve contacts. For records on adjoining TetB faces, let s be their mean and d half their difference. A weight η between zero and one measures how strongly the difference consumes capacity.')
y = eq(y+7, 'r² = |s|² + η|d|²          W(r) = −r − log(1 − r)          r < 1', 13.1)
y = para(y, 'The shape of this static cost comes from Proof 27. Its use as a local Hamiltonian energy is a new assumption. Subtracting its quadratic part preserves the linear equation. Every point follows the same rule, with no prescribed pattern of signs.')
y = sub(y+13, 'Start with an empty aperture and a loaded cell')
y = para(y, 'Place the real directional load (1, 0, −1) at each TetB tip. Leave TetA empty and use unit couplings. Let α be the coefficient of χ, so the occupied fraction is proportional to the squared magnitude of α. These are the first terms for positive time.')
y = table(y+7, [['Response law', 'First amplitude', 'Magnitude at t = 0.32'],
                ['Linear or one global vacancy', 'Always zero', '0'],
                ['Local means alone', 'Always zero', '0'],
                ['Both records, full sensitivity', 'i t⁴ / 24', '0.000459'],
                ['Local quartic alternative', 'i t⁵ / 30', '0.000091']],
          [223,131,166], step=26, hi=(3,))
y = para(y, 'For this example the fourth-order coefficient is iη/24. More generally, at positive sensitivity, a real zero-sum triple excites the mode exactly when the three entries are distinct. Exchanging two directions reverses the response. If two entries match, symmetry holds it at zero.')
y = para(y+6, 'Adding the same load on TetA, or reversing the phase of that added load, leaves the leading term unchanged. The directional ordering supplies the asymmetry. Energy and norm are conserved.')
y = panel(y+8, 'How large is the effect?',
          'At time 0.32 the full-sensitivity model places about 0.000063% of the squared norm in the signed mode. This small transfer establishes that the mode can grow from zero. Its long-term occupation remains unknown.')
end(y, 'Here W(r) denotes the vacancy potential. The Walsh transform appears on pages 5–7.', [22])

# 9. Two independent alternative observables.
y = head('What actually crosses the opening?', 'Current, flux and amplitude',
         'A detector can register every one of the 24 signs and still measure zero net transport. Study 22 separates the current on a bond, the flux through a surface and the amplitude of a mode.')
y = sub(y+14, 'A circulation with the exact signs')
y = para(y, 'In a separate two-cell calculation, couple opposite faces by the overlap areas of their tiles. Prepare the three lateral phases 120 degrees apart. One stationary state has current J = (2√3 / 9)χ for unit active amplitudes. On each aperture three currents go each way. At every tile the incoming and outgoing currents balance.')
y = para(y+5, 'Conjugating both waves reverses the circulation. A common phase leaves it unchanged, while the complex amplitude α rotates by that phase. Converting one observable into the other therefore requires an additional phase reference.')
y = sub(y+14, 'A displaced mass and a detector of variable area')
y = para(y, 'A spherical source centred in TetB gives zero signed vertex flux. For a generic small displacement the first term is sixth order. At centre (1/2, 1/4, 0) the sign itself depends on how much of each sector is measured.')
y += 9
left, right, zero, scale = 83, 533, y+130, 470
for v in [0., .1, .2]:
    rule(left, zero-scale*v, right, zero-scale*v, ink if not v else line, .65)
    text(left-9, zero-scale*v+3, f'{v:.1f}', 9.6, 'S', gray, 'r')
for t in (0., .25, .5, .75, 1.):
    text(left+(right-left)*t, zero+30, f'{t:g}', 9.5, 'S', gray, 'c')
text(left, y-1, 'Signed mean flux per unit GM', 10.2, 'B', gray)
for (t, v), (t1, v1) in zip(samples, samples[1:]):
    rule(left+t*(right-left), zero-scale*v, left+t1*(right-left), zero-scale*v1, teal, 1.65)
for t, v in samples:
    x = left+t*(right-left)
    box(x-2.25, zero-scale*v-2.25, 4.5, 4.5, red if .45 <= t <= .50 else teal, 2.25)
text(241, zero-21, 'Zero between 0.45 and 0.50', 10, 'B', red, 'c')
rule(277, zero-17, 293, zero-5, red, .9)
text(308, zero+48, 'Linear fraction of each sector, from its vertex to full coverage', 10.3, 'S', gray, 'c')
y = para(zero+75, 'The vertex result is −0.017400. The whole-sector mean is +0.205816, confirmed independently by solid angles and direct numerical integration. Under the shared boundary variation, the two outward fluxes cancel. A directional detector would have to specify the difference it senses.')
y = panel(y+8, 'What this rules out',
          'Neither a circulating current nor a signed sample of a static field is sufficient evidence of excitation. Only the local evolution on page 8 computes growth of the initially empty aperture mode.')
end(y, 'The curve connects 21 computed samples. The source radius is 1/16 in model units.', [22])

# 10. A test that does not presuppose the desired sign pattern.
y = head('A test at a single contact', 'Synthesis and sources',
         'The historical count led us to two words with the same weight. Their order revealed a sign. We can now ask what physical measurement would tell us whether a contact responds to it.')
y = sub(y+10, 'Compare the cost of two preparations')
y = para(y, 'At one point set the two records to (a, a), then to (a, −a). Keep the magnitude small. Subtract the quadratic energy in each trial. Under the proposed law, the extra cost at one point is')
y = eq(y+6, 'E(r) = 2[2W(r) − r²] = (4/3)r³ + O(r⁴).')
y = para(y, 'For the equal pair r = |a|. For the opposite pair r = √η |a|. Call the limiting ratio of the opposite cost to the equal cost R. Then R determines the onset coefficient for the unit experiment on page 8 without fitting the time evolution.')
y = eq(y+9, 'R = η √η                 α(t) = (i / 24) ∛(R²) t⁴ + O(t⁵)', 13.6)
y = table(y+2, [['Sensitivity η', 'Limiting cost ratio R', 'Onset relative to full strength'],
                ['0',0,0], ['1/4','1/8','1/4'], ['1',1,1]], [131,166,223],
          step=23, hi=(2,), size=10.3)
y = para(y, 'This is a prediction within the local vacancy model. An independent derivation of the two costs from the native action could support or rule out this mechanism. The triangle fixes the address count. The existing theory has yet to fix that energy ratio.')
y = sub(y+13, 'Historical references')
for label, url in HISTORY:
    link(40, y, label, url, 9.95)
    y += 18
y = sub(y+10, 'Mathematical record')
y = para(y, 'The study links on earlier pages point to revision acb8e48. The companion files include the original six-page note, the 64-address table and Python checks for both new identities.', size=11.25, lead=15.3)
link(40, y+3, 'I Ching research', ROOT+'research/exploratory/i-ching/')
link(173, y+3, 'Gravity studies 01–22', ROOT+'research/gravity/')
link(345, y+3, 'Proof 27 and the vacancy cost', ROOT+'proofs/collective-tetrad-settlement/')
end(y+14, 'Field Dynamics Research    /    28 December 2026    /    Studies 16–22')
pdf.save()
