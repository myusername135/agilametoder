from silverguiden.meny_silvervikt import berakna_silvervikt

# Hjälpfunktion: kör menyn med förberedda svar och samlar alla utskrifter
def _kor_med_inmatningar(svar):
    iterator = iter(svar)
    utskrifter = []

    def fake_input(_prompt=""):
        return next(iterator)

    def fake_print(*args, **kwargs):
        utskrifter.append(" ".join(str(a) for a in args))

    berakna_silvervikt(input_func=fake_input, print_func=fake_print)
    return "\n".join(utskrifter)

# Flera olika mynt summeras till rätt total silvervikt
def test_berakna_silvervikt_flera_mynt_exempel():
    # 2 mark (6) + 1 skilling (9) -> 12,932 g
    output = _kor_med_inmatningar(["6", "2", "j", "9", "1", "n"])
    assert "12,932 g" in output

# En valör ger rätt silvervikt
def test_berakna_silvervikt_ett_mynt():
    # 2 öre (4) -> 1,552 g
    output = _kor_med_inmatningar(["4", "2", "n"])
    assert "1,552 g" in output

# Ogiltiga inmatningar ger felmeddelanden och menyn fortsätter
def test_berakna_silvervikt_ogiltiga_inmatningar():
    output = _kor_med_inmatningar([
        "abc",
        "99",
        "6", "0",
        "6", "-3",
        "6", "xyz",
        "6", "2", "n",
    ])
    assert "Ogiltigt val" in output
    assert "större än 0" in output
    assert "Ogiltigt antal" in output
    assert "12,415 g" in output
