import os
root=os.path.join(os.path.dirname(__file__),'..')
out=os.path.join(root,'YT_CLONE_PROJECT.pdf')
lines=[]
for dirpath,dirs,files in os.walk(root):
    rel=os.path.relpath(dirpath,root)
    for f in files:
        if f.endswith('.py') or f.endswith('.js') or f.endswith('.java') or f.endswith('.html') or f.endswith('.css') or f.endswith('.md') or f.endswith('.json'):
            path=os.path.join(dirpath,f)
            try:
                with open(path,'r',encoding='utf-8') as fh:
                    txt=fh.read()
            except:
                continue
            lines.append('== '+os.path.join(rel,f))
            for l in txt.splitlines():
                lines.append(l)

page_lines=45
pages=[lines[i:i+page_lines] for i in range(0,len(lines),page_lines)]
objects=[]
contents=[]
for p,page in enumerate(pages):
    text='BT /F1 10 Tf 50 760 Td ('
    out_lines=[]
    y=760
    for l in page:
        safe=l.replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
        out_lines.append('50 %d Td (%s) Tj' % (y-760, safe[:200]))
        y-=14
    content='BT /F1 10 Tf \n'
    y=760
    for l in page:
        safe=l.replace('\\','\\\\').replace('(','\\(').replace(')','\\)')
        content += '50 %d Td (%s) Tj\n' % (y-760, safe[:200])
        y-=14
    content += 'ET'
    contents.append(content)

pdf_parts=[]
pdf_parts.append('%PDF-1.4')
obj_offsets=[]
current_offset= len('\n'.join(pdf_parts).encode('utf-8'))+1
objects.append('1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj')
objects.append('2 0 obj\n<< /Type /Pages /Kids ['+ ' '.join(f'{3+i} 0 R' for i in range(len(contents))) +'] /Count %d >>\nendobj' % len(contents))
for i,c in enumerate(contents):
    idx=3+i
    objects.append(f'{idx} 0 obj\n<< /Type /Page /Parent 2 0 R /Resources << /Font << /F1 4 0 R >> >> /MediaBox [0 0 612 792] /Contents {1000+idx} 0 R >>\nendobj')
objects.append('4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj')
for i,c in enumerate(contents):
    idx=1000+3+i
    stream=c.encode('utf-8')
    objects.append(f'{idx} 0 obj\n<< /Length {len(stream)} >>\nstream\n{c}\nendstream\nendobj')

xref_offset=0
out_pdf=b''
for obj in objects:
    obj_offsets.append(len(out_pdf))
    out_pdf += (obj+'\n').encode('utf-8')

xref_offset=len('%PDF-1.4\n'.encode('utf-8'))+len(out_pdf)
final=b'%PDF-1.4\n'
for obj in objects:
    final+= (obj+'\n').encode('utf-8')

final+=b'xref\n0 %d\n0000000000 65535 f \n' % (len(objects)+1)
for off in obj_offsets:
    final+= ('%010d 00000 n \n' % (off+len('%PDF-1.4\n'))).encode('utf-8')
final+= ("trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objects)+1,xref_offset)).encode('utf-8')
with open(out,'wb') as f:
    f.write(final)
print('wrote',out)