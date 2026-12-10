class Udalost:
    def __init__(self, cas, nazev):
        hh, mm = cas.split(":")
        self.cas = datetime.datetime.now().replace(hour=int(hh), minute=int(mm))
        self.nazev = nazev
        print(self.nazev)


if __name__ == "__main__":

    seznam = []
    while True:
        vstup = input("Zadej událost (hh:mm - nazev): ")
        if vstup == "q":
            break
        try:
            if "-" in vstup:
                cas, nazev = vstup.split("-", 1)
            else:
                cas, nazev = vstup.split("", 1)

        except ValueError:
            cas, nazev = vstup.split("-", 1)
        u = Udalost(cas, nazev)
        seznam.append(u)
        ordered = sorted(seznam, key=lambda x: x.cas)
        for u in ordered:
            print(u.cas, u.nazev)