# 1
class Talaba:
    def __init__(self, ism, yosh):
        self.ism = ism # obyektning ma'lumoti
        self.yosh = yosh
# Instance metod — birinchi parametr self
    def tanishtir(self):
        print(f"Mening ismim {self.ism}, yoshim {self.yosh}da.")
t1 = Talaba("Ali", 20)
t2 = Talaba("Vali", 22)
t1.tanishtir()
t2.tanishtir()

# 2
class Kalkulyator:
    def __init__(self, nomi):
        self.nomi = nomi
    def qoshish(self, a, b):
        return a + b
    def kopaytirish(self, a, b):
        return a * b
k = Kalkulyator("Casio")
print(k.nomi, "kalkulyatori")
print("5 + 3 =", k.qoshish(5, 3))
print("4 * 7 =", k.kopaytirish(4, 7))

# 3
class BankHisob:
    def __init__(self, egasi, balans=0):
        self.egasi = egasi
        self.balans = balans
    def pul_qoyish(self, summa):
        self.balans += summa
        print(f"+{summa} so'm. Balans: {self.balans}")
    def pul_yechish(self, summa):
        if summa > self.balans:
            print(f"Xato! Mablag' yetarli emas ({self.balans})")
        else:
            self.balans -= summa
            print(f"-{summa} so'm. Balans: {self.balans}")
h = BankHisob("Aziz", 100000)
h.pul_qoyish(50000)
h.pul_yechish(30000)
h.pul_yechish(500000)

# 4
class Tortburchak:
    def __init__(self, eni, boyi):
        self.eni = eni
        self.boyi = boyi
    def yuza(self):
        return self.eni * self.boyi
    def perimetr(self):
        return 2 * (self.eni + self.boyi)
    def malumot(self):
        print(f"O'lcham: {self.eni} x {self.boyi}")
        print(f"Yuza: {self.yuza()}")
        print(f"Perimetr: {self.perimetr()}")

Tortburchak(5, 3).malumot()

5
class Mahsulot:
    def __init__(self, nom, narx, soni):
        self.nom = nom
        self.narx = narx
        self.soni = soni
    def jami_qiymat(self):
        return self.narx * self.soni
    def sotish(self, miqdor):
        if miqdor <= self.soni:
            self.soni -= miqdor
        return f"{miqdor} ta {self.nom} sotildi"
        return f"Omborda faqat {self.soni} ta bor"
    def chegirma(self, foiz):
        self.narx = self.narx * (100 - foiz) // 100
olma = Mahsulot("olma", 12000, 50)
print("Jami:", olma.jami_qiymat())
print(olma.sotish(20))
print(olma.sotish(40))
olma.chegirma(25)
print("Yangi narx:", olma.narx)
print("Jami:", olma.jami_qiymat())

