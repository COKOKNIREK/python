
print("Konfigurátor zdícího systému")
print("****************************")
print()
 
uzivatelske_jmeno = input("Zadej uživatelské jméno: ")
heslo = input("Zadej heslo: ")
print()
if uzivatelske_jmeno == "stavebnik" and heslo == "stavba":
    delka_steny = float(input("Zadejte délku stěny (metry): "))
    vyska_steny = float(input("Zadejte výšku stěny (metry): "))
    vyska_okna = float(input("Zadejte výšku okna (metry): "))
    sirka_okna = float(input("Zadejte šířku okna (metry): "))
 
    plocha_steny = delka_steny * vyska_steny
    plocha_okna = vyska_okna * sirka_okna
    plocha_bez_okna = plocha_steny - plocha_okna
    tvarnice = plocha_bez_okna * 10
 
    print()
    print("Plocha stěny včetně okna:", plocha_steny, "m^2")
    print("Plocha okna:", plocha_okna, "m^2")
    print("Plocha stěny bez okna:", plocha_bez_okna, "m^2")
    print("Počet tvárnic potřebných k vyzdění plochy stěny:", tvarnice, "ks")
 
    print()
    print("Dostupnost materiálu na pobočkách v ČR")
    print("--------------------------------------")
    print("| Město   | Materiál | Počet ks |")
    print("----------------------------------")
    print("| Praha   | tvárnice | 500      |")
    print("| Brno    | tvárnice | 300      |")
    print("| Ostrava | tvárnice | 700      |")
    print("----------------------------------")