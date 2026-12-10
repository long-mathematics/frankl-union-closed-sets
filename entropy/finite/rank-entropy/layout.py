"""Run after XeLaTeX. Pass the input and output PDF paths on the command line."""
import sys
from io import BytesIO
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter
source = PdfReader(sys.argv[1])
assert len(source.pages) == 11
buffer = BytesIO()
pdf=Canvas(buffer,pagesize=(612,792))
for j in range(11):
    pdf.setStrokeColor(HexColor('#ABC8C7'))
    pdf.setLineWidth(.55)
    pdf.line(65,740,547,740)
    pdf.setFillColor(HexColor('#006E66'))
    pdf.setFont('Helvetica-Bold',8.3)
    pdf.drawString(65,751,'EXTREMAL COMBINATORICS    /    UNION-CLOSED FAMILIES')
    pdf.setFillColor(HexColor('#15334D'))
    pdf.setFont('Helvetica',9.2)
    pdf.drawRightString(547,751,'Rank counts and entropy')
    pdf.line(65,51,547,51)
    pdf.setFont('Helvetica',8.9)
    pdf.drawString(65,34,'Research note    /    10 December 2026')
    pdf.setFont('Helvetica-Bold',8.8)
    pdf.drawRightString(547,34,f'{j+1}   /   11')
    pdf.showPage()
pdf.save()
buffer.seek(0)
overlay=PdfReader(buffer)
out=PdfWriter()
for p,q in zip(source.pages,overlay.pages):
    p.merge_page(q)
    out.add_page(p)
out.add_metadata({'/Title':'Rank counts and entropy in union-closed families','/Subject':'Necessary conditions for a counterexample to the union-closed sets conjecture'})
with open(sys.argv[2],'wb') as f:
    out.write(f)
