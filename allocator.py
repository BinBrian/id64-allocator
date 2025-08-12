import math
import time


def SearchMask(bitmap):
    if bitmap == 0:
        return 1
    bitmap = ~bitmap
    return (bitmap & -bitmap).bit_length()


class IDGroup:
    kMaskBits = 64
    kMaskMax = 2 ** kMaskBits - 1
    kSaveMaskBits = int(math.log(kMaskBits, 2)) + 1  # mask二进制站位
    kIDBits = 64

    # [head(??)][pos(???)][mask(6bit)]

    def __init__(self, head, size=100):
        self.head = head
        self.size = size
        self.obtains = math.ceil(size / self.kMaskBits) * [0]  # 标记占比
        self.savePosBits = max(math.ceil(math.log(len(self.obtains), 2)), 1)
        self.saveHeadBits = max(math.ceil(math.log(self.head, 2)), 1)
        self.free = size
        print(f"IDGroup.__init__ base:{self.head} size:{self.size} headbits:{self.saveHeadBits} obtains:{len(self.obtains)} posbits:{self.savePosBits} maskbits:{self.kSaveMaskBits}"
              f" mem:{len(self.obtains) * self.kMaskBits / 8} bytes")
        assert self.savePosBits + self.saveHeadBits + self.kSaveMaskBits <= self.kIDBits

    def IsFull(self):
        return self.free <= 0

    def Release(self, sid):
        mask = sid & ((1 << self.kSaveMaskBits) - 1)
        pos = ((1 << self.savePosBits) - 1) & (sid >> self.kSaveMaskBits)

        # print(f"Release sid:{sid} pos:{pos} mask:{mask}")
        if self.obtains[pos] & (1 << (mask - 1)) == 0:
            return
        self.obtains[pos] ^= (1 << (mask - 1))
        self.free += 1

    def GetID(self) -> int:
        if self.IsFull():
            raise Exception("group is empty!")

        pos = 0
        for idx, _bitmap in enumerate(self.obtains): # TODO: 还能优化一下?
            if _bitmap != self.kMaskMax:
                pos = idx
                break

        mask = SearchMask(self.obtains[pos])
        assert mask <= self.kMaskBits, f"pos:{pos} mask:{mask} bitmap:{self.obtains[pos]} excess mask"
        assert self.obtains[pos] & (1 << (mask - 1)) == 0, (self.obtains[pos], 1 << (mask - 1))

        self.obtains[pos] ^= (1 << (mask - 1))
        self.free -= 1

        sid = self.head << (self.kSaveMaskBits + self.savePosBits) | (pos << self.kSaveMaskBits) | mask

        # sid = self.base * self.headOffSet + pos * self.sizeOffSet + mask
        # print(f"IDGroup.GetID sid:{sid} {self.saveHeadBits} {self.savePosBits} {self.kSaveMaskBits} base:{self.head} pos:{pos} mask:{mask} sid(bin):{bin(sid)} mock:{bin(self.head)} {bin(pos)}"
        #       f" {bin(mask)}")
        return sid
