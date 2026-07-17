from strings.alternating_case import alternating_case, duplicate_characters


def test_alternating_case():
    assert alternating_case("hello") == "hElLo"
    assert alternating_case("qwe rty") == "qWe rTy"


def test_duplicate_characters():
    assert duplicate_characters("ab !") == "aabb  !!"
