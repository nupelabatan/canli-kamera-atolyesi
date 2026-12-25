# ADIM 4 — Görünmezlik pelerini.

import cv2

from src.core import efektler as E
from src.gui.kaynak import goster, kareler

KAYNAK = "ornek/oda.mp4"

ton = 60
arka_plan = None

try:
    for kare in kareler(KAYNAK):

        if arka_plan is None:

            y = kare.shape[0] // 2
            x = kare.shape[1] // 2

            ekran = E.cerceve_ciz(
                kare,
                (x - 20, y - 20, x + 20, y + 20)
            )

            ekran = E.yaz(
                ekran,
                f"R: Renk sec | Ton: {ton}"
            )

            ekran = E.yaz(
                ekran,
                "B: Arka plan al | Q: Cikis",
                10,
                40
            )

        else:

            maske = E.renk_maskesi(kare, ton)
            maske = E.temizle(maske)

            ekran = E.pelerin(
                kare,
                arka_plan,
                maske
            )

            ekran = E.yaz(
                ekran,
                "GORUNMEZLIK PELERINI AKTIF"
            )

            ekran = E.yaz(
                ekran,
                f"Ton: {ton} | B: Sifirla | Q: Cikis",
                10,
                40
            )

        tus = goster("Gorunmezlik Pelerini", ekran)

        if tus == "b":

            if arka_plan is None:
                arka_plan = kare.copy()
                print("Arka plan kaydedildi.")

            else:
                arka_plan = None
                print("Arka plan sifirlandi.")

        elif tus == "r":

            ton = E.ton_sec(kare)
            print(f"Secilen renk tonu: {ton}")

        elif tus == "q":
            break

finally:
    cv2.destroyAllWindows()