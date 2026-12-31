"""Render the final manuscript with ReportLab.
Optional: pip install reportlab; requires DejaVu fonts (set PROJECT4_FONT_DIR).
The analysis pipeline does not require PDF regeneration.
"""
from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.units import inch
import os, re, html
root=Path(__file__).resolve().parents[1]
fontdir=Path(os.environ.get('PROJECT4_FONT_DIR','/usr/share/fonts/truetype/dejavu'))
for name,file in [('Serif','DejaVuSerif.ttf'),('SerifBold','DejaVuSerif-Bold.ttf'),('SerifItalic','DejaVuSerif-Italic.ttf'),('SerifBoldItalic','DejaVuSerif-BoldItalic.ttf'),('Sans','DejaVuSans.ttf'),('SansBold','DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(fontdir/file)))
pdfmetrics.registerFontFamily('Serif',normal='Serif',bold='SerifBold',italic='SerifItalic',boldItalic='SerifBoldItalic')
ink=colors.HexColor('#202B36'); navy=colors.HexColor('#183B52'); muted=colors.HexColor('#4C5964')
def markup(s):
    # Only the controlled manuscript's subset of Markdown is needed.
    s=html.escape(s.replace(r'\*','PROJECT4_LITERAL_STAR'))
    s=re.sub(r'&lt;(https?://[^& ]+)&gt;',r'<link href="\1" color="#155D7E">\1</link>',s)
    s=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<link href="\2" color="#155D7E">\1</link>',s)
    s=re.sub(r'\*\*(.*?)\*\*',r'<b>\1</b>',s)
    s=re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)',r'<i>\1</i>',s)
    return s.replace('PROJECT4_LITERAL_STAR','&#42;')
def render(source, output):
    body=ParagraphStyle('body',fontName='Serif',fontSize=10.15,leading=13.7,spaceAfter=6,textColor=ink,allowWidows=0,allowOrphans=0)
    title=ParagraphStyle('title',fontName='SansBold',fontSize=24,leading=29,spaceAfter=10,textColor=navy)
    h=ParagraphStyle('heading',fontName='SansBold',fontSize=13,leading=17,spaceBefore=9,spaceAfter=4,keepWithNext=True,textColor=navy)
    h3=ParagraphStyle('subheading',parent=h,fontSize=11,leading=15,spaceBefore=8)
    caption=ParagraphStyle('caption',fontName='Sans',fontSize=8.4,leading=11,spaceAfter=7,alignment=TA_CENTER,textColor=muted)
    cell=ParagraphStyle('cell',fontName='Serif',fontSize=8.5,leading=11,textColor=ink)
    cellh=ParagraphStyle('cellh',parent=cell,fontName='SerifBold',textColor=colors.white)
    content=[]; lines=source.read_text().splitlines(); i=0
    while i<len(lines):
        line=lines[i].strip()
        if not line: i+=1; continue
        if line.startswith('# '): content.append(Paragraph(markup(line[2:]),title))
        elif line.startswith('## '): content.append(Paragraph(markup(line[3:]),h))
        elif line.startswith('### '): content.append(Paragraph(markup(line[4:]),h3))
        elif line.startswith('!['):
            match=re.match(r'!\[(.*?)\]\((.*?)\)',line)
            cap,path=match.groups(); img=Image(str(source.parent/path),width=4.45*inch,height=2.225*inch)
            img.hAlign='CENTER'; content.append(KeepTogether([img,Spacer(1,3),Paragraph(markup(cap),caption)]))
        elif line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                c=[x.strip() for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[:\- ]+',x) for x in c): rows.append(c)
                i+=1
            arr=[[Paragraph(markup(x),cellh if j==0 else cell) for x in r] for j,r in enumerate(rows)]
            widths=[2.35*inch,1.05*inch,1.5*inch,1.35*inch]
            if 'covered' in rows[0][1]: widths=[2.8*inch,1.12*inch,1.16*inch,1.17*inch]
            table=Table(arr,colWidths=widths,repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),navy),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#EFF3F5')]),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),7),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5),('LINEBELOW',(0,-1),(-1,-1),.4,colors.HexColor('#BAC6CB'))]))
            content.extend([table,Spacer(1,9)]); continue
        else:
            content.append(Paragraph(markup(line),h3 if line.startswith('**Table') else body))
        i+=1
    def page(canvas,doc):
        w,ht=letter; canvas.setStrokeColor(colors.HexColor('#C9D3D8')); canvas.setLineWidth(.6)
        canvas.line(54,ht-39,w-54,ht-39); canvas.line(54,39,w-54,39)
        canvas.setFont('Sans',8); canvas.setFillColor(muted)
        canvas.drawString(54,ht-31,'PROJECT 4  /  INDEPENDENT RESEARCH')
        canvas.drawString(54,26,'December 2026  ·  Independent research')
        canvas.drawRightString(w-54,26,str(doc.page))
    doc=SimpleDocTemplate(str(output),pagesize=letter,rightMargin=54,leftMargin=54,topMargin=53,bottomMargin=52,title=('Recorded AI Tool–Task Matches and Worker Automation Preferences'),subject='AI-assisted independent research')
    doc.build(content,onFirstPage=page,onLaterPages=page)
render(root/'report/Project_4_Final_Paper.md',root/'report/Project_4_Final_Paper.pdf')
