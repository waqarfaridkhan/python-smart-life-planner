from uuid import uuid4
from datetime import datetime
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from services.report_generator import ReportGenerator
from utils.validators import developer
from utils.calculations import pkr
class PDFReportGenerator(ReportGenerator):
    def __init__(self,store): self.store=store
    def generate(self,report):
        dev=developer(self.store.load('config/developer.json',{})); rid=uuid4().hex; now=datetime.now().isoformat(timespec='seconds')
        folder=self.store.root/'reports'; folder.mkdir(parents=True,exist_ok=True); path=folder/f'{rid}.pdf'
        styles=getSampleStyleSheet(); story=[]
        def para(s,style='Normal'): story.append(Paragraph(escape(str(s)),styles[style]))
        def table(rows,widths):
            t=Table(rows,colWidths=widths,repeatRows=1); t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#153b57')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),.3,colors.lightgrey),('VALIGN',(0,0),(-1,-1),'TOP'),('FONTSIZE',(0,0),(-1,-1),9),('BOTTOMPADDING',(0,0),(-1,-1),7)])); story.append(t); story.append(Spacer(1,12))
        para('Smart Life Planner','Title'); para(report['title'],'Heading1'); para(f'Report ID: {rid} | Generated: {now}'); story.append(Spacer(1,12))
        for k,v in report['details'].items(): para(f'{k.replace("_"," ").title()}: {pkr(v) if "budget" in k else v}')
        para('Financial breakdown','Heading2'); s=report['summary']
        if 'categories' in s:
            table([['Category','Planned','Actual','Difference']]+[[Paragraph(escape(k),styles['Normal']),pkr(v['planned']),pkr(v['actual']),pkr(v['difference'])] for k,v in s['categories'].items()],[160,100,100,100])
        rows=[['Item','Value']]
        for k,v in s.items():
            if k=='categories': continue
            display=', '.join(v) or 'None' if isinstance(v,list) else str(v)+'%' if k=='savings_percentage' else str(v) if k in ('status','rooms') else pkr(v)
            rows.append([k.replace('_',' ').title(),Paragraph(escape(display),styles['Normal'])])
        table(rows,[210,250])
        if 'itinerary' in report:
            para('Day-wise itinerary','Heading2')
            for item in report['itinerary']: para(item); story.append(Spacer(1,6))
        def footer(canvas,doc):
            canvas.setFont('Helvetica',8); canvas.drawString(42,35,f"{dev['developer_name']} | GitHub: {dev['github_username']}"); canvas.drawString(42,23,dev['email']); canvas.drawRightString(A4[0]-42,23,f'Page {doc.page}')
        try: SimpleDocTemplate(str(path),pagesize=A4,bottomMargin=58).build(story,onFirstPage=footer,onLaterPages=footer)
        except Exception as e:
            path.unlink(missing_ok=True); raise ValueError(f'PDF generation failed: {e}') from e
        self.store.append('data/reports.json',{'id':rid,'path':str(path.relative_to(self.store.root)),'title':report['title'],'date':now}); return path
