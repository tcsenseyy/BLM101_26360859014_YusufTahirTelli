# BLM101 Dönem Projesi - ASCII Dönüştürücü ve Sezar Şifreleme

## Öğrenci Bilgileri

- Ad Soyad: Yusuf Tahir Telli
- Öğrenci No: 26360859014
- Ders: BLM101 Bilgisayar Mühendisliğine Giriş

## Proje Konusu

Numaramın son hanesi 4 olduğu için bana düşen proje: 5. Proje - Karakter Temsili ve Metin Gizleme (ASCII Tablosu & Sezar Şifreleme)

Bu projede girilen bir metnin ASCII değerlerini gösteren, metni Sezar yöntemiyle şifreleyen ve şifreli metni çözen bir konsol programı yaptım.

## Kurulum ve Çalıştırma

Programı Python 3.13 ile yazdım ve denedim, bilgisayarda Python 3 yüklü olması yeterli. Ekstra bir kütüphane kullanmadım.

Repoyu indirdikten sonra proje klasöründe şu komutla çalıştırılabilir:

```
python src/ascii_sezar.py
```

Program açılınca menüden 1, 2, 3 veya 4 yazıp Enter'a basarak işlem seçiliyor. Kodun tamamı `src` klasöründeki `ascii_sezar.py` dosyasında.

## Proje ve Algoritma Açıklaması

### Genel Mantık

Bilgisayar harfleri olduğu gibi saklayamaz, her karakteri bir sayı olarak tutar. ASCII tablosunda her karakterin bir numarası var, mesela `A = 65`, `a = 97`. Python'da `ord()` fonksiyonu bir karakterin sayısını, `chr()` fonksiyonu da sayının hangi karakter olduğunu veriyor. Projede şifreleme ve ASCII gösterme kısımlarında hep bu iki fonksiyonu kullandım.

### Fonksiyonlar

- `ascii_goster(metin)`: Metindeki her karakterin onluk ve ikilik ASCII değerini tablo şeklinde yazdırır.
- `karakter_kaydir(karakter, anahtar)`: Tek bir harfi anahtar kadar kaydırır. Harf değilse karakteri aynen geri döndürür.
- `sifrele(metin, anahtar)`: Metindeki bütün karakterleri `karakter_kaydir` ile kaydırıp şifreli metni oluşturur.
- `coz(metin, anahtar)`: Şifreli metni çözer. Bunun için `sifrele` fonksiyonunu eksi anahtarla çağırıyor.
- `anahtar_al()`: Kullanıcıdan anahtarı alır, sayı girilmezse tekrar ister.
- `menu()`: Menüyü gösterir ve seçilen işleme göre ilgili fonksiyonu çalıştırır.

### 1- ASCII Değerlerini Gösterme

Metindeki her karakterin sayısı `ord()` ile bulunuyor, sonra `format(sayi, "08b")` ile ikilik sayıya çevriliyor. Buradaki `08b` sayının en az 8 haneli olmasını, eksik kalan yerlerin başına 0 konmasını sağlıyor. Örneğin:

```
'A' -> 65 -> 01000001
```

Türkçe harfler (ç, ğ, ş gibi) ASCII tablosunda olmadığı için değerleri 127'den büyük çıkıyor. Program bu karakterlerin yanına "(ASCII dışı)" yazıyor.

### 2- Sezar Şifreleme

Sezar şifrelemesinde her harf alfabede anahtar kadar ileri kaydırılıyor. Anahtar 3 ise A, D olur; B, E olur.

Burada dikkat edilmesi gereken yer alfabenin sonu. Mesela Z'yi 3 kaydırınca ASCII tablosunda harf olmayan karakterlere geçiliyor. Bu yüzden mod 26 kullandım. Yaptığım işlem şöyle:

1. Harfin ASCII değerinden 65 çıkarıyorum, böylece A=0, B=1 ... Z=25 oluyor.
2. Bu sayıya anahtarı ekliyorum.
3. Sonucun 26'ya göre modunu alıyorum, 25'i geçerse başa dönüyor.
4. Tekrar 65 ekleyip `chr()` ile harfe çeviriyorum.

Örnek olarak Y harfini 3 anahtarla şifreleyince:

```
ord('Y') = 89
89 - 65 = 24
24 + 3 = 27
27 % 26 = 1
1 + 65 = 66
chr(66) = 'B'
```

Küçük harflerde de aynı şeyi yapıyorum, sadece 65 yerine 97 kullanılıyor.

Boşluk, noktalama işaretleri, rakamlar ve Türkçe harfler değiştirilmiyor. Bunun için kodda `"A" <= karakter <= "Z"` ve `"a" <= karakter <= "z"` kontrolleri var, bu aralıkta olmayan karakter olduğu gibi kalıyor.

### 3- Şifre Çözme

Şifreyi çözmek için harfleri anahtar kadar geri kaydırmak yetiyor. O yüzden çözme için ayrı bir algoritma yazmadım, `coz` fonksiyonu `sifrele` fonksiyonunu eksi anahtarla çağırıyor. Python'da `%` işlemi negatif sayıda da pozitif sonuç verdiği için A'dan geri gidince Z'ye dönülüyor.

## Örnek Çıktı

```
===== ASCII ve Sezar Şifreleme Konsolu =====
1- Metnin ASCII Değerlerini Göster
2- Metni Şifrele
3- Şifreli Metni Çöz
4- Çıkış
Seçiminiz: 2
Şifrelenecek metni girin: MERHABA Dunya, xyz!
Anahtar (sayı): 3
Şifreli metin: PHUKDED Gxqbd, abc!
```

```
Seçiminiz: 1
Metni girin: Az!

Karakter	Onluk	İkilik
------------------------------
'A'		65	01000001
'z'		122	01111010
'!'		33	00100001
```
