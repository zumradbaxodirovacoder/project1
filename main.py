class Masalliq:
    def __init__(self, nomi, miqdori):
        self.nomi = nomi.lower()
        self.miqdori = miqdori


class Retsept:
    def __init__(self, nomi, masalliqlar, tayyorlash):
        self.nomi = nomi
        self.masalliqlar = masalliqlar
        self.tayyorlash = tayyorlash

    def korsat(self):
        print(f"\n{self.nomi} ({self.tayyorlash})")
        for m in self.masalliqlar:
            print(f" - {m.nomi}: {m.miqdori}")


kitob = [
    Retsept("Palov", [Masalliq("guruch", "500g"), Masalliq("sabzi", "500g"), Masalliq("gosht", "400g")], "Damlash"),
    Retsept("Quymoq", [Masalliq("tuxum", "3 dona"), Masalliq("sut", "100ml")], "Qovurish"),
    Retsept("Kartoshka", [Masalliq("kartoshka", "4 dona"), Masalliq("yog", "100ml")], "Qovurish"),
]

while True:
    t = input("\n1-Hammasi, 2-Qidiruv, 3-Qoshish, 0-Chiqish: ")
    if t == "1":
        for r in kitob:
            r.korsat()
    elif t == "2":
        bor = [x.strip().lower() for x in input("Masalliqlar: ").split(",")]
        for r in kitob:
            mos = sum(1 for m in r.masalliqlar if m.nomi in bor)
            if mos:
                print(f"{r.nomi} - {mos}/{len(r.masalliqlar)} mos")
    elif t == "3":
        nom = input("Nomi: ")
        n = int(input("Masalliq soni: "))
        m = [Masalliq(input("Nomi: "), input("Miqdori: ")) for _ in range(n)]
        kitob.append(Retsept(nom, m, input("Tayyorlash: ")))
    elif t == "0":
        break
