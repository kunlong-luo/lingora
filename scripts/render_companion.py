"""Render English-only companion pages from Markdown; run from repository checkout."""
from pathlib import Path
import re, hashlib, json
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from fontTools.ttLib import TTFont as CheckFont
import fitz
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
FONT=Path('/usr/share/fonts/truetype/dejavu')
CMAPS={}
for name,file in [('Body','DejaVuSans.ttf'),('Bold','DejaVuSans-Bold.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT/file)))
    CMAPS[name]=CheckFont(str(FONT/file)).getBestCmap()
W,H=landscape(A4)
M=18*mm
NAVY='#142D4E'; BLUE='#315780'; PALE='#E7EDF4'; INK='#24364A'
PREVIEW=ROOT/'build/edu03'; PREVIEW.mkdir(parents=True,exist_ok=True)
def norm(s):
    return ' '.join(s.replace('’',"'").split()).casefold()
def parse(path):
    text=path.read_text()
    assert not re.search(r'[\u3400-\u9fff]',text),path
    title=text.splitlines()[0].removeprefix('# ')
    sections=text.split('## Speaking practice',1)[1].split('## Grammar and substitution',1)
    rows=re.findall(r'(?m)^\d+\.\s+\*\*(.+?)\*\*\s*\n\s*(/.+?/)\s*\n\s*Natural speech: (.+?)\s*\n\s*(.+?)\s*$',sections[0])
    grammar=re.findall(r'(?m)^- \*\*(.+?)\*\*\s*\n\s*(.+?)\s*\n\s*Substitution: (.+?)\s*$',sections[1].split('## Practice')[0])
    assert len(rows)==6 and len(grammar)==3,(path,len(rows),len(grammar))
    assert all(' / ' in g[2] for g in grammar),path
    assert len({r[0] for r in rows})==6
    return title,rows,grammar
def wrap(s,font,size,width):
    result=[]; line=''
    for word in s.split():
        new=(line+' '+word).strip()
        if pdfmetrics.stringWidth(new,font,size)>width:
            assert line,('oversize word',word,width)
            result.append(line); line=word
        else: line=new
    if line: result.append(line)
    assert all(pdfmetrics.stringWidth(x,font,size)<=width for x in result)
    return result
def write(c,s,x,y,width,size=10,font='Body',color=INK,leading=None):
    c.setFont(font,size); c.setFillColor(HexColor(color))
    assert all(ord(ch) in CMAPS[font] for ch in s if not ch.isspace()),s
    for line in wrap(s,font,size,width):
        c.drawString(x,y-size,line); y-=leading or size*1.27
    return y
def band(c,label,x,top,width):
    c.setFillColor(HexColor(NAVY));c.roundRect(x,top-23,width,23,4,fill=1,stroke=0)
    write(c,label,x+10,top-4,width-20,11,'Bold','#FFFFFF')
def panel(c,x,top,width,height):
    c.setFillColor(HexColor(PALE));c.roundRect(x,top-height,width,height,5,fill=1,stroke=0)
def page(c,title,rows,grammar,vol,i):
    c.setTitle(f'Lingora Volume {vol:02} Speaking and IPA')
    c.setAuthor('Lingora')
    c.setFillColor(HexColor(NAVY));c.rect(M,H-32,W-2*M,3,fill=1,stroke=0)
    write(c,f'LINGORA  /  VOLUME {vol:02}  /  BRITISH ENGLISH  /  A1–A2',M,H-38,W-2*M,10,'Bold',BLUE)
    write(c,title,M,H-53,W-2*M,22,'Bold',NAVY)
    top=H-80; gap=12; left=465; right=W-2*M-left-gap; rx=M+left+gap
    band(c,'SPEAKING PRACTICE',M,top,left)
    band(c,'GRAMMAR & SUBSTITUTION',rx,top,right)
    y=top-28; bottom=55
    h=(y-bottom-5*3)/6
    for sentence,ipa,natural,note in rows:
        panel(c,M,y,left,h)
        x=M+10; ty=y-4; wid=left-20
        ty=write(c,sentence,x,ty,wid,11.2,'Bold',NAVY,13.2)
        ty=write(c,ipa,x,ty-1,wid,10.8,'Body',BLUE,12.7)
        ty=write(c,natural,x,ty-1,wid,10.4,'Bold',INK,12)
        ty=write(c,note,x,ty-1,wid,9.4,'Body',INK,10.5)
        assert ty>=y-h+1,(title,sentence,ty,y-h)
        y-=h+3
    y=top-28
    for pattern,description,substitutions in grammar:
        height=105
        panel(c,rx,y,right,height)
        x=rx+10; wid=right-20; ty=y-8
        ty=write(c,pattern,x,ty,wid,10.6,'Bold',NAVY,12.7)
        ty=write(c,description,x,ty-3,wid,9.7,'Body',INK,11.8)
        for example in substitutions.split(' / '):
            ty=write(c,'• '+example,x,ty-2,wid,10,'Body',INK,12)
        assert ty>=y-height,(title,pattern,ty,y-height)
        y-=height+5
    panel(c,rx,y,right,y-bottom)
    ty=write(c,'PRACTISE OUT LOUD',rx+10,y-8,right-20,11,'Bold',NAVY)
    ty=write(c,'Read slowly, then naturally. Cover the text and repeat. Make your own substitutions. Describe the scene for 60 seconds.',rx+10,ty-4,right-20,10)
    assert ty>=bottom+2,(title,ty)
    write(c,'‿ links sounds   •   CAPITALS suggest stress   •   /ə/ = schwa   •   Weak forms are optional; do not force elision.',M,48,W-2*M,9,'Body',BLUE)
    write(c,'Broad British IPA is illustrative; sentence stress and weak forms vary with context.',M,35,W-2*M,8.8)
    c.setFillColor(HexColor(BLUE));c.setFont('Bold',9)
    c.drawRightString(W-M,29,f'{i:02}/10')
    c.showPage()
def sha(p):
    b=p.read_bytes()
    return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()}
def run():
    results=[]
    for vol,slug in [(1,'home-and-daily-life'),(2,'transport-and-travel')]:
        folder=ROOT/f'volumes/volume-{vol:02}-{slug}/companion'
        target=folder/f'Lingora_Volume-{vol:02}_Speaking-and-IPA_Companion_A4.pdf'
        c=canvas.Canvas(str(target),pagesize=(W,H),invariant=1,pageCompression=1)
        expected=[]; audit=[]
        for i in range(1,11):
            n=(vol-1)*10+i; id=f'EN-{n:03}'
            path=folder/f'{id}_Speaking-IPA.md'
            title,rows,grammar=parse(path)
            src=folder.parent/'scenes'/f'{id}.txt'
            source=norm(src.read_text())
            note=folder/f'{id}_Notes.md'
            literal=sum(norm(row[0]) in source for row in rows)
            notes=sum(norm(row[0]) in norm(note.read_text()) for row in rows) if note.exists() else None
            audit.append({'id':id,'visual_literal':literal,'notes_literal':notes,'sentences':6,'ipa':6,'grammar':3,'substitutions':6})
            expected.append((title,rows,grammar))
            page(c,title,rows,grammar,vol,i)
        c.save()
        doc=fitz.open(target); assert len(doc)==10
        for i,p in enumerate(doc):
            assert abs(p.rect.width-W)<0.1 and abs(p.rect.height-H)<0.1
            title,rows,grammar=expected[i]
            text=p.get_text()
            assert '\ufffd' not in text
            assert norm(title) in norm(text)
            for row in rows:
                for field in row: assert norm(field) in norm(text),(title,field)
            for g in grammar:
                for field in (*g[:2],*g[2].split(' / ')): assert norm(field) in norm(text),(title,field)
            for block in p.get_text('dict')['blocks']:
                for line in block.get('lines',[]):
                    for span in line['spans']:
                        x0,y0,x1,y1=span['bbox']
                        assert x0>=M-0.5 and x1<=W-M+0.5 and y0>=10*mm-4 and y1<=H-18,(title,span)
            for font in p.get_fonts():
                if 'DejaVu' in font[3]:
                    assert doc.extract_font(font[0])[3],font
            pix=p.get_pixmap(matrix=fitz.Matrix(1.8,1.8),alpha=False)
            pix.save(PREVIEW/f'EN-{(vol-1)*10+i+1:03}.png')
        results.append({'path':str(target.relative_to(ROOT)),**sha(target),'pages':10,'audit':audit})
        doc.close()
    for start in range(1,21,4):
        sheet=Image.new('RGB',(1684,1190),'white')
        for offset in range(4):
            im=Image.open(PREVIEW/f'EN-{start+offset:03}.png').convert('RGB')
            im=im.resize((842,595),Image.Resampling.LANCZOS)
            sheet.paste(im,((offset%2)*842,(offset//2)*595))
        sheet.save(PREVIEW/f'preview-{start:03}-{start+3:03}.png')
    (PREVIEW/'qa.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(results,indent=2))
if __name__=='__main__':
    run()
