"""Generate the two short CVs from the same publication, talk and degree records."""
from datetime import date
from html import escape
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph
from content import EMAIL, PAPERS, CV, TALKS, SPIE, VISITS

base=Path(__file__).resolve().parents[1]
root=(base/'dist' if (base/'dist').is_dir() else base)/'assets'
fontdir = Path('/usr/share/fonts/truetype/liberation')
for name,file in [('Sans','Sans-Regular'),('SansBold','Sans-Bold'),('Serif','Serif-Regular')]:
    if (fontdir/f'Liberation{file}.ttf').is_file():
        pdfmetrics.registerFont(TTFont(name,str(fontdir/f'Liberation{file}.ttf')))
    else:
        fallback={'Sans':'Helvetica','SansBold':'Helvetica-Bold','Serif':'Times-Roman'}[name]
        pdfmetrics.registerFont(pdfmetrics.Font(name,fallback,'WinAnsiEncoding'))
ink=colors.HexColor('#182338')
blue=colors.HexColor('#244c8e')
grey=colors.HexColor('#435263')
rule=colors.HexColor('#c7cfd8')
W,H=A4
for language in ('it','en'):
    def t(it,en):
        return en if language=='en' else it
    c=Canvas(str(root/f'Federico-Thiella-CV-{language.upper()}.pdf'),pagesize=A4)
    c.setTitle(t('Federico Thiella · Curriculum sintetico','Federico Thiella · Short CV'))
    c.setAuthor('Federico Thiella')
    left,width=49,W-98
    top=H-46
    def para(content,font='Sans',size=10.1,color=ink,before=0,after=0,leading=None):
        global top
        top-=before
        p=Paragraph(content,ParagraphStyle('cv',fontName=font,fontSize=size,leading=leading or size*1.32,textColor=color))
        _,h=p.wrap(width,700)
        top-=h
        p.drawOn(c,left,top)
        top-=after
    def heading(label):
        global top
        top-=12
        c.setStrokeColor(rule)
        c.line(left,top,W-left,top)
        para(label,'Serif',16,blue,before=6,after=5)
    para('Federico Thiella','Serif',31,after=3)
    para(t('Curriculum sintetico · Geometria complessa','Short CV · Complex geometry'),'Sans',12,blue,after=3)
    para(t('Università degli Studi di Firenze, Dipartimento di Matematica e Informatica “Ulisse Dini”','University of Florence, Department of Mathematics and Computer Science “Ulisse Dini”'),size=10)
    para(f'<link href="mailto:{EMAIL}" color="#244c8e">{EMAIL}</link>',size=10)
    heading(t('Formazione','Education'))
    for dit,den,tit,ten,iit,ien,mit,men in CV:
        para(f'{t(dit,den)}　 {t(tit,ten)}'.replace('　',' · '),'SansBold',10.1)
        para(t(iit,ien),size=10)
        for line in t(mit,men).splitlines():
            para(escape(line),size=9.3,color=grey)
        top-=4
    heading('Preprint' if language=='it' else 'Preprints')
    for idx,title,dt_it,dt_en,*rest in PAPERS:
        para(escape(title),'SansBold',10.1)
        para(f'{t(dt_it,dt_en)} · <link href="https://arxiv.org/abs/{idx}" color="#244c8e">arXiv:{idx}</link>',size=9.3,after=4)
    heading(t('Seminari','Talks'))
    for iso,it,en,title,iit,ien,url in TALKS:
        para(escape(title),'SansBold',10.1)
        status = t(' · in programma', ' · scheduled') if iso > date.today().isoformat() else ''
        para(t(it,en)+' · '+t(iit,ien)+status,size=9.3,after=4)
    heading(t('Soggiorni di ricerca e organizzazione scientifica','Research visits and seminar organisation'))
    for dt_it,dt_en,institution,description_it,description_en,_ in VISITS:
        para(t(dt_it,dt_en)+' · '+institution+'. '+t(description_it,description_en),size=10,after=4)
    para(t('Co-organizzatore di','Co-organiser of')+f' <link href="{SPIE}" color="#244c8e">S.P.I.E. Dini</link>, '+t('seminari dei dottorandi in Matematica a Firenze.','the mathematics PhD seminar series at the University of Florence.'),size=10)
    assert top>40,top
    c.setFont('Sans',8.5)
    c.setFillColor(grey)
    c.drawRightString(W-left,29,t('Novembre 2026','November 2026'))
    c.showPage()
    c.save()
