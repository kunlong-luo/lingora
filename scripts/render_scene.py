"""Render one Lingora scene from JSON and a local 1536x1024 photograph."""
import argparse
import json
from pathlib import Path

import fitz
from PIL import Image
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

W,H=841.88977,595.27557
X,Y,PW,PH=51.024,76.535,538.583,359.055
R,RW=600.94,189.92
navy,ink,blue,pale=map(HexColor,('#142D4E','#234661','#315780','#E7EDF4'))


def render(s, photo_dir, output, font_dir):
    for key,count in [('labels',13),('nums',7),('phrases',12),('adj',3),('prep',4),('sent',6),('cs',3),('q',3)]:
        if len(s[key])!=count: raise ValueError(f'{key}: expected {count} items')
    if not 1<=s['n']<=60: raise ValueError('Invalid scene number')
    if len({item[0].casefold() for item in s['labels']+s['nums']})!=20: raise ValueError('Duplicate vocabulary')
    for word,ipa,a,p in s['labels']+s['nums']:
        if not word or not (ipa.startswith('/') and ipa.endswith('/')): raise ValueError(f'Invalid word/IPA: {word}')
        for x,y in (a,p):
            if not 0<=x<=1536 or not 0<=y<=1024: raise ValueError(f'Anchor outside photo: {word}')
    for name,file in [('N','NotoSans-Regular.ttf'),('B','NotoSans-Bold.ttf')]:
        pdfmetrics.registerFont(TTFont(name,str(font_dir/file)))
    photo=photo_dir/s['photo']
    with Image.open(photo) as im:
        if im.size!=(1536,1024): raise ValueError(f'Unexpected photo dimensions: {im.size}')
        im=im.convert('RGB')
    c=canvas.Canvas(str(output),pagesize=(W,H),pageCompression=1)
    def rect(x,y,w,h,col,r=0,stroke=None):
        c.setFillColor(col);c.setStrokeColor(stroke or col);c.setLineWidth(.65)
        if r:c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=bool(stroke))
        else:c.rect(x,H-y-h,w,h,fill=1,stroke=bool(stroke))
    def txt(x,y,t,size=9.2,font='N',col=ink,limit=None,right=False):
        if limit is not None and pdfmetrics.stringWidth(t,font,size)>limit: raise ValueError(f'Text too wide: {t}')
        c.setFont(font,size);c.setFillColor(col)
        (c.drawRightString if right else c.drawString)(x,H-y,t)
    def head(x,y,w,t):rect(x,y,w,17.5,navy,3);txt(x+5.7,y+12.3,t,10,'B',white)
    def line(x,y,a,b):
        for col,lw in [(white,1.8),(blue,.8)]:c.setStrokeColor(col);c.setLineWidth(lw);c.line(x,H-y,a,H-b)
    def dot(x,y,r):c.setFillColor(blue);c.setStrokeColor(white);c.setLineWidth(.65);c.circle(x,H-y,r,fill=1,stroke=1)
    def pt(p):return X+p[0]*PW/1536,Y+p[1]*PH/1024
    rect(51.024,28.346,739.842,36.85,navy,4.5)
    txt(59.5,51.1,f"EN-{s['n']:03}",13,'B',white);txt(150.2,50.6,s['title'],19,'B',white)
    ipa_x=159.2+pdfmetrics.stringWidth(s['title'],'B',19)
    header='REAL-LIFE ENGLISH  /  '+s['volume']
    txt(ipa_x,50.3,s['ipa'],10,'N',white,limit=782.4-pdfmetrics.stringWidth(header,'N',8)-ipa_x-8)
    txt(782.4,42.4,header,8,'N',white,right=True);txt(782.4,54.6,f"BRITISH ENGLISH  •  A1–A2  •  SCENE {s['n']} / 60",7.8,'N',white,right=True)
    c.drawImage(ImageReader(im),X,H-Y-PH,PW,PH)
    boxes=[]
    for word,ipa,a,p in s['labels']:
        x,y=pt(p);ax,ay=pt(a);w=max(pdfmetrics.stringWidth(word,'B',9.6),pdfmetrics.stringWidth(ipa,'N',8.3))+8;h=24
        x=max(X+1,min(x,X+PW-w-1));y=max(Y+1,min(y,Y+PH-h-1));box=fitz.Rect(x,y,x+w,y+h)
        if any(box.intersects(b[-1]) for b in boxes):raise ValueError(f'Label overlap: {word}')
        sx=max(x,min(ax,x+w));sy=max(y,min(ay,y+h));line(sx,sy,ax,ay);dot(ax,ay,2.4);boxes.append((word,ipa,x,y,w,h,box))
    marks=[]
    for i,(word,ipa,a,p) in enumerate(s['nums'],1):
        ax,ay=pt(a);x,y=pt(p);mark=fitz.Rect(x-6,y-6,x+6,y+6)
        if any(mark.intersects(b[-1]) for b in boxes) or any(mark.intersects(m) for m in marks):raise ValueError(f'Number overlap: {i} {word}')
        if not fitz.Rect(X,Y,X+PW,Y+PH).contains(mark):raise ValueError(f'Number outside photo: {i}')
        marks.append(mark);line(x,y,ax,ay);dot(ax,ay,2.15);dot(x,y,5.6);c.setFont('B',7.4);c.setFillColor(white);c.drawCentredString(x,H-y-2.6,str(i))
    for word,ipa,x,y,w,h,_ in boxes:rect(x,y,w,h,white,2.5,blue);txt(x+4,y+10.3,word,9.6,'B');txt(x+4,y+20.1,ipa,8.3,'N',blue)
    head(R,Y,RW,'More vocabulary')
    for i,(word,ipa,*_) in enumerate(s['nums']):
        y=Y+17.5+i*13.04
        if i%2==0:rect(R,y,RW,13.04,pale)
        txt(R+5.7,y+9.8,str(i+1),8.1,'B',blue);txt(R+15.4,y+9.8,word,9.3,'B',limit=88);txt(705.9,y+9.8,ipa,8.5,'N',blue,limit=80)
    head(R,189.9,RW,'Everyday phrases')
    for i,t in enumerate(s['phrases']):txt(R+5.7,215.6+i*9.77,'•  '+t,9.2,limit=RW-10)
    head(R,334.5,RW,'Adjectives & opposites')
    for i,t in enumerate(s['adj']):txt(R+5.7,360+i*10,t,9.3,'B',limit=RW-10)
    head(R,394,RW,'Prepositions')
    for i,t in enumerate(s['prep']):txt(R+5.7+(i%2)*93.6,421+i//2*10.8,t,8.7,limit=90)
    for x,w,t in [(51.024,266.46,'Speaking practice'),(328.82,255.1,'Connected speech'),(595.275,195.59,'Think in English')]:rect(x,447.87,w,119.06,pale,3.5);head(x,447.87,w,t)
    for i,t in enumerate(s['sent']):txt(56.7,480.6+i*13.62,t,10.2,limit=252)
    for i,(t,note) in enumerate(s['cs']):txt(334.5,480.5+i*23.1,t,10,'B',limit=242);txt(334.5,491+i*23.1,note,8.4,'N',blue,limit=242)
    txt(334.5,559.5,'‿ = linking  •  CAPITALS = stress  •  /ə/ = schwa',8.5,'N',blue,limit=242)
    for i,t in enumerate(s['q']):txt(601,480.6+i*13.04,t,9.8,limit=182)
    txt(601,528.5,'60-second challenge',10,'B');txt(601,542.1,s['challenge'],9.7,limit=182)
    output.parent.mkdir(parents=True,exist_ok=True)
    c.showPage();c.save()


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('scene',type=Path);p.add_argument('--photos',required=True,type=Path);p.add_argument('--output',required=True,type=Path)
    p.add_argument('--fonts',type=Path,default=Path('/usr/share/fonts/truetype/noto'))
    args=p.parse_args()
    render(json.loads(args.scene.read_text(encoding='utf-8')),args.photos,args.output,args.fonts)
