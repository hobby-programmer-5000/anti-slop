from utils import paginate


def test_page_count():
    assert len(paginate(list(range(4)), 2)) == 2


def test_first_page_starts_at_zero():
    assert paginate(list(range(4)), 2)[0][0] == 0
