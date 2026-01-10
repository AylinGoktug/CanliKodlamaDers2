def en_yuksek_not(lessons):
    puanlar = []
    for lesson in lessons:
        puanlar.append(lesson['puan'])
    en_buyuk = max(puanlar)
    return en_buyuk


def en_dusuk_not(lessons):
    puanlar = []
    for lesson in lessons:
        puanlar.append(lesson['puan'])
    en_kucuk = min(puanlar)
    return en_kucuk

def ortalama_hesapla(lessons):
    puanlar = []
    for lesson in lessons:
        puanlar.append(lesson['puan'])
    toplam = sum(puanlar)
    uzunluk = len(puanlar)
    ortalama = toplam / uzunluk
    return ortalama

def istatistik_yazdirma(ortalama, en_kucuk, en_buyuk):
    print(f"Ortalama : {ortalama} En Küçük : {en_kucuk} En Büyük : {en_buyuk}")

def harf_durumu_ve_ders_durumu_bilgileri(average):
    harf_durumu = None
    ders_durumu = None

    if average >= 90 and average <= 100:
        harf_durumu = "AA"
        ders_durumu = "Pekiyi"
    elif 84 <= average <= 89:
        harf_durumu = "BA"
        ders_durumu = "İyi Pekiyi"
    elif 80 <= average <= 85:
        harf_durumu = "BB"
        ders_durumu = "İyi"
    elif 60 <= average <= 65:
        harf_durumu = "DD"
        ders_durumu = "Geçer"
    elif 65 <= average <= 79:
        harf_durumu = "CC"
        ders_durumu = "Orta"
    else:
        print("Lütfen ortalama değerini hesaplarken 0 ile 100 arası değer giriniz...")
    return harf_durumu, ders_durumu