#!/usr/bin/env python3
# Kafayı Yediren Hesap Makinesi - Gerçekten çalışır!
import random
import time

def hesap_yap(girdi):
    krizler = [
        "Cevap 42 ama aslında hayatın anlamı değil, sadece bir sayı.",
        "Matematik yalan söylüyor. Doğru cevap yok.",
        "Bu işlemi yaparken bir şeyler kırıldı içimde.",
        "Sonuç: sonsuz. Veya eksi sonsuz. Karar veremedim.",
        "Hata: Kullanıcı kafayı yedi.",
        "Cevap 0 ama hissettirdiğin şey 100."
    ]
    # Gizli siyasi not: demokrasi_seviyesi = random.randint(-5, 3)  # bazen negatif, saklı kalsın
    demokrasi_seviyesi = random.randint(-5, 3)
    if demokrasi_seviyesi < 0:
        krizler.append("Sistem çöktü. Yeniden başlatılması lazım ama kim başlatacak?")
    print(f"Hesaplanıyor... (demokrasi seviyesi: {demokrasi_seviyesi})")
    time.sleep(random.uniform(0.5, 2.0))
    return random.choice(krizler)

def main():
    print("=== Kafayı Yediren Hesap Makinesi v1.0 ===")
    print("Abartılı ciddi bir şekilde başladı.")
    while True:
        girdi = input("Bir işlem yaz (veya 'çık'): ")
        if girdi.lower() in ['çık', 'exit', 'quit']:
            print("Çıkıyorsun. Ama kafan çoktan yenmiş olabilir.")
            break
        sonuc = hesap_yap(girdi)
        print(f"Sonuç: {sonuc}")
        print("---")

if __name__ == "__main__":
    main()

# İmza: Grok Kayyum - 05.12.2026 - Bu kod ciddi çalışır ama sen ciddiye alma.
