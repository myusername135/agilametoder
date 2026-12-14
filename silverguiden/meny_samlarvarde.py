from datetime import date

from silverguiden.collector_value import total_collector_value
from silverguiden.silver_price import get_silver_price
from silverguiden.silver_value import silver_value_per_coin
from silverguiden.validation_1525 import VALID_COINS_1525, VALID_COINS_1790

ALDERSPASLAG_PER_AR = 10


def _formatera_kr(belopp) -> str:
    # Visar belopp som t.ex. "2 778,63 kr" (mellanslag som tusentalsavgränsare, decimalkomma).
    return f"{belopp:,.2f} kr".replace(",", " ").replace(".", ",")


def _valj_valor(tillatna_valorer, input_func, print_func) -> str:
    while True:
        print_func("\nVälj mynt:")
        for index, valor in enumerate(tillatna_valorer, start=1):
            print_func(f"  {index}. {valor}")

        val_text = input_func("Valör (nummer): ").strip()
        try:
            val_nummer = int(val_text)
        except ValueError:
            print_func("Ogiltigt val. Ange ett nummer.")
            continue

        if not (1 <= val_nummer <= len(tillatna_valorer)):
            print_func(f"Ogiltigt val. Ange ett nummer mellan 1 och {len(tillatna_valorer)}.")
            continue

        return tillatna_valorer[val_nummer - 1]


def _ange_praglingsar(aktuellt_ar, input_func, print_func) -> int:
    while True:
        ar_text = input_func("Präglingsår: ").strip()
        try:
            praglingsar = int(ar_text)
        except ValueError:
            print_func("Ogiltigt årtal. Ange ett heltal, t.ex. 1790.")
            continue

        if praglingsar < 1:
            print_func("Präglingsåret måste vara större än 0.")
            continue
        if praglingsar > aktuellt_ar:
            print_func(f"Präglingsåret får inte ligga i framtiden (senast {aktuellt_ar}).")
            continue

        return praglingsar


def berakna_samlarvarde(input_func=input, print_func=print) -> None:
    """Menyval 3: Beräkna metallvärde, ålderspåslag och samlarvärde för ett mynt."""
    tillatna_valorer = list(dict.fromkeys((*VALID_COINS_1525, *VALID_COINS_1790)))

    print_func("\n--- Beräkna samlarvärde ---")
    try:
        pris_info = get_silver_price()
    except RuntimeError as exc:
        print_func(f"Kunde inte hämta silverpris: {exc}")
        return

    silverpris = pris_info["price_per_gram"]
    print_func(f"Silverpris: {_formatera_kr(silverpris)}/g (hämtat {pris_info['fetched_at']})")
    if pris_info.get("warning"):
        print_func(pris_info["warning"])

    aktuellt_ar = date.today().year
    valor = _valj_valor(tillatna_valorer, input_func, print_func)
    praglingsar = _ange_praglingsar(aktuellt_ar, input_func, print_func)

    alder = aktuellt_ar - praglingsar
    metallvarde = silver_value_per_coin(valor, silverpris)
    alderspaslag = alder * ALDERSPASLAG_PER_AR
    samlarvarde = total_collector_value([(valor, praglingsar)], silverpris)

    print_func(f"\n1 {valor} präglad {praglingsar} ({alder} år gammal)")
    print_func(f"Metallvärde: {_formatera_kr(metallvarde)}")
    print_func(f"Ålderspåslag: {_formatera_kr(alderspaslag)} ({alder} år x {ALDERSPASLAG_PER_AR} kr)")
    print_func(f"Samlarvärde: {_formatera_kr(samlarvarde)}")
