# ADIM 5 — Özgün kamera efektleri

import time
import cv2

from src.core.benim_efektim import EFEKTLER
from src.core.efektler import yaz, FpsSayaci
from src.gui.kaynak import goster, kareler

KAYNAK = "ornek/oda.mp4"

adlar = list(EFEKTLER)

no = 0

bas = time.perf_counter()

fps = FpsSayaci()

try:
    for kare in kareler(KAYNAK):

        ad = adlar[no]

        an = time.perf_counter()

        sonuc = EFEKTLER[ad](kare, an - bas)

        hiz = fps.tik(an)

        sonuc = yaz(
            sonuc,
            f"Efekt: {ad} ({no + 1}/{len(adlar)})"
        )

        sonuc = yaz(
            sonuc,
            f"FPS: {hiz:.1f}",
            10,
            40
        )

        sonuc = yaz(
            sonuc,
            "BOSLUK: Sonraki | Q: Cikis",
            10,
            70
        )

        tus = goster("Ozgun Kamera Efektleri", sonuc)

        if tus == " ":

            no = (no + 1) % len(adlar)

        elif tus == "q":

            break

finally:
    cv2.destroyAllWindows()