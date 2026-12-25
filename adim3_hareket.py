# ADIM 3 — Hareket dedektörü ve alarm sistemi

import time
import cv2
from pathlib import Path

from src.core import efektler as E
from src.core import islemler as F
from src.gui.kaynak import goster, kareler

KAYNAK = "ornek/oda.mp4"

# Görüntülerin kaydedileceği klasör
KLASOR = Path("cekilenler")
KLASOR.mkdir(exist_ok=True)

alarm = E.Alarm(esik_orani=1.0, bekleme=2.0)

once = None
sayi = 0

try:
    for kare in kareler(KAYNAK):

        simdi = E.hazirla(kare)

        if once is not None:

            maske = E.hareket_maskesi(once, simdi)
            oran = E.hareket_orani(maske)

            if alarm.guncelle(oran, time.perf_counter()):

                sayi += 1

                yol = KLASOR / f"alarm_{sayi:03d}.png"

                F.kaydet(kare, str(yol))

                print(f"ALARM! Hareket: %{oran:.1f}")
                print(f"Görüntü kaydedildi: {yol}")

            kutu = E.hareket_kutusu(maske)

            kare = E.cerceve_ciz(kare, kutu)

            kare = E.yaz(
                kare,
                f"Hareket: %{oran:.1f} | Alarm: {sayi}"
            )

            if oran >= alarm.esik_orani:
                kare = E.yaz(
                    kare,
                    "HAREKET ALGILANDI!",
                    10,
                    40
                )

        once = simdi

        if goster("Hareket Dedektoru", kare) == "q":
            break

finally:
    cv2.destroyAllWindows()