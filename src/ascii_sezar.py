# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi
# Proje 5: ASCII Dönüştürücü ve Sezar Şifreleme/Çözme Konsolu
# Yusuf Tahir Telli - 26360859014


# Bu fonksiyon girilen metindeki her karakterin ascii kodunu ve ikilik halini tablo gibi yazdırıyor
def ascii_goster(metin):
    print()
    print("Karakter\tOnluk\tİkilik")
    print("-" * 30)
    for karakter in metin:
        sayi = ord(karakter)
        ikilik = format(sayi, "08b")
        # türkçe karakterler ascii tablosunda yok, o yüzden yanına ayrıca yazdırdım
        if sayi > 127:
            print(f"'{karakter}'\t\t{sayi}\t{ikilik} (ASCII dışı)")
        else:
            print(f"'{karakter}'\t\t{sayi}\t{ikilik}")


# Bu fonksiyon tek bir harfi anahtar kadar kaydırıyor, harf değilse hiç dokunmadan geri veriyor
def karakter_kaydir(karakter, anahtar):
    if "A" <= karakter <= "Z":
        # 65 çıkarınca A=0 oluyor, %26 ile de Z'den sonra tekrar A'ya dönüyor
        sira = ord(karakter) - 65
        yeni_sira = (sira + anahtar) % 26
        return chr(yeni_sira + 65)
    elif "a" <= karakter <= "z":
        sira = ord(karakter) - 97
        yeni_sira = (sira + anahtar) % 26
        return chr(yeni_sira + 97)
    else:
        return karakter


# Bu fonksiyon metni harf harf dolaşıp şifreli halini oluşturuyor
def sifrele(metin, anahtar):
    sonuc = ""
    for karakter in metin:
        sonuc = sonuc + karakter_kaydir(karakter, anahtar)
    return sonuc


# Çözmek için harfleri geri kaydırmak yetiyor, o yüzden anahtarı eksi yapıp sifrele'yi çağırdım
def coz(metin, anahtar):
    return sifrele(metin, -anahtar)


# Sayı yerine harf falan girilirse program çökmesin diye try except kullandım
def anahtar_al():
    while True:
        try:
            anahtar = int(input("Anahtar (sayı): "))
            return anahtar
        except ValueError:
            print("Lütfen bir tam sayı girin!")


# Ana menü, kullanıcı 4'e basana kadar dönmeye devam ediyor
def menu():
    while True:
        print()
        print("===== ASCII ve Sezar Şifreleme Konsolu =====")
        print("1- Metnin ASCII Değerlerini Göster")
        print("2- Metni Şifrele")
        print("3- Şifreli Metni Çöz")
        print("4- Çıkış")
        secim = input("Seçiminiz: ")

        if secim == "1":
            metin = input("Metni girin: ")
            ascii_goster(metin)
        elif secim == "2":
            metin = input("Şifrelenecek metni girin: ")
            anahtar = anahtar_al()
            print("Şifreli metin:", sifrele(metin, anahtar))
        elif secim == "3":
            metin = input("Çözülecek metni girin: ")
            anahtar = anahtar_al()
            print("Çözülmüş metin:", coz(metin, anahtar))
        elif secim == "4":
            print("Program kapatılıyor...")
            break
        else:
            print("Hatalı seçim yaptınız, tekrar deneyin.")


menu()
