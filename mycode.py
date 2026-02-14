import cv2
import os

def main():
    # Görüntü dosyalarının tam yolunu belirtin
    image1_path = 'image1.jpg'
    image2_path = 'image2.jpg'

    # Görüntüleri yükle
    img1 = cv2.imread(image1_path)
    img2 = cv2.imread(image2_path)

    # Görüntülerin yüklenip yüklenmediğini kontrol et
    if img1 is None or img2 is None:
        print("Görüntüler yüklenemedi. Lütfen dosya yollarını kontrol edin.")
        return

    # Görüntüleri aynı boyuta getirmek için yeniden boyutlandır
    img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))

    # Görüntülerin farkını al
    fark = cv2.absdiff(img2, img1)

    # Görüntülerin çıkartma işlemini yap
    cikartma = cv2.subtract(img2, img1)

    # Sonuçları göster
    cv2.imshow('Orijinal Görüntü 1', img1)
    cv2.imshow('Orijinal Görüntü 2', img2)
    cv2.imshow('Fark', fark)
    cv2.imshow('Çıkartma', cikartma)

    # Pencereyi kapatmak için bir tuşa basmayı bekle
    cv2.waitKey(0)

    # Tüm OpenCV pencerelerini kapat
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()