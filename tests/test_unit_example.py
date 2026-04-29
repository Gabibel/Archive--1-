from app import items


def test():
    assert len(items) == 0
    items.append("a")
    assert len(items) == 2