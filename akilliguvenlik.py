# Kullanıcıdan rol ve güvenlik derecesi bilgilerini alma (Tip dönüşümüne dikkat edilerek)
rol_girdisi = input("Lütfen rolünüzü giriniz (Yönetici / Personel): ")
guvenlik_derecesi = int(input("Lütfen güvenlik derecenizi giriniz: "))

# Girilen rol bilgisini standart küçük harfe dönüştürme (Veri standardizasyonu)
# Not: Türkçe 'İ' harfi sorunlarını önlemek için replace kullanılmıştır.
rol = rol_girdisi.replace("İ", "i").lower().strip()

# İç içe koşullar (if-elif-else merdiveni) ile erişim kontrolü
if rol == "yönetici" or rol == "yonetici":
    print("Erişim izni verildi. Hoş Geldiniz Sayın Yönetici.")

elif rol == "personel":
    if guvenlik_derecesi >= 3:
        print("Erişim izni verildi. Laboratuvar alanına geçebilirsiniz.")
    else:
        print("Erişim engellendi. Yetersiz güvenlik derecesi!")

else:
    print("Hatalı rol tanımlaması! Güvenlik protokolü devreye girdi.")