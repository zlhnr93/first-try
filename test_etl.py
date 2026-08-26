from etl import veri_isleme

def test_toplam():
    # 5 + 10 = 15 etmeli. Hata var mi kontrol et!
    assert veri_isleme(5, 10) == 15