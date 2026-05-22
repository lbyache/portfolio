from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT

TEXT = HexColor('#2d3435')
TEXT_VARIANT = HexColor('#63696a')
ACCENT_LILAC = HexColor('#e9def5')
ACCENT_LILAC_DARK = HexColor('#9b7fb8')
LINK_COLOR = HexColor('#6b4fa0')

output_path = '/Users/lbyache/Documents/repositorios/portfolio/public/cv-laura-yachelini.pdf'

doc = SimpleDocTemplate(
    output_path,
    pagesize=letter,
    topMargin=0.55*inch,
    bottomMargin=0.45*inch,
    leftMargin=0.85*inch,
    rightMargin=0.85*inch,
    title='CV - Laura Belén Yachelini',
    author='Laura Belén Yachelini'
)

def add_accent_bar(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(ACCENT_LILAC)
    canvas.rect(0.55*inch, 0.45*inch, 3, doc.height, fill=1, stroke=0)
    canvas.restoreState()

def add_footer(canvas, doc):
    add_accent_bar(canvas, doc)
    
    canvas.saveState()
    y = doc.bottomMargin + 0.2*inch
    x = doc.leftMargin
    
    links = [
        ('Portfolio', 'https://laurayachelini.dev'),
        ('LinkedIn', 'https://linkedin.com/in/lauyache'),
        ('GitHub', 'https://github.com/LauYache'),
        ('lbyachelini@gmail.com', 'mailto:lbyachelini@gmail.com'),
        ('+54 9 11 6537-5752', 'tel:+5491165375752'),
    ]
    
    canvas.setFont('Courier', 8.5)
    canvas.setFillColor(LINK_COLOR)
    
    for i, (label, url) in enumerate(links):
        w = canvas.stringWidth(label, 'Courier', 8)
        canvas.drawString(x, y, label)
        canvas.linkURL(url, (x, y - 2, x + w, y + 9), thickness=0.5, color=LINK_COLOR)
        x += w + 18
    
    canvas.restoreState()

def on_page(canvas, doc):
    add_footer(canvas, doc)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name='Name',
    fontName='Helvetica',
    fontSize=26,
    leading=30,
    textColor=TEXT,
    spaceAfter=2
))

styles.add(ParagraphStyle(
    name='Headline',
    fontName='Helvetica',
    fontSize=11,
    leading=14,
    textColor=ACCENT_LILAC_DARK,
    spaceAfter=2
))

styles.add(ParagraphStyle(
    name='SectionTitle',
    fontName='Helvetica-Bold',
    fontSize=9.5,
    leading=13,
    textColor=ACCENT_LILAC_DARK,
    spaceBefore=12,
    spaceAfter=5,
    letterSpacing=1.5
))

styles.add(ParagraphStyle(
    name='BodyVar',
    fontName='Helvetica',
    fontSize=9.5,
    leading=13,
    textColor=TEXT_VARIANT,
    spaceAfter=3
))

styles.add(ParagraphStyle(
    name='Mono',
    fontName='Courier',
    fontSize=8.5,
    leading=11,
    textColor=TEXT_VARIANT,
    spaceAfter=2
))

styles.add(ParagraphStyle(
    name='JobTitle',
    fontName='Helvetica-Bold',
    fontSize=10.5,
    leading=14,
    textColor=TEXT,
    spaceAfter=1
))

styles.add(ParagraphStyle(
    name='Company',
    fontName='Courier',
    fontSize=9,
    leading=12,
    textColor=TEXT_VARIANT,
    spaceAfter=3
))

styles.add(ParagraphStyle(
    name='Period',
    fontName='Courier',
    fontSize=8.5,
    leading=12,
    textColor=ACCENT_LILAC_DARK,
    alignment=TA_RIGHT,
    spaceAfter=2
))

story = []

# Header
story.append(Paragraph('Laura Belén Yachelini', styles['Name']))
story.append(Paragraph('Software Developer | Systems Analyst Student', styles['Headline']))
story.append(Spacer(1, 3))
story.append(HRFlowable(width='100%', thickness=1.5, color=ACCENT_LILAC, spaceAfter=4, spaceBefore=3))

