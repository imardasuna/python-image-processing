import cv2
import matplotlib.pyplot as plt

img = cv2.imread('elma_fotografi.jpeg')
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# 1. LAB Dönüşümü
lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
l, a, b = cv2.split(lab)

# 2. YCrCb Dönüşümü
ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
y, cr, cb = cv2.split(ycrcb)

# Görselleştirme
plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1), plt.imshow(img_rgb), plt.title("Orijinal RGB")
plt.subplot(2, 3, 2), plt.imshow(l, cmap='gray'), plt.title("LAB - L (Işık)")
plt.subplot(2, 3, 3), plt.imshow(a, cmap='gray'), plt.title("LAB - A (Yeşil-Kırmızı)") 
# Not: 'a' kanalı elmaları (kırmızı) arka plandan (yeşil) ayırmak için mükemmeldir.

plt.subplot(2, 3, 4), plt.imshow(y, cmap='gray'), plt.title("YCrCb - Y (Luma)")
plt.subplot(2, 3, 5), plt.imshow(cr, cmap='gray'), plt.title("YCrCb - Cr (Kırmızı Farkı)")
plt.subplot(2, 3, 6), plt.imshow(cb, cmap='gray'), plt.title("YCrCb - Cb (Mavi Farkı)")

plt.tight_layout()
plt.show()