# Elma/Çiçek Tespiti - Görüntü İşleme Projesi

Bu proje, bir tarladaki kırmızı elmaları otomatik olarak tespit etmek ve saymak için OpenCV ve Python kullanır. 



## Gereksinimler

- Python 3.x
- OpenCV (`cv2`)
- NumPy
- Matplotlib

Gereksinimleri yüklemek için:

```
pip install -r requirements.txt
```

## Sanal Ortam (env) Oluşturma ve Aktivasyonu

1. Sanal ortamı oluşturun (ilk kez kurulum için):

```
python -m venv env
```

2. Sanal ortamı aktif edin (Windows PowerShell için):

```
.\\env\\Scripts\\Activate
```

## Kullanım


1. `main.py` dosyasındaki `img = cv2.imread('elma_tarlasi.jpeg')` satırında, kendi resminizin dosya adını girin.
2. Sanal ortamı aktive edin (yukarıdaki komutu kullanarak).
3. Terminalde aşağıdaki komutu çalıştırın:

```
python main.py
```

4. Kod çalıştığında, tespit edilen elma sayısı ekrana yazdırılır ve görselleştirme penceresi açılır.

## Açıklama

- Görüntü HSV renk uzayına dönüştürülür.
- Kırmızı renk için iki ayrı maske oluşturulur (HSV'de kırmızı iki uçtadır).
- Gürültü temizleme için morfolojik işlemler uygulanır.
- Konturlar bulunur ve yeterince büyük olanlar sayılır.
- Her tespit edilen nesne, orijinal görüntü üzerinde daire içine alınır ve numaralandırılır.

## Kullanılan Filtreler ve İşlemler

- **HSV Renk Maskesi:** `cv2.inRange` ile kırmızı renk için iki ayrı aralık kullanılır (HSV'de kırmızı uçlarda olduğu için). Parametreler: alt/üst HSV değerleri (ör. `[0,60,40]–[15,255,255]` ve `[160,60,40]–[180,255,255]`). Ayarlama: renk tonlarına göre `H,S,V` aralıklarını genişletebilir veya daraltabilirsiniz.
- **Morphological Opening:** `cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=...)` — küçük gürültüleri temizlemek ve ince bağlantıları koparmak için. Kernel örneği: `np.ones((5,5),np.uint8)`, `iterations=2`.
- **Morphological Closing:** `cv2.morphologyEx(..., cv2.MORPH_CLOSE, kernel, iterations=...)` — küçük delikleri kapatmak için. Kernel örneği: `np.ones((9,9),np.uint8)`, `iterations=1-2`.
- **Gaussian Blur:** `cv2.GaussianBlur(mask, (5,5), 0)` — kenar gürültüsünü azaltmak ve distance transform için maskeyi yumuşatmak.
- **Erode (Shrink):** `cv2.erode(mask, kernel, iterations=...)` — yapışık nesneleri birbirinden ayırmaya yardımcı olmak için maskeyi hafifçe küçültür. Kernel örneği: `(3,3)`, `iterations=1-2`.
- **Distance Transform:** `cv2.distanceTransform(mask_for_dist, cv2.DIST_L2, 5)` — her nesnenin merkezine olan uzaklığı hesaplar; watershed için çekirdek (seed) bulmada kullanılır.
- **Lokal Maksimum (Peaks) Tespiti:** `dist >= cv2.dilate(dist, kernel)` ve eşikleme `dist > thresh_val*dist.max()` ile güçlü çekirdekler seçilir. `thresh_val` genelde 0.3–0.6 aralığında denenir; düşük değer daha fazla peak, yüksek değer daha az peak üretir.
- **Connected Components (Marker Etiketleme):** `cv2.connectedComponents(peaks)` — her çekirdeğe ayrı label atanır; watershed için başlangıç marker'ları oluşturulur.
- **Sure Background Hesaplama:** `cv2.dilate(mask_closed, kernel, iterations=...)` — genişletilmiş arka plan maskesi elde edilir.
- **Watershed Algoritması:** `cv2.watershed(image, markers)` — marker'ları kullanarak yapışık nesneleri ayırır. Watershed sonucu `markers` matrisinde her bölge için benzersiz bir id verir.
- **Connected Components/Contour Filtreleme:** Watershed sonrası her marker için konturlar bulunur; `cv2.boundingRect` ile kutu hesaplanır ve alan eşiği (`area`) ile küçük bileşenler elenir. Örnek `area` eşiği: `400-800` (görüntü çözünürlüğüne göre ayarlanır).
- **Kümeleme / Birleştirme (Union-Find):** Watershed fazladan bölmüşse, marker merkezlerine göre yakın olanlar (`merge_dist` px) birleştirilir. `merge_dist` değeri görüntü ölçeğine göre (ör. 25–40 px) ayarlanabilir.

Bu filtrelerin parametreleri (`kernel` boyutları, `iterations`, `thresh_val`, `area`, `merge_dist`) görüntünün çözünürlüğüne, ışık koşullarına ve elma renk/kontrastına göre değiştirilebilir. README'deki kullanım bölümündeki adımları takip edip, görselleştirmeyi açarak ara maskelere bakıp bu değerleri adım adım ayarlamanız en iyi sonuç verir.



---

Geliştirici: Arda Suna & gpt 5-mini
Tarih: Aralık 2025
