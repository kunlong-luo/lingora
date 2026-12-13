"""Preflight Lingora A4 visual PDF geometry and optional exact render parity."""
import argparse
import json
from pathlib import Path

import fitz

PAGE = (0, 0, 841.88977, 595.27557)
PHOTO = (51.024, 76.535, 589.607, 435.590)
HEADINGS = {
    'More vocabulary': (606.64, 78.145),
    'Everyday phrases': (606.64, 191.51),
    'Adjectives & opposites': (606.64, 336.11),
    'Prepositions': (606.64, 395.61),
    'Speaking practice': (56.724, 449.48),
    'Connected speech': (334.52, 449.48),
    'Think in English': (600.975, 449.48),
}


def close(a, b, tolerance=.15):
    return len(a) == len(b) and all(abs(x-y) <= tolerance for x, y in zip(a, b))


def check(path, start, count, tolerance=.15):
    with fitz.open(path) as doc:
        if len(doc) != count:
            raise ValueError(f'{path}: expected {count} pages; got {len(doc)}')
        for i, page in enumerate(doc):
            scene=f'EN-{start+i:03}'
            if not close(tuple(page.rect), PAGE, tolerance):
                raise ValueError(f'{scene}: unexpected page dimensions')
            if scene not in page.get_text():
                raise ValueError(f'{scene}: scene identifier missing')
            imgs=page.get_image_info()
            if len(imgs)!=1 or (imgs[0]['width'],imgs[0]['height'])!=(1536,1024) or not close(imgs[0]['bbox'],PHOTO,tolerance):
                raise ValueError(f'{scene}: invalid photo frame or dimensions')
            spans=[s for b in page.get_text('dict')['blocks'] for l in b.get('lines',[]) for s in l['spans']]
            for title,xy in HEADINGS.items():
                hits=[s for s in spans if s['text']==title]
                if len(hits)!=1 or not close(hits[0]['bbox'][:2],xy,tolerance):
                    raise ValueError(f'{scene}: invalid heading position: {title}')
            for s in spans:
                x0,y0,x1,y1=s['bbox']
                if x0<50.8 or y0<28.1 or x1>791.2 or y1>567.2:
                    raise ValueError(f"{scene}: text outside safe area: {s['text']}")
    return {'file':str(path),'start':start,'pages':count,'geometry':'pass','tolerance_pt':tolerance}


def compare(rebuilt, reference, page_index):
    with fitz.open(rebuilt) as a, fitz.open(reference) as b:
        if len(a)!=1: raise ValueError('Reference comparison requires a single rebuilt page')
        for scale in (1.7,2,3):
            m=fitz.Matrix(scale,scale)
            x,y=a[0].get_pixmap(matrix=m),b[page_index].get_pixmap(matrix=m)
            if (x.width,x.height,x.samples)!=(y.width,y.height,y.samples):
                raise ValueError(f'Render mismatch at scale {scale}')
    return {'render_parity':'pass','scales':[1.7,2,3],'reference_page':page_index+1}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('pdf',type=Path);p.add_argument('--start',type=int,required=True)
    p.add_argument('--count',type=int,default=1);p.add_argument('--tolerance',type=float,default=.15);p.add_argument('--reference',type=Path)
    p.add_argument('--reference-page',type=int,help='1-based page index in reference PDF')
    args=p.parse_args()
    result=check(args.pdf,args.start,args.count,args.tolerance)
    if args.reference:
        if args.reference_page is None or args.reference_page<1: p.error('--reference requires --reference-page >= 1')
        result.update(compare(args.pdf,args.reference,args.reference_page-1))
    print(json.dumps(result,ensure_ascii=False))
