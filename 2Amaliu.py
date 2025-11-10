class Transport:
    def __init__(self, nomi, tezlik, g_ildiraklar_soni):
        self.nomi = nomi
        self.tezlik = tezlik
        self.g_ildiraklar_soni = g_ildiraklar_soni

    def yurish(self):
        print(f"{self.nomi} {self.tezlik} km/soat tezlikda harakatlanmoqda.")

    def __str__(self):
        return f"{self.nomi}: tezlik={self.tezlik} km/soat, gildiraklar soni={self.g_ildiraklar_soni}"


class Avtomobil(Transport):
    def __init__(self, nomi, tezlik, g_ildiraklar_soni, yonilgi_turi):
        super().__init__(nomi, tezlik, g_ildiraklar_soni)
        self.yonilgi_turi = yonilgi_turi

    def yurish(self):
        print(f"{self.nomi} avtomobili {self.tezlik} km/soat tezlikda yolda harakatlanmoqda.")

    def signal(self):
        print(f"{self.nomi} signal chaldi:  'Beep Beep--'")


class Velosiped(Transport):
    def __init__(self, nomi, tezlik, g_ildiraklar_soni, ramka_turi):
        super().__init__(nomi, tezlik, g_ildiraklar_soni)
        self.ramka_turi = ramka_turi

    def yurish(self):
        print(f"{self.nomi} velosipedi {self.tezlik} km/soat tezlikda pedal bosmoqda.")

    def tormoz(self):
        print(f"{self.nomi} velosipedi tormoz bosdi: ")


avto = Avtomobil("Tesla Model 3", 200, 4, "elektr")
velo = Velosiped("Giant", 25, 2, "alyuminiy")

print(avto)
avto.yurish()
avto.signal()

print()

print(velo)
velo.yurish()
velo.tormoz()
