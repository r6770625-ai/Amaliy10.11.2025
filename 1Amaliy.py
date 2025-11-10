class BankAccount:
    def __init__(self, ism):
        self.ism = ism
        self.__balans = 0 

    def depozit(self, miqdor):
        if miqdor <= 0:
            print(" Xatolik: miqdor musbat bolishi kerak!")
        else:
            self.__balans += miqdor
            print(f" {miqdor} som muvaffaqiyatli qoshildi!")

    def yechib_ol(self, miqdor):
        if miqdor <= 0:
            print(" Xatolik: miqdor musbat bolishi kerak!")
        elif miqdor > self.__balans:
            print(" Balansda yetarli mablag yoq!")
        else:
            self.__balans -= miqdor
            print(f" {miqdor} som muvaffaqiyatli yechildi!")

    def balansni_ko_rsat(self):
        print(f" {self.ism} hisobidagi joriy balans: {self.__balans} som")


ism = input("Ismingizni kiriting: ")
hisob = BankAccount(ism)

while True:
    print("\n-- BANK AMALIYOTLARI --")
    print("1. Balansni korish")
    print("2. Balansga pul qoshish")
    print("3. Balansdan pul yechish")
    print("4. Chiqish")

    tanlov = input("Tanlovni kiriting (1-4): ")

    if tanlov == "1":
        hisob.balansni_ko_rsat()
    elif tanlov == "2":
        miqdor = int(input("Qoshiladigan miqdorni kiriting: "))
        hisob.depozit(miqdor)
    elif tanlov == "3":
        miqdor = int(input("Yechiladigan miqdorni kiriting: "))
        hisob.yechib_ol(miqdor)
    elif tanlov == "4":
        print(" Dastur yakunlandi. Rahmat!")
        break
    else:
        print(" Notogri tanlov. Iltimos, 1-4 oraligida tanlang.")
