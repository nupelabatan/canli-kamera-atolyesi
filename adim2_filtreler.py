# ADIM 2 — Geçen haftanın filtreleri canlı görüntüde.
# 0-5 filtre seçer, q çıkar.

import time
import cv2

from src.core import islemler as F
from src.core.efektler import FpsSayaci, yaz
from src.gui.kaynak import goster, kareler

KAYNAK = "ornek/oda.mp4"

# Filtre sözlüğü
FILTRELER = {
    "0": ("Normal", lambda kare: kare),
    "1": ("Gri Tonlama", F.gri),
    "2": ("Negatif", F.negatif),
    "3": ("Sepya", F.sepya),
    "4": ("Bulanıklaştırma", F.bulanik),
    "5": ("Kenar Algılama", F.kenar)
}

secili = "0"
fps = FpsSayaci()

# Canlı görüntü döngüsü
try:
    for kare in kareler(KAYNAK):

        # Seçili filtreyi uygula
        ad, fonksiyon = FILTRELER[secili]
        sonuc = fonksiyon(kare)

        # FPS hesapla
        hiz = fps.tik(time.perf_counter())

        # Bilgileri görüntü üzerine yaz
        sonuc = yaz(sonuc, f"Filtre: {ad}", 10, 10)
        sonuc = yaz(sonuc, f"FPS: {hiz:.1f}", 10, 40)

        # Görüntüyü göster ve tuşu kontrol et
        tus = goster("Canli Kamera - Filtreler", sonuc)

        if tus == "q":
            break

        if tus in FILTRELER:
            secili = tus

finally:
    cv2.destroyAllWindows()