from .allocator import IDGroup


def test_allocator_capacity():
    sizes = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    for p in sizes:
        base = 1 * 100000
        size = 10 ** p
        group = IDGroup(base, size)


def test_allocator_mask_setting():
    sizes = [1, 10, 100, 1_000, 10_000]
    for size in sizes:
        used = set()
        group = IDGroup(1000, size=size)
        for _ in range(size):
            sid = group.GetID()
            used.add(sid)
        for sid in list(used):
            group.Release(sid)
            used.remove(sid)
        assert group.size == group.free
        assert all([bitmap == 0 for bitmap in group.obtains])


def test_allocator_mask_setting_random_release():
    import random
    sizes = [1, 10, 100, 1_000, 10_000, 100_000]
    for size in sizes:
        used = set()
        group = IDGroup(1000, size=size)
        for _ in range(size):
            sid = group.GetID()
            used.add(sid)
        release = list(used)
        random.shuffle(release)
        for sid in release:
            group.Release(sid)
            used.remove(sid)
        assert group.size == group.free
        assert all([bitmap == 0 for bitmap in group.obtains])


def test_allocator_id_duplicate():
    sizes = [100, 1_000, 10_000, 100_000, ]
    import random
    for size in sizes:  # 1000
        group = IDGroup(100, size=size)
        used = {}
        for i in range(size):
            sid = group.GetID()
            assert sid <= 0xffff_ffff
            assert sid not in used, f"i:{i} sid:{sid} size:{size} used:{used[sid]}"
            used[sid] = i


def test_allocator_random_get_release():
    sizes = [10_0000]
    import random
    for size in sizes:  # 1000
        group = IDGroup(100, size=size)
        used = {}
        for i in range(size):
            sid = group.GetID()
            used[sid] = i
            if i % 10 == 0:
                k = random.choice(list(used))
                used.pop(k)
                group.Release(k)
