import pytest
from pdf.pdf_generator import PDFReportGenerator
from dataclasses import replace
from pypdf import PdfReader

def test_trip_pdf(store,planner,trip):
    g=PDFReportGenerator(store); planner.propose(replace(trip,days=30,nights=29))
    with pytest.raises(ValueError): g.trip(planner)
    planner.confirm(); r=g.trip(planner); a=g.generate(r); b=g.generate(r); assert a!=b and a.exists(); pages=PdfReader(a).pages; assert len(pages)>1
    assert all('test-user' in p.extract_text() and 'test@example.com' in p.extract_text() for p in pages)

def test_budget_pdf(store,manager):
    g=PDFReportGenerator(store)
    with pytest.raises(ValueError): g.budget(manager)
    manager.confirm(); p=g.generate(g.budget(manager)); assert '10,000.00' in PdfReader(p).pages[0].extract_text()
