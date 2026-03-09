#!/usr/bin/env python3
"""
passgen - Özel Şifre ve Kombinasyon Üretici
Kullanım: passgen [seçenekler]
"""

import argparse
import random
import string
import sys
import itertools
import os

# Renkler
class Renk:
    KIRMIZI = '\033[91m'
    YESIL = '\033[92m'
    SARI = '\033[93m'
    MAVI = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    BEYAZ = '\033[97m'
    KALIN = '\033[1m'
    SIFIRLA = '\033[0m'

BANNER = f"""
{Renk.CYAN}{Renk.KALIN}
 ██████╗  █████╗ ███████╗███████╗ ██████╗ ███████╗███╗   ██╗
 ██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝ ██╔════╝████╗  ██║
 ██████╔╝███████║███████╗███████╗██║  ███╗█████╗  ██╔██╗ ██║
 ██╔═══╝ ██╔══██║╚════██║╚════██║██║   ██║██╔══╝  ██║╚██╗██║
 ██║     ██║  ██║███████║███████║╚██████╔╝███████╗██║ ╚████║
 ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝
{Renk.SIFIRLA}{Renk.SARI}          Özel Şifre & Kombinasyon Üretici v1.0{Renk.SIFIRLA}
"""

def rastgele_sifre_uret(uzunluk, buyuk=True, kucuk=True, rakam=True, ozel=True, ozel_karakter_seti=None):
    """Rastgele şifre üret"""
    karakter_havuzu = ""
    
    if buyuk:
        karakter_havuzu += string.ascii_uppercase
    if kucuk:
        karakter_havuzu += string.ascii_lowercase
    if rakam:
        karakter_havuzu += string.digits
    if ozel:
        if ozel_karakter_seti:
            karakter_havuzu += ozel_karakter_seti
        else:
            karakter_havuzu += "!@#$%^&*()-_=+[]{}|;:,.<>?"

    if not karakter_havuzu:
        print(f"{Renk.KIRMIZI}[HATA] En az bir karakter türü seçilmeli!{Renk.SIFIRLA}")
        sys.exit(1)

    # Güçlü şifre: her türden en az 1 karakter garantile
    sifre = []
    if buyuk: sifre.append(random.choice(string.ascii_uppercase))
    if kucuk: sifre.append(random.choice(string.ascii_lowercase))
    if rakam: sifre.append(random.choice(string.digits))
    if ozel:
        kaynak = ozel_karakter_seti if ozel_karakter_seti else "!@#$%^&*()-_=+[]{}|;:,.<>?"
        sifre.append(random.choice(kaynak))

    kalan = uzunluk - len(sifre)
    sifre += random.choices(karakter_havuzu, k=kalan)
    random.shuffle(sifre)
    return "".join(sifre)


def kombinasyon_uret(karakterler, uzunluk, tekrar=True):
    """Belirtilen karakterlerden tüm kombinasyonları üret"""
    if tekrar:
        return ["".join(k) for k in itertools.product(karakterler, repeat=uzunluk)]
    else:
        return ["".join(k) for k in itertools.permutations(karakterler, uzunluk)]


def kelime_tabanli_uret(kelimeler, separator="-", buyuk_harf=False, rakam_ekle=True, ozel_ekle=True):
    """Kelime tabanlı şifre üret (passphrase)"""
    secilen = random.sample(kelimeler, min(4, len(kelimeler)))
    
    if buyuk_harf:
        secilen = [k.capitalize() for k in secilen]
    
    sifre = separator.join(secilen)
    
    if rakam_ekle:
        sifre += str(random.randint(10, 999))
    if ozel_ekle:
        sifre += random.choice("!@#$%&*")
    
    return sifre


def sifre_gucu_hesapla(sifre):
    """Şifre gücünü hesapla"""
    puan = 0
    detay = []

    if len(sifre) >= 8:
        puan += 1
    if len(sifre) >= 12:
        puan += 1
        detay.append("✓ Uzunluk yeterli (12+)")
    if len(sifre) >= 16:
        puan += 1
        detay.append("✓ Uzunluk çok iyi (16+)")
    
    if any(c.isupper() for c in sifre):
        puan += 1
        detay.append("✓ Büyük harf içeriyor")
    if any(c.islower() for c in sifre):
        puan += 1
        detay.append("✓ Küçük harf içeriyor")
    if any(c.isdigit() for c in sifre):
        puan += 1
        detay.append("✓ Rakam içeriyor")
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in sifre):
        puan += 1
        detay.append("✓ Özel karakter içeriyor")

    if puan <= 2:
        seviye = f"{Renk.KIRMIZI}ZAYIF{Renk.SIFIRLA}"
    elif puan <= 4:
        seviye = f"{Renk.SARI}ORTA{Renk.SIFIRLA}"
    elif puan <= 6:
        seviye = f"{Renk.YESIL}GÜÇLÜ{Renk.SIFIRLA}"
    else:
        seviye = f"{Renk.CYAN}ÇOK GÜÇLÜ{Renk.SIFIRLA}"

    return seviye, detay


