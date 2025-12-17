from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
root=os.path.join(os.path.dirname(__file__),'..')
out='YT_CLONE_PROJECT.pdf'
c=canvas.Canvas(out,pagesize=letter)
width, height = letter
y=height-40
c.setFont('Helvetica-Bold',16)
c.drawString(40,y,'YT Clone Project')
y-=30
c.setFont('Helvetica',10)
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
            title=f"{rel}/{f}"
            c.setFont('Helvetica-Bold',12)
            if y<80:
                c.showPage();y=height-40
            c.drawString(40,y,title)
            y-=18
            c.setFont('Courier',8)
            lines=txt.splitlines()
            for line in lines:
                if y<60:
                    c.showPage();y=height-40
                c.drawString(40,y,line[:100])
                y-=10
            y-=12
c.save()
print('PDF generated:',out)