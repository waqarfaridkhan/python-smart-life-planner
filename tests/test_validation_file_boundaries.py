import pytest
from dataclasses import asdict
from utils.validators import developer, integer
from pdf.pdf_generator import PDFReportGenerator

VALID = dict(developer_name='Test Developer', github_username='test-user', email='test@example.com')

@pytest.mark.parametrize('field', list(VALID))
@pytest.mark.parametrize('value', [None, '', '   '])
def test_invalid_developer_field(field,value):
    with pytest.raises(ValueError, match=field):
        developer(dict(VALID, **{field:value}))

@pytest.mark.parametrize('field', list(VALID))
def test_missing_developer_field(field):
    data=VALID.copy(); del data[field]
    with pytest.raises(ValueError, match=field): developer(data)

def test_valid_developer_configuration():
    assert developer(VALID)==VALID

@pytest.mark.parametrize('value', ['', 'abc', -1, 0, 51, '1.5'])
def test_invalid_traveller_integer(value):
    with pytest.raises(ValueError): integer(value,1,50)

@pytest.mark.parametrize('content', [None, '', '{}', '{broken'])
def test_missing_or_invalid_config_blocks_pdf(store,planner,trip,content):
    planner.propose(trip); planner.confirm()
    path=store.root/'config/developer.json'
    if content is None: path.unlink()
    else: path.write_text(content)
    g=PDFReportGenerator(store)
    if content in ('','{broken'):
        with pytest.warns(UserWarning), pytest.raises(ValueError): g.generate(g.trip(planner))
    else:
        with pytest.raises(ValueError): g.generate(g.trip(planner))
    assert not list((store.root/'reports').glob('*.pdf'))

def test_missing_reports_directory_created(store,planner,trip):
    assert not (store.root/'reports').exists()
    planner.propose(trip); planner.confirm()
    g=PDFReportGenerator(store); path=g.generate(g.trip(planner))
    assert path.parent.is_dir() and path.read_bytes().startswith(b'%PDF')
    assert store.load('data/reports.json',[])[0]['path']==str(path.relative_to(store.root))

@pytest.mark.parametrize('record', [None, [], {}, {'budget':100}, {'budget':-1}, 'bad'])
def test_corrupt_saved_trip_does_not_replace_draft(store,planner,trip,record):
    planner.propose(trip); previous=planner.draft
    store.save('data/trips.json',[record])
    with pytest.raises(ValueError,match='Invalid saved trip'): planner.load_saved(0)
    assert planner.draft==previous

@pytest.mark.parametrize('changes', [{'budget':-1},{'travellers':0},{'destination':'Unknown'},{'nights':99}])
def test_invalid_complete_saved_trip(store,planner,trip,changes):
    store.save('data/trips.json',[dict(asdict(trip),**changes)])
    with pytest.raises(ValueError,match='Invalid saved trip'): planner.load_saved(0)
    assert planner.draft is None

def test_saved_trip_roundtrip(store,planner,trip):
    planner.propose(trip); planner.confirm(); planner.modify(budget=200000)
    planner.load_saved(0)
    assert planner.draft==trip

@pytest.mark.parametrize('content', ['', '{broken', '{}'])
def test_corrupt_trip_file(store,planner,trip,content):
    planner.propose(trip); previous=planner.draft
    path=store.root/'data/trips.json'; path.write_text(content)
    with pytest.warns(UserWarning), pytest.raises(ValueError): planner.load_saved(0)
    assert planner.draft==previous
