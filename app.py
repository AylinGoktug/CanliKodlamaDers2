from business import en_yuksek_not, en_dusuk_not, ortalama_hesapla, istatistik_yazdirma, \
    harf_durumu_ve_ders_durumu_bilgileri

ogrenci = {
    "Ad" : "Aylin",
    "Soyad" : "Göktuğ",
    "Bölüm" : "Matematik",
    "Numara" : "9510001",
    "tc_kimlik" : "12796020018"
}

dersler_ve_notlar = [
    {'ders' : 'Matematik', 'puan' : 75},
    {'ders' : 'Fizik', 'puan' : 85},
    {'ders' : 'Veri Tabanı', 'puan' : 95},
    {'ders' : 'Türk Dili Edebiyatı', 'puan' : 45},
    {'ders' : 'Web Programlama', 'puan' : 80}
]

for lesson in dersler_ve_notlar:
    print(lesson["ders"])

for lesson in dersler_ve_notlar:
    print(lesson["puan"])

max_not = en_yuksek_not(dersler_ve_notlar)
print(f"En yüksek Not : {max_not}")

min_not = en_dusuk_not(dersler_ve_notlar)
print(f"En düşük Not {min_not}")

ortalama = ortalama_hesapla(dersler_ve_notlar)
print(f"Notların Ortalaması : {ortalama}")

istatistik_yazdirma(ortalama, min_not, max_not)

istatistik_yazdirma(ortalama=ortalama, en_buyuk=max_not, en_kucuk=min_not)

harf_durumu, ders_durumu = harf_durumu_ve_ders_durumu_bilgileri(ortalama)

print(harf_durumu)
print(ders_durumu)