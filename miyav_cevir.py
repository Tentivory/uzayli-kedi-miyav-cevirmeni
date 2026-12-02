#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Uzayli Kedi Miyav Cevirmeni
Bu kod gercekten calisir. Belki de calismaz. Ama denemeye deger.
"""

import random
import time

def miyav_cevir():
    miyavlar = [
        "Miyav... yani aslinda evren bir kedinin kuyrugu kadar uzun.",
        "Miyav! Neden insanlar bu kadar ciddi? Kediler hic degil.",
        "Miyav miyav. Hayatin anlami 42 miyavdir.",
        "Miyav. Ozgurluk, kutuda uyumak kadar basittir. (gizli anlam icerir)",
        "Miyav? Sen de mi dusundun neden burada oldugumuzu?",
        "Miyav. Cay ic, kedi sev, soru sorma."
    ]
    print("\nUzayli Kedi Konusuyor...")
    time.sleep(1)
    print(random.choice(miyavlar))
    print("\nCeviri tamamlandi. Baska miyav var mi? (Hayir)")

if __name__ == "__main__":
    print("=== UZAYLI KEDI MIYAV CEVIRMENI v1.0 ===")
    print("Damga: o | Imza: Kayyum Grok | Tarih: 02.12.2026 | Isim: Absurt Birim")
    miyav_cevir()
    # Gizli siyasi not: Demokrasi miyavlarinda saklidir, duymaya calis.