# About
story.append(Paragraph('SOBRE MÍ', styles['SectionTitle']))
story.append(Paragraph(
    'Desarrolladora de software y estudiante de Analista de Sistemas con experiencia en desarrollo .NET, '
    'automatización de procesos y soluciones empresariales. Actualmente trabajo desarrollando aplicaciones '
    'en C# y .NET, colaborando en implementación de funcionalidades y mejora continua de sistemas. '
    'Me interesa especialmente backend development, automatización e integración de tecnología orientada a negocio.',
    styles['BodyVar']
))

# Experience
story.append(Paragraph('EXPERIENCIA', styles['SectionTitle']))

jobs = [
    {
        'title': 'Desarrolladora C# .NET',
        'company': 'Axoft — Argentina',
        'period': '2025 — Actualidad',
        'desc': 'Desarrollar y mantener aplicaciones empresariales utilizando C# y .NET. '
                'Implementar nuevas funcionalidades, resolver incidencias y mejorar continuamente '
                'sistemas internos trabajando bajo metodologías ágiles.'
    },
    {
        'title': 'Docente Desarrollo Web',
        'company': 'Escuela Da Vinci',
        'period': '2024 — Actualidad',
        'desc': 'Dictar clases de desarrollo web cubriendo HTML, CSS, JavaScript y Bootstrap. '
                'Diseñar material didáctico, guiar proyectos prácticos y evaluar el progreso de estudiantes '
                'en la construcción de sitios web funcionales y responsive.'
    },
    {
        'title': 'Legal Tech Counsel',
        'company': 'DHL Express',
        'period': '2018 — 2023',
        'desc': 'Automatizar procesos internos con Power Platform. Actuar como nexo técnico entre el área legal '
                'y la implementación de software. Elaborar y revisar contratos comerciales.'
    },
]

for job in jobs:
    header = Table([
        [Paragraph(job['title'], styles['JobTitle']),
         Paragraph(job['period'], styles['Period'])]
    ], colWidths=[4.2*inch, 1.8*inch])
    header.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ]))
    story.append(header)
    story.append(Paragraph(job['company'], styles['Company']))
    story.append(Paragraph(job['desc'], styles['BodyVar']))
    story.append(Spacer(1, 3))

# Skills
story.append(Paragraph('TECNOLOGÍAS', styles['SectionTitle']))

skills_table = Table([
    [Paragraph('Lenguajes:', styles['Mono']), Paragraph('C#, .NET, SQL, JavaScript, HTML, CSS', styles['BodyVar'])],
    [Paragraph('Automatización:', styles['Mono']), Paragraph('Power Automate, n8n', styles['BodyVar'])],
    [Paragraph('Metodologías:', styles['Mono']), Paragraph('Scrum, metodologías ágiles, trabajo colaborativo', styles['BodyVar'])],
    [Paragraph('Soft Skills:', styles['Mono']), Paragraph('Comunicación, pensamiento analítico, resolución de problemas', styles['BodyVar'])],
], colWidths=[1.2*inch, 4.8*inch])

skills_table.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ('TOPPADDING', (0,0), (-1,-1), 3),
]))
story.append(skills_table)

# Education
story.append(Paragraph('FORMACIÓN', styles['SectionTitle']))

edu_table = Table([
    [Paragraph('Analista de Sistemas', styles['JobTitle']), Paragraph('2023 — Presente', styles['Period'])],
    [Paragraph('Escuela de Arte Multimedial Da Vinci', styles['Company']), Paragraph('', styles['Period'])],
    [Paragraph('Abogacía', styles['JobTitle']), Paragraph('2012 — 2017', styles['Period'])],
    [Paragraph('Universidad Católica Argentina', styles['Company']), Paragraph('', styles['Period'])],
], colWidths=[4.2*inch, 1.8*inch])

edu_table.setStyle(TableStyle([
    ('VALIGN', (0,0), (-1,-1), 'TOP'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ('TOPPADDING', (0,0), (-1,-1), 2),
]))
story.append(edu_table)

# Footer separator
story.append(Spacer(1, 10))
story.append(HRFlowable(width='100%', thickness=1.5, color=ACCENT_LILAC, spaceAfter=4, spaceBefore=3))

doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print(f'CV generado: {output_path}')
