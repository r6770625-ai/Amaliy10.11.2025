from abc import ABC, abstractmethod


class Figura(ABC):
    @abstractmethod
    def perimetr_hisobla(self):
        pass

    @abstractmethod
    def yuza_hisobla(self):
        pass



class TogriTortburchak(Figura):
    def __init__(self, uzunlik, balandlik):
        self.uzunlik = uzunlik
        self.balandlik = balandlik

    def perimetr_hisobla(self):
        return 2 * (self.uzunlik + self.balandlik)

    def yuza_hisobla(self):
        return self.uzunlik * self.balandlik


try:
    f = Figura()
except TypeError as e:
    print("Xato:", e)


t = TogriTortburchak(5, 3)
print("Perimetri:", t.perimetr_hisobla())
print("Yuzasi:", t.yuza_hisobla())
