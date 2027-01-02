# b) Dinamik veri kümesini başlatma
sepet_listesi = []

print("--- Kod-Asistan Sepet Güncelleme Modülü ---")
print("Ürün fiyatını giriniz (Bitirmek için 'HESAPLA' yazınız):")

# Veri toplama akışı için sonsuz döngü
while True:
    # c) Girdiyi ham metin olarak alıp .upper().strip() süzgecinden geçirme
    girdi = input("Fiyat veya komut: ").upper().strip()

    # ç) Girdi kontrolü (Komut mu yoksa sayısal değer mi?)
    if girdi == "HESAPLA":
        break  # Döngüyü kır ve hesaplama aşamasına geç
    else:
        try:
            fiyat = float(girdi)
            
            # Sıfır veya negatif fiyat kontrolü
            if fiyat <= 0:
                print("Uyarı: Geçersiz fiyat! Lütfen sıfırdan büyük bir değer giriniz.")
                continue  # Listeye eklemeden doğrudan sonraki adıma atla
            
            # Geçerli fiyatı listeye ekle
            sepet_listesi.append(fiyat)
            print(f"{fiyat} TL sepete eklendi.")
            
        except ValueError:
            # Sayı veya "HESAPLA" dışında geçersiz bir metin girilirse programın çökmesini engeller
            print("Hata: Lütfen geçerli bir sayısal fiyat veya 'HESAPLA' komutunu giriniz.")
            continue

# d) Döngü sonrasında listedeki tüm fiyatları for döngüsüyle tarayıp toplama
toplam_tutar = 0.0
for urun_fiyati in sepet_listesi:
    toplam_tutar += urun_fiyati

# Sonucu f-string standardıyla ekrana basma
print("\n--- Sepet Özeti ---")
print(f"Sepetteki Ürün Sayısı: {len(sepet_listesi)}")
print(f"Sepetin Toplam Tutarı: {toplam_tutar:.2f} TL")