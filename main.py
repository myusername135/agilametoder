from silverguiden.meny_omrakning import omrakna_mynt
from silverguiden.meny_samlarvarde import berakna_samlarvarde
from silverguiden.meny_silvervikt import berakna_silvervikt


def main():
    while True:
        print("\n=== Silverguiden ===")
        print("1. Räkna om mynt")
        print("2. Beräkna silvervikt")
        print("3. Beräkna samlarvärde")
        print("4. Avsluta")
        val = input("Val: ").strip()

        if val == "1":
            omrakna_mynt()
        elif val == "2":
            berakna_silvervikt()
        elif val == "3":
            berakna_samlarvarde()
        elif val == "4":
            break
        else:
            print("Ogiltigt val, ange 1-4.")


if __name__ == "__main__":
    main()
