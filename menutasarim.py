while True:
    print("\n--- KULLANICI MENÜSÜ ---")
    print("1 - Sepet ve İndirim Hesaplama Modülü")
    print("2 - Sistem Durum Raporu")
    print("3 - Çıkış")

    secim = input("Lütfen bir işlem seçiniz (1-3): ").strip()

    if secim == "1":
        print("Sepet ve indirim hesaplama modülü çalıştırılıyor...")
        # Buraya sepet ve indirim hesaplama işlemleri eklenebilir.
    elif secim == "2":
        print("Sistem durum raporu hazırlanıyor: Tüm sistemler aktif ve sorunsuz.")
    elif secim == "3":
        print("Programdan güvenli şekilde çıkılıyor. İyi günler!")
        break
    else:
        print("Hatalı giriş yaptınız! Lütfen sadece 1, 2 veya 3 giriniz.")