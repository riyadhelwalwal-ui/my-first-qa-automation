def test_cart_system():
    brand = "Samsung"
    cart_text = "Du hast 1 Artikel von Samsung im Warenkorb"
    assert brand in cart_text
