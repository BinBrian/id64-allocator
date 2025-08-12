from .allocator import SearchMask


def test_search_mask():
    cases = {
        0: 1,
        1: 2,
        2: 1,
        3: 3,
        4: 1,
        5: 2,
        6: 1,
        7: 4,
        8: 1,
        9: 2,
        10: 1,
        11: 3,
        12: 1,
    }

    for bitmap, ans in cases.items():
        assert SearchMask(bitmap) == ans, (bitmap, ans)

def test_search_mask_benchmark():
    import random
    for _ in range(1000_000):
        SearchMask(random.randint(1,0xffff_ffff_ffff_ffff))