import math

ogrenci = {
    "Ad" : "Aylin",
    "Soyad" : "Göktuğ",
    "Bölüm" : "Matematik",
    "Numara" : "9510001",
    "tc_kimlik" : "12796020018"
}
# Key anahtar değerleri benzersiz olmalı, value değerleri ise aynı olabilir

email = {"aylingoktug@gmail.com".endswith("@gmail.com")}
print(email)

sonuc="asd".upper()
print(sonuc)

pin1 = 1234
pin2 = "1234"

print(123 + 456)
print("123" + "456")

print(ogrenci)

print("Öğrencinin Bölümü : ")
print(ogrenci["Bölüm"])
print(ogrenci.keys())
print(ogrenci.keys())

ders_notlari = [75,85, 95, 45, 80]
print(ders_notlari)

print("3. sıradaki sayı : ")
print(ders_notlari[2])

print("3. indexteki sıradaki sayı : ")
print(ders_notlari[3])

ders_adlari = ["Matematik", "Fizik", "Veri Tabanı", "Türk Dili ve Edebiyatı", "Web Programlama"]
print(ders_adlari[2])

metin=ders_adlari[0] + " dersinden " + str(ders_notlari[0]) + " notu girilmiştir."
print(metin)

metin=ders_adlari[1] + " dersinden " + str(ders_notlari[1]) + " notu girilmiştir."
print(metin)

en_yuksek_not = max(ders_notlari)
print(f"En yüksek not : {en_yuksek_not}")

en_dusuk_not = min(ders_notlari)
print(f"En düşük not : {en_dusuk_not}")

toplam_ders_notu = sum(ders_notlari)
print(f"Toplam Ders Notu : {toplam_ders_notu}")

e_sayisi = math.e
print(f"e sayısı : {e_sayisi}")

pi_sayisi = math.pi
print(f"pi sayısı : {pi_sayisi}")

faktoriyel = math.factorial(5)
print(f"faktöriyel : {faktoriyel}")

eleman_sayisi = len(ders_notlari)
print(f"Eleman Sayısı : {eleman_sayisi}")

ortalama = toplam_ders_notu / eleman_sayisi
print(f"Ortalama Not : {ortalama}")

harf_durumu = None
ders_durumu = None

if ortalama >= 90 and ortalama <= 100:
    harf_durumu="AA"
    ders_durumu="Pekiyi"
elif 84<=ortalama<=89:
    harf_durumu="BA"
    ders_durumu="İyi Pekiyi"
elif 80<= ortalama <= 85:
    harf_durumu="BB"
    ders_durumu="İyi"
elif 60 <= ortalama <= 65:
    harf_durumu="DD"
    ders_durumu="Geçer"
elif 65 <= ortalama <= 79:
    harf_durumu = "CC"
    ders_durumu = "Orta"
else:
    print("Lütfen ortalama değerini hesaplarken 0 ile 100 arası değer giriniz...")

ders_notu = f"Ders Durumu : {ders_durumu}, Harf Notu : {harf_durumu}, Ders Ortalaması : {ortalama}"
print(ders_notu)