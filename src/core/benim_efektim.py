# ADIM 5 — Özgün kamera efektleri

from __future__ import annotations

import cv2
import numpy as np


# 1. Pop-art
def popart(kare: np.ndarray, t: float) -> np.ndarray:

    k = kare[::2, ::2]

    ust = np.hstack([k, 255 - k])

    alt = np.hstack([
        k[:, :, [1, 2, 0]],
        k[:, :, [2, 0, 1]]
    ])

    sonuc = np.vstack([ust, alt])

    h, w = kare.shape[:2]

    return sonuc[:h, :w].astype(np.uint8)


# 2. Neon
def neon(kare: np.ndarray, t: float) -> np.ndarray:

    gri = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)

    kenarlar = cv2.Canny(gri, 60, 150)

    renkli = cv2.applyColorMap(
        kenarlar,
        cv2.COLORMAP_HSV
    )

    renkli = cv2.cvtColor(
        renkli,
        cv2.COLOR_BGR2RGB
    )

    sonuc = np.zeros_like(kare)

    sonuc[kenarlar > 0] = renkli[kenarlar > 0]

    return sonuc


# 3. Çizgi film
def cizgi_film(kare: np.ndarray, t: float) -> np.ndarray:

    gri = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)

    gri = cv2.medianBlur(gri, 5)

    kenarlar = cv2.adaptiveThreshold(
        gri,
        255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        9,
        9
    )

    renkli = cv2.bilateralFilter(
        kare,
        9,
        75,
        75
    )

    sonuc = cv2.bitwise_and(
        renkli,
        renkli,
        mask=kenarlar
    )

    return sonuc.astype(np.uint8)


# 4. Piksel efekti
def piksel(kare: np.ndarray, t: float) -> np.ndarray:

    h, w = kare.shape[:2]

    boyut = 12

    kucuk = cv2.resize(
        kare,
        (max(1, w // boyut), max(1, h // boyut)),
        interpolation=cv2.INTER_LINEAR
    )

    sonuc = cv2.resize(
        kucuk,
        (w, h),
        interpolation=cv2.INTER_NEAREST
    )

    return sonuc.astype(np.uint8)


# 5. Termal kamera simülasyonu
def termal(kare: np.ndarray, t: float) -> np.ndarray:

    gri = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)

    sonuc = cv2.applyColorMap(
        gri,
        cv2.COLORMAP_JET
    )

    return cv2.cvtColor(
        sonuc,
        cv2.COLOR_BGR2RGB
    )


# 6. Hayalet efekti
def hayalet(kare: np.ndarray, t: float) -> np.ndarray:

    kayma = int(15 + 10 * np.sin(t * 3))

    golge = np.roll(kare, kayma, axis=1)

    golge[:, :kayma] = 0

    sonuc = cv2.addWeighted(
        kare,
        0.65,
        golge,
        0.35,
        0
    )

    return sonuc.astype(np.uint8)


# 7. Gece görüşü
def gece_gorusu(kare: np.ndarray, t: float) -> np.ndarray:

    gri = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)

    sonuc = np.zeros_like(kare)

    sonuc[:, :, 0] = gri // 5
    sonuc[:, :, 1] = gri
    sonuc[:, :, 2] = gri // 4

    # Zamanla değişen tarama çizgileri
    baslangic = int(t * 15) % 4

    sonuc[baslangic::4] = (
        sonuc[baslangic::4] * 0.65
    ).astype(np.uint8)

    return sonuc


# Efekt listesi
EFEKTLER = {
    "Pop-art": popart,
    "Neon": neon,
    "Cizgi Film": cizgi_film,
    "Piksel": piksel,
    "Termal Kamera": termal,
    "Hayalet": hayalet,
    "Gece Gorusu": gece_gorusu
}