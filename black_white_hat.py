import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

def main():
    # Dosya yolu (Senin verdiğin kısım)
    imagepath = 'black_white_hat.png'
    
    # 1. Görüntüyü Gri Formatta Oku
    img = cv2.imread(imagepath, cv2.IMREAD_GRAYSCALE)

    # HATA KONTROLÜ: Resim yüklenemezse program çökmesin diye kontrol ekliyoruz
    if img is None:
        print(f"HATA: '{imagepath}' dosyası bulunamadı. Lütfen dosya yolunu kontrol et.")
        return

    # 2. Kernel (Yapısal Element) Oluştur
    # ÖNEMLİ: (25, 25) değeri bir örnektir. 
    # Tespit etmek istediğin nesnenin (yazı, çatlak vb.) boyutundan BÜYÜK olmalıdır.
    kernel_size = (20, 20) 
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, kernel_size)
    _, binary_img = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

    # 3. White Top-Hat Uygula (Karanlık zemindeki PARLAK nesneler için)
    # Formül: Orijinal Görüntü - Açma (Opening) İşlemi
    white_tophat = cv2.morphologyEx(binary_img, cv2.MORPH_TOPHAT, kernel)

    # 4. Black Top-Hat Uygula (Aydınlık zemindeki KARANLIK nesneler için)
    # Formül: Kapama (Closing) İşlemi - Orijinal Görüntü
    black_tophat = cv2.morphologyEx(binary_img, cv2.MORPH_BLACKHAT, kernel)
    # 5. Görüntüyü Binarize Et
    # İkili eşikleme işlemi (örnek eşik değeri: 127)
    _, binary_img = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

    # 6. Sonuçları Görselleştir (Matplotlib ile yan yana çizelim)
    plt.figure(figsize=(20, 5))

    # Orijinal Görüntü
    plt.subplot(1, 4, 1)
    plt.imshow(img, cmap='gray')
    plt.title('Orijinal Görüntü')
    plt.axis('off')

    # White Top-Hat Sonucu
    plt.subplot(1, 4, 2)
    plt.imshow(white_tophat, cmap='gray')
    plt.title('White Top-Hat\n(Parlak Detaylar)')
    plt.axis('off')

    # Black Top-Hat Sonucu
    plt.subplot(1, 4, 3)
    plt.imshow(black_tophat, cmap='gray')
    plt.title('Black Top-Hat\n(Karanlık Detaylar)')
    plt.axis('off')

    # Binarize Edilmiş Görüntü
    plt.subplot(1, 4, 4)
    plt.imshow(binary_img, cmap='gray')
    plt.title('Binarize Edilmiş Görüntü')
    plt.axis('off')

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()