def dosyaya_kaydet(sifreler, dosya_yolu):
    """Şifreleri dosyaya kaydet"""
    with open(dosya_yolu, "w") as f:
        for s in sifreler:
            f.write(s + "\n")
    print(f"{Renk.YESIL}[✓] {len(sifreler)} şifre '{dosya_yolu}' dosyasına kaydedildi.{Renk.SIFIRLA}")


def main():
    parser = argparse.ArgumentParser(
        description="passgen - Özel Şifre & Kombinasyon Üretici",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog=f"""
{Renk.KALIN}ÖRNEKLER:{Renk.SIFIRLA}
  passgen                          → 1 adet 16 karakterli güçlü şifre
  passgen -n 10                    → 10 adet şifre
  passgen -u 20                    → 20 karakter uzunlukta şifre
  passgen --sadece-rakam           → Sadece rakamlardan şifre
  passgen --karakter "abc123" -u 4 → Sadece abc123 karakterlerinden 4 haneli kombinasyonlar
  passgen --kombinasyon "0123" -u 3 --tum-kombinasyonlar → 3 haneli tüm olası kombinasyonlar
  passgen --passphrase             → Kelime tabanlı şifre (hatırlaması kolay)
  passgen -n 5 --kaydet sifreler.txt → Şifreleri dosyaya kaydet
        """
    )

    # Temel seçenekler
    parser.add_argument("-n", "--adet", type=int, default=1, help="Üretilecek şifre sayısı (varsayılan: 1)")
    parser.add_argument("-u", "--uzunluk", type=int, default=16, help="Şifre uzunluğu (varsayılan: 16)")
    
    # Karakter türleri
    karakter_grubu = parser.add_argument_group("Karakter Seçenekleri")
    karakter_grubu.add_argument("--no-buyuk", action="store_true", help="Büyük harf kullanma")
    karakter_grubu.add_argument("--no-kucuk", action="store_true", help="Küçük harf kullanma")
    karakter_grubu.add_argument("--no-rakam", action="store_true", help="Rakam kullanma")
    karakter_grubu.add_argument("--no-ozel", action="store_true", help="Özel karakter kullanma")
    karakter_grubu.add_argument("--sadece-rakam", action="store_true", help="Sadece rakam kullan (PIN için)")
    karakter_grubu.add_argument("--sadece-harf", action="store_true", help="Sadece harf kullan")
    karakter_grubu.add_argument("--ozel-karakterler", type=str, help='Özel karakter seti örn: "!@#"')
    
    # Özel modlar
    mod_grubu = parser.add_argument_group("Özel Modlar")
    mod_grubu.add_argument("--karakter", type=str, help="Bu karakterlerden şifre üret")
    mod_grubu.add_argument("--kombinasyon", type=str, help="Bu karakterlerin TÜM kombinasyonlarını üret")
    mod_grubu.add_argument("--tum-kombinasyonlar", action="store_true", help="--kombinasyon ile: tüm olasılıkları listele")
    mod_grubu.add_argument("--tekrarsiz", action="store_true", help="Kombinasyonda karakter tekrarı olmasın")
    mod_grubu.add_argument("--passphrase", action="store_true", help="Kelime tabanlı şifre üret")
    mod_grubu.add_argument("--kelimeler", nargs="+", help="Passphrase için kullanılacak kelimeler")
    
    # Çıktı seçenekleri
    cikti_grubu = parser.add_argument_group("Çıktı Seçenekleri")
    cikti_grubu.add_argument("--kaydet", type=str, metavar="DOSYA", help="Şifreleri dosyaya kaydet")
    cikti_grubu.add_argument("--gizle-banner", action="store_true", help="Banner'ı gösterme")
    cikti_grubu.add_argument("--guc-analiz", action="store_true", help="Şifre gücünü analiz et")
    cikti_grubu.add_argument("--sessiz", action="store_true", help="Sadece şifreleri yazdır (script için)")

    args = parser.parse_args()

    # Sessiz mod değilse banner göster
    if not args.sessiz and not args.gizle_banner:
        print(BANNER)

    sifreler = []

    # === KOMBİNASYON MODU ===
    if args.kombinasyon:
        karakter_seti = list(set(args.kombinasyon))  # tekrar eden karakterleri temizle
        
        if not args.sessiz:
            print(f"{Renk.MAVI}[*] Karakter seti: {Renk.KALIN}{''.join(sorted(karakter_seti))}{Renk.SIFIRLA}")
            print(f"{Renk.MAVI}[*] Kombinasyon uzunluğu: {args.uzunluk}{Renk.SIFIRLA}")
        
        if args.tum_kombinasyonlar:
            tum = kombinasyon_uret(karakter_seti, args.uzunluk, tekrar=not args.tekrarsiz)
            toplam = len(tum)
            
            if not args.sessiz:
                print(f"{Renk.SARI}[!] Toplam {toplam} kombinasyon üretildi.{Renk.SIFIRLA}\n")
            
            if toplam > 10000 and not args.kaydet:
                print(f"{Renk.KIRMIZI}[!] {toplam} kombinasyon çok fazla! --kaydet ile dosyaya kaydedin.{Renk.SIFIRLA}")
                print(f"    Örnek: passgen --kombinasyon \"{args.kombinasyon}\" -u {args.uzunluk} --tum-kombinasyonlar --kaydet kombinasyonlar.txt")
                sys.exit(0)
            
            sifreler = tum
            if not args.kaydet:
                for s in sifreler:
                    print(s)
        else:
            # Rastgele kombinasyonlar
            for _ in range(args.adet):
                if args.tekrarsiz:
                    s = "".join(random.sample(karakter_seti, min(args.uzunluk, len(karakter_seti))))
                else:
                    s = "".join(random.choices(karakter_seti, k=args.uzunluk))
                sifreler.append(s)

    # === PASSPHRASE MODU ===
    elif args.passphrase:
        varsayilan_kelimeler = [
            "elma", "masa", "kapı", "güneş", "deniz", "dağ", "yol", "ev", "araba",
            "kitap", "kalem", "çiçek", "nehir", "bulut", "yıldız", "ay", "rüzgar",
            "ateş", "su", "toprak", "ağaç", "kuş", "balık", "aslan", "fil",
            "mavi", "kırmızı", "yeşil", "sarı", "siyah", "beyaz", "mor", "turuncu"
        ]
        kelimeler = args.kelimeler if args.kelimeler else varsayilan_kelimeler
        
        for _ in range(args.adet):
            s = kelime_tabanli_uret(kelimeler)
            sifreler.append(s)

    # === ÖZEL KARAKTER MODU ===
    elif args.karakter:
        karakter_seti = list(args.karakter)
        for _ in range(args.adet):
            s = "".join(random.choices(karakter_seti, k=args.uzunluk))
            sifreler.append(s)

    # === NORMAL RASTGELE MOD ===
    else:
        if args.sadece_rakam:
            buyuk, kucuk, rakam, ozel = False, False, True, False
        elif args.sadece_harf:
            buyuk, kucuk, rakam, ozel = True, True, False, False
        else:
            buyuk = not args.no_buyuk
            kucuk = not args.no_kucuk
            rakam = not args.no_rakam
            ozel = not args.no_ozel

        for _ in range(args.adet):
            s = rastgele_sifre_uret(
                uzunluk=args.uzunluk,
                buyuk=buyuk,
                kucuk=kucuk,
                rakam=rakam,
                ozel=ozel,
                ozel_karakter_seti=args.ozel_karakterler
            )
            sifreler.append(s)

    # === ÇIKTI ===
    if not args.tum_kombinasyonlar or (args.tum_kombinasyonlar and args.kaydet):
        for i, sifre in enumerate(sifreler):
            if args.sessiz:
                print(sifre)
            else:
                if args.adet == 1 and not args.tum_kombinasyonlar:
                    print(f"\n  {Renk.YESIL}{Renk.KALIN}» {sifre}{Renk.SIFIRLA}\n")
                else:
                    print(f"  {Renk.CYAN}{i+1:3}.{Renk.SIFIRLA} {Renk.YESIL}{sifre}{Renk.SIFIRLA}")
                
                if args.guc_analiz:
                    seviye, detay = sifre_gucu_hesapla(sifre)
                    print(f"       Güç: {seviye}")
                    for d in detay:
                        print(f"       {Renk.MAVI}{d}{Renk.SIFIRLA}")

    # Dosyaya kaydet
    if args.kaydet:
        dosyaya_kaydet(sifreler, args.kaydet)

    if not args.sessiz and not args.tum_kombinasyonlar:
        print()


if __name__ == "__main__":
    main()
