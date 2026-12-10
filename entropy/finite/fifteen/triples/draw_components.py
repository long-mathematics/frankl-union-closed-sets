"""Optional rebuild of the vector figure. Requires ReportLab."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
c=canvas.Canvas("components.pdf",pagesize=(460,130),invariant=1)
c.setTitle("Seven connected non-FC triple systems")
ink=HexColor('#14324b');teal=HexColor('#006B62');orange=HexColor('#a34916')
gray=HexColor('#526477')
c.setLineCap(1)
c.setFillColor(HexColor('#f1f6f7'))
c.roundRect(0,0,460,130,6,fill=1,stroke=0)
def label(x,y,s,sz=9,col=ink,font='Helvetica-Bold',center=False):
    c.setFillColor(col);c.setFont(font,sz)
    if center:c.drawCentredString(x,y,s)
    else:c.drawString(x,y,s)
for i in range(4):
    x=60+i*113
    for d in (False,True):
        y=106-59*d
        if d and i==0:
            label(14,52,'One node per triple',8,gray,'Helvetica')
            label(14,39,'One line per shared',8,gray,'Helvetica')
            label(14,28,'point',8,gray,'Helvetica')
            continue
        nodes=[x+22*(j-i/2) for j in range(i+1)]
        c.setLineWidth(1.65)
        for j in range(i):
            double=d and j==0
            c.setStrokeColor(orange if double else teal)
            for off in ([-2.35,2.35] if double else [0]):
                c.line(nodes[j],y+off,nodes[j+1],y+off)
        for j,a in enumerate(nodes):
            c.setFillColor(ink)
            c.circle(a,y,5,stroke=0,fill=1)
        cap=('D' if d else 'P')+str(i+1)+'   /   '+str(2*i+3-int(d))+' points'
        label(x,y-20,cap,8.4,ink,'Helvetica-Bold',True)
c.setStrokeColor(HexColor('#d3e1e6'));c.setLineWidth(.5);c.line(14,71,446,71)
c.save()
