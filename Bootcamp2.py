# 1 

sayi = int(input("Bir sayı giriniz:"))

if sayi > 0:
    if sayi % 2 == 0:
        print("Pozitif Çift")
    else:
        print("Pozitif Tek")

elif sayi < 0:
    if sayi % 2 == 0:
        print("Negatif Çift")
    else:
        print("Negatif Tek")

else:
    print("Sıfır (ne pozitif ne negatif, çift kabul edilir)")

# 2

kelime = input("Bir kelime giriniz:")

frekans = {}   

for harf in kelime:
    if harf in frekans:
        frekans[harf] += 1   
    else:
        frekans[harf] = 1    

print(frekans)

# 3

sifre = input("Lütfen şifrenizi giriniz:")

uzunluk = len(sifre) >= 8
buyuk_harf = any(i.isupper() for i in sifre)
rakam = any(i.isdigit() for i in sifre)

if uzunluk and buyuk_harf and rakam:
      print("Girdiğiniz şifre geçerli")
else:
      print("Girdiğiniz şifre geçersiz")
      if not uzunluk:
            print("Şifre 8 karakterden az olamaz")
      if not buyuk_harf:
            print("Şifreniz en az bir büyük harf içermeli")
      if not rakam:
            print("Şifreniz en az bir rakam içermelidir")
print(sifre)

# 4

liste = [12, 4, 9, 25, 30, 7, 18]
ortalama = sum(liste) / len(liste)

# Ortalamadan büyük sayıları yeni listeye at
buyukler = [x for x in liste if x > ortalama]

print(f"Listenin ortalaması: {ortalama}")
print(f"Ortalamadan büyük sayılar: {buyukler}")

# 5 

for i in range(1,6):
     print(i*"*")

# 6

toplam = 0
adet = 0

while True:
     sayı = int(input("Bir sayı giriniz"))
     if sayı == 0:
          break
     
     toplam += sayı
     adet += 1

if adet > 0:
     ortalama = toplam / adet
     print(f"Girilen sayıların toplamı: {toplam}")
     print(f"Girilen sayıların ortalaması: {ortalama}")
else:
    print("Hiç sayı girilmedi.")
     
# 7

kelime = input("Bir kelime giriniz:")

if kelime == kelime[::-1]:
     print("Polindrom:", kelime)
else:
     print("Polindrom değil:", kelime)

# 8

kare = []
for i in range(1,101):
     if i % 3 == 0 and i % 5 == 0:
        kare.append(i**2)
print(kare)

# 9

cumle = input("Lütfen bir cümle yazınız")

kelimeler = cumle.split()
yeni_kelimeler = []
for kelime in kelimeler:
     yeni_kelimeler.append(kelime.capitalize())
yeni_cumle = ' '.join(yeni_kelimeler)
print("yeni cumle:", yeni_cumle)

# 10

yorumlar = []

for i in range(5):
     yorum = input(f"{1+i}. yorum giriniz")
     yorumlar.append(yorum)
uzunluklar = [len(y) for y in yorumlar]
iyi_sayısı = sum(1 for y in yorumlar if "iyi" in y.lower())
en_uzun_yorum = max(yorumlar, key = len)
en_kısa_yorum = min(yorumlar, key = len)
ortalama = sum(uzunluklar) / len(uzunluklar)

print("\n--- Analiz Sonuçları ---")
print("Yorumlar:", yorumlar)
print("Her yorumun uzunluğu:", uzunluklar)
print(f'"iyi" kelimesi geçen yorum sayısı: {iyi_sayısı}')
print("En uzun yorum:", en_uzun_yorum)
print("En kısa yorum:", en_kısa_yorum)
print(f"Tüm yorumların ortalama uzunluğu: {ortalama:.2f}")

