class Hayvon:
    def __init__(self, nomi):
        self.nomi = nomi

    def ovoz_ber(self):
        return "Bu hayvon qandaydir ovoz chiqarmoqda."

    def __str__(self):
        return f"Hayvon: {self.nomi}"


class Mushuk(Hayvon):
    def __init__(self, nomi):
        super().__init__(nomi)

    def ovoz_ber(self):
        return "Miyav-miyav!"


class It(Hayvon):
    def __init__(self, nomi):
        super().__init__(nomi)

    def ovoz_ber(self):
        return "Vov-vov!"


def hayvon_gapirtir(hayvonlar):
    for h in hayvonlar:
        print(f"{h.nomi} ovoz chiqaryapti: {h.ovoz_ber()}")


mushuk1 = Mushuk("Murka")
it1 = It("Rex")
hayvon1 = Hayvon("Nomalum hayvon")


hayvonlar = [mushuk1, it1, hayvon1]

hayvon_gapirtir(hayvonlar)
