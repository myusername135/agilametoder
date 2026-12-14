from silverguiden.total_silver_weight import total_silver_weight
from silverguiden.validation_1525 import VALID_COINS_1525, VALID_COINS_1790
from silverguiden.silver_price import get_silver_price


# Konverterar Fraction till float med liten marginal så att det fungerar på alla Python-versioner och ger korrekt avrundning.
def _formatera_gram(vikt) -> str:
    return f"{round(float(vikt) + 1e-9, 3):.3f} g".replace(".", ",")


def berakna_silvervikt(input_func=input, print_func=print) -> None:
    """Menyval 2: Beräkna total silvervikt för ett eller flera mynt."""
    mynt: dict[str, int] = {}
    tillatna_valor = list(dict.fromkeys((*VALID_COINS_1525, *VALID_COINS_1790)))

    print_func("\n--- Beräkna silvervikt ---")
    try:
        pris_info = get_silver_price()
        print_func(f"Aktuellt silverpris: {pris_info['price_per_gram']} kr/g")
        if pris_info.get("warning"):
            print_func(pris_info["warning"])
    except RuntimeError as exc:
        print_func(f"Kunde inte hämta silverpris: {exc}")

    while True:
        print_func("\nVälj mynt:")
        for index, valor in enumerate(tillatna_valor, start=1):
            print_func(f"  {index}. {valor}")

        val_text = input_func("Valör (nummer): ").strip()
        try:
            val_nummer = int(val_text)
            if not (1 <= val_nummer <= len(tillatna_valor)):
                print_func(f"Ogiltigt val. Ange ett nummer mellan 1 och {len(tillatna_valor)}.")
                continue
        except ValueError:
            print_func("Ogiltigt val. Ange ett nummer.")
            continue

        valor = tillatna_valor[val_nummer - 1]

        antal_text = input_func("Ange antal: ").strip()
        try:
            antal = int(antal_text)
            if antal <= 0:
                print_func("Antalet måste vara större än 0.")
                continue
        except ValueError:
            print_func("Ogiltigt antal. Ange ett heltal.")
            continue

        mynt[valor] = mynt.get(valor, 0) + antal

        while True:
            fler = input_func("Vill du lägga till fler mynt? (j/n): ").strip().lower()
            if fler not in ("j", "ja", "n", "nej"):
                print_func("Ogiltigt svar. Svara med 'j' eller 'n'.")
                continue
            break

        if fler in ("n", "nej"):
            break

    total_vikt = total_silver_weight(mynt)
    print_func(f"Total silvervikt: {_formatera_gram(total_vikt)}")
