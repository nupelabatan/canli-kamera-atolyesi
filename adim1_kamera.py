# ADIM 1 — Kamerayı aç, kareleri göster.
# Kapatmak için pencerede q'ya bas.

import cv2

KAYNAK = 0

# Kamerayı aç
kamera = cv2.VideoCapture(KAYNAK)

# Kamera açılamazsa örnek videoyu kullan
if not kamera.isOpened():
    print("Kamera açılamadı. Örnek video başlatılıyor.")
    kamera.release()
    kamera = cv2.VideoCapture("ornek/oda.mp4")

if not kamera.isOpened():
    print("Görüntü kaynağı açılamadı.")
    kamera.release()
    raise SystemExit

# Görüntüleri sürekli oku
while True:
    basarili, kare = kamera.read()

    if not basarili:
        break

    # Görüntüyü ekranda göster
    cv2.imshow("Canli Kamera Atolyesi", kare)

    # Q tuşuna basıldığında çık
    if cv2.waitKey(30) & 0xFF == ord("q"):
        break

# Kamerayı bırak ve pencereleri kapat
kamera.release()
cv2.destroyAllWindows()