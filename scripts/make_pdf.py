import re, sys
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
for n,f in [('Arial','arial.ttf'),('Arial-Bold','arialbd.ttf'),('Arial-Italic','ariali.ttf'),('Arial-BoldItalic','arialbi.ttf')]: pdfmetrics.registerFont(TTFont(n,'C:/Windows/Fonts/'+f))
addMapping('Arial',0,0,'Arial');addMapping('Arial',1,0,'Arial-Bold');addMapping('Arial',0,1,'Arial-Italic');addMapping('Arial',1,1,'Arial-BoldItalic')
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, ListFlowable, ListItem

src, out, title, scale = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
fs = 10 * scale
S = {
    'name': ParagraphStyle('n', fontName='Arial-Bold', fontSize=18 * scale, leading=22 * scale, alignment=1),
    'contact': ParagraphStyle('c', fontName='Arial', fontSize=9 * scale, leading=12 * scale, alignment=1, textColor=colors.HexColor('#333333')),
    'h2': ParagraphStyle('h2', fontName='Arial-Bold', fontSize=11 * scale, leading=14 * scale, spaceBefore=7 * scale, textColor=colors.HexColor('#1a3a5c')),
    'h3': ParagraphStyle('h3', fontName='Arial-Bold', fontSize=fs, leading=13 * scale, spaceBefore=4 * scale),
    'body': ParagraphStyle('b', fontName='Arial', fontSize=fs, leading=13 * scale),
    'letter': ParagraphStyle('l', fontName='Arial', fontSize=11, leading=15, spaceAfter=9),
}

def inline(t):
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'(?<!\*)\*(?!\s)(.+?)\*(?!\*)', r'<i>\1</i>', t)
    return t

lines = open(src, encoding='utf-8').read().splitlines()
story, bullets = [], []
is_letter = not any(l.startswith('#') for l in lines)

def flush():
    global bullets
    if bullets:
        bs = ParagraphStyle('bl', parent=S['body'], leftIndent=14, firstLineIndent=-9)
        for b in bullets: story.append(Paragraph('•  ' + b, bs))
        bullets = []

if is_letter:
    paras, cur = [], []
    for l in lines:
        if l.strip(): cur.append(l.strip())
        elif cur: paras.append(cur); cur = []
    if cur: paras.append(cur)
    for p in paras:
        story.append(Paragraph('<br/>'.join(inline(x) for x in p), S['letter']))
else:
    first_after_name = False
    for l in lines:
        if l.startswith('# '):
            story.append(Paragraph(inline(l[2:]), S['name'])); first_after_name = True; continue
        if first_after_name and l.strip():
            story.append(Paragraph(inline(l.strip()), S['contact'])); first_after_name = False; continue
        if l.startswith('## '):
            flush(); story.append(Paragraph(inline(l[3:]).upper(), S['h2']))
            story.append(HRFlowable(width='100%', thickness=0.6, color=colors.HexColor('#1a3a5c'), spaceAfter=3)); continue
        if l.startswith('### '):
            flush(); story.append(Paragraph(inline(l[4:]), S['h3'])); continue
        if l.startswith('- '):
            bullets.append(inline(l[2:])); continue
        if l.strip():
            flush(); story.append(Paragraph(inline(l.strip()), S['body']))
    flush()

m = 0.6 * inch if not is_letter else 0.9 * inch
doc = SimpleDocTemplate(out, pagesize=letter, leftMargin=m, rightMargin=m, topMargin=m, bottomMargin=m, title=title)
doc.build(story)
from pypdf import PdfReader
print(out, 'pages:', len(PdfReader(out).pages))
