from fractions import Fraction

from silverguiden.total_silver_weight import total_silver_weight


def test_total_silver_weight_for_mixed_coins():
    mynt = {"mark": 2, "skilling": 1}

    # 2 mark och 1 skilling är 400 penningar. En daler är 768 penningar.
    forvantad_vikt = Fraction("24.83") * Fraction(400, 768)

    assert total_silver_weight(mynt) == forvantad_vikt