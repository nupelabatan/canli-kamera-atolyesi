# 🎥 Canlı Kamera Atölyesi

Python ile geliştirilen, gerçek zamanlı görüntü işleme, hareket algılama, görünmezlik pelerini ve özgün kamera efektleri içeren bir bilgisayarlı görü projesidir.

## 📌 Projenin Amacı

Bu proje, dijital görüntü işleme tekniklerinin kamera ve video görüntüleri üzerinde uygulanmasını amaçlamaktadır.

Görüntü filtreleme, piksel analizi, hareket tespiti, HSV renk uzayı, maskeleme ve gerçek zamanlı efekt uygulamaları gerçekleştirilmiştir.

## 🛠️ Kullanılan Teknolojiler

- Python
- OpenCV
- NumPy
- Pillow
- Git
- GitHub
- Visual Studio Code

## 🚀 Projenin Özellikleri

### 1. Kamera Bağlantısı

- Gerçek zamanlı kamera görüntüsü
- Alternatif video kaynağı
- Güvenli pencere kapatma
- Kamera kaynaklarının serbest bırakılması

### 2. Canlı Görüntü Filtreleri

- Normal görüntü
- Gri tonlama
- Negatif
- Sepya
- Bulanıklaştırma
- Kenar algılama
- Anlık FPS göstergesi
- Klavye ile filtre değiştirme

### 3. Hareket Algılama ve Alarm

- Ardışık görüntü karelerinin karşılaştırılması
- Piksel değişimlerinin hesaplanması
- Hareket yüzdesinin belirlenmesi
- Hareketli bölgelerin kırmızı çerçeveyle gösterilmesi
- Otomatik alarm oluşturulması
- Alarm görüntülerinin PNG formatında kaydedilmesi
- Alarmlar arasında bekleme süresi

### 4. Görünmezlik Pelerini

- RGB görüntünün HSV renk uzayına dönüştürülmesi
- Dinamik renk seçimi
- Renk maskesi oluşturulması
- Morfolojik işlemlerle maske temizleme
- Arka plan yakalama
- Seçilen renkli bölgelerin arka planla değiştirilmesi

### 5. Özgün Kamera Efektleri

| Efekt | Açıklama |
|---|---|
| Pop-art | Dört farklı renk düzenine sahip görüntü |
| Neon | Renkli görüntü kenarları |
| Çizgi Film | Yumuşatılmış renkler ve belirgin çizgiler |
| Piksel | Retro oyun tarzında görüntü |
| Termal Kamera | Isı kamerası benzeri renk simülasyonu |
| Hayalet | Zamanla değişen saydam görüntü gölgesi |
| Gece Görüşü | Yeşil tonlama ve hareketli tarama çizgileri |

Pop-art başlangıç örneği korunmuş ve altı yeni efekt geliştirilmiştir.

## 📂 Proje Dosya Yapısı

```text
canli-kamera-atolyesi/
│
├── adim1_kamera.py
├── adim2_filtreler.py
├── adim3_hareket.py
├── adim4_pelerin.py
├── adim5_efektim.py
├── kontrol.py
├── gereksinimler.txt
├── OKU-BENI.txt
├── README.md
│
├── ornek/
│   └── oda.mp4
│
└── src/
    ├── core/
    │   ├── islemler.py
    │   ├── efektler.py
    │   └── benim_efektim.py
    │
    └── gui/
        └── kaynak.py
```

## ⚙️ Kurulum

Projeyi bilgisayarınıza indirin:

```bash
git clone https://github.com/nupelabatan/canli-kamera-atolyesi.git
```

Proje klasörüne geçin:

```bash
cd canli-kamera-atolyesi
```

Gerekli kütüphaneleri yükleyin:

```bash
py -m pip install -r gereksinimler.txt
```

## ▶️ Çalıştırma

### Kamera bağlantısı

```bash
py adim1_kamera.py
```

### Canlı görüntü filtreleri

```bash
py adim2_filtreler.py
```

### Hareket algılama

```bash
py adim3_hareket.py
```

### Görünmezlik pelerini

```bash
py adim4_pelerin.py
```

### Özgün kamera efektleri

```bash
py adim5_efektim.py
```

## ⌨️ Klavye Kontrolleri

| Tuş | İşlev |
|---|---|
| 0 | Normal görüntü |
| 1 | Gri tonlama |
| 2 | Negatif |
| 3 | Sepya |
| 4 | Bulanıklaştırma |
| 5 | Kenar algılama |
| R | Renk seçimi |
| B | Arka plan yakalama / sıfırlama |
| Space | Sonraki özgün efekt |
| Q | Programdan çıkış |

Tuş kontrolleri çalıştırılan uygulama aşamasına göre değişmektedir.

## 🧪 Test Sonuçları

Otomatik kontrol komutu:

```bash
py kontrol.py
```

| Test | Durum |
|---|---|
| Hareket maskesi | ✅ Başarılı |
| Hareket oranı | ✅ Başarılı |
| Hareket kutusu | ✅ Başarılı |
| Alarm sistemi | ✅ Başarılı |
| Renk maskesi | ✅ Başarılı |
| Görünmezlik pelerini | ✅ Başarılı |
| Özgün efektler | ✅ Başarılı |

**Toplam: 7/7 başarılı test**

**Test başarı oranı: %100**

## 📷 Görüntü Kaynağı

Geliştirme ortamında fiziksel kameraya erişilemediği için uygulamalar örnek video üzerinden test edilmiştir.

Kamera bulunan bilgisayarlarda ilgili dosyadaki kaynak değişkeni aşağıdaki şekilde ayarlanabilir:

```python
KAYNAK = 0
```

Örnek video kullanımı:

```python
KAYNAK = "ornek/oda.mp4"
```

Fiziksel kamera testi henüz gerçekleştirilmemiştir.

## 🎯 Kazanımlar

- Gerçek zamanlı görüntü işleme
- NumPy ile piksel manipülasyonu
- OpenCV ile bilgisayarlı görü
- HSV renk uzayı ve renk segmentasyonu
- Hareket algılama algoritmaları
- Modüler yazılım geliştirme
- Otomatik test ve doğrulama
- Git ile sürüm kontrolü

## 👩‍💻 Geliştirici

**Nupel Abatan**

Yazılım Mühendisliği

GitHub: [nupelabatan](https://github.com/nupelabatan)

---

Bu proje, Canlı Kamera Atölyesi kapsamında eğitim amacıyla geliştirilmiştir.