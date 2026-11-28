import pytest

def test_storage(store):
    assert store.load('missing.json',[])==[]; store.save('sample.json',[1]); assert store.load('sample.json',[])==[1]
@pytest.mark.parametrize('content',['','{broken','{}'])
def test_corruption(store,content):
    (store.root/'bad.json').write_text(content)
    with pytest.warns(UserWarning): assert store.load('bad.json',[])==[]
