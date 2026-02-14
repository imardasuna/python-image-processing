import cv2
import numpy as np
import matplotlib.pyplot as plt

# Resmi yükle
image_path = 'elma_fotografi.jpeg'
img = cv2.imread(image_path)

if img is None:
    print(f"HATA: '{image_path}' bulunamadı. Lütfen dosya yolunu kontrol edin.")
    raise SystemExit(1)

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# --- 1) Ham maske (HSV ile) ---
lower_red1 = np.array([0, 60, 40])
upper_red1 = np.array([15, 255, 255])
lower_red2 = np.array([160, 60, 40])
upper_red2 = np.array([180, 255, 255])

mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
mask_raw = cv2.bitwise_or(mask1, mask2)

# --- 2) Morfolojik temizleme ve diğer filtreler ---
kernel_open = np.ones((5, 5), np.uint8)
mask_open = cv2.morphologyEx(mask_raw, cv2.MORPH_OPEN, kernel_open, iterations=2)

kernel_close = np.ones((9, 9), np.uint8)
mask_closed = cv2.morphologyEx(mask_open, cv2.MORPH_CLOSE, kernel_close, iterations=2)

mask_blur = cv2.GaussianBlur(mask_closed, (5, 5), 0)

# Küçük bileşenleri çıkar
num_cc, cc_labels, cc_stats, _ = cv2.connectedComponentsWithStats(mask_open, connectivity=8)
mask_open_clean = np.zeros_like(mask_open)
for i in range(1, num_cc):
    area_i = cc_stats[i, cv2.CC_STAT_AREA]
    if area_i >= 100:
        mask_open_clean[cc_labels == i] = 255

mask_median = cv2.medianBlur(mask_closed, 5)

kernel_shrink = np.ones((3, 3), np.uint8)
mask_for_dist = cv2.erode(mask_closed, kernel_shrink, iterations=2)


# --- 3) Marker tespiti + Watershed ---
dist = cv2.distanceTransform(mask_for_dist, cv2.DIST_L2, 5)

kernel_local = np.ones((3,3), np.uint8)
local_max = (dist >= cv2.dilate(dist, kernel_local))

thresh_val = 0.35 * dist.max()
peaks = np.zeros_like(dist, dtype=np.uint8)
peaks[(local_max) & (dist > thresh_val)] = 255

num_markers, markers_peaks = cv2.connectedComponents(peaks)
markers = markers_peaks.copy()

sure_bg = cv2.dilate(mask_closed, kernel_local, iterations=3)
sure_fg = np.uint8(peaks)
unknown = cv2.subtract(sure_bg, sure_fg)

markers = markers + 1
markers[unknown == 255] = 0

img_bgr = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR)
markers = cv2.watershed(img_bgr, markers)

result = img_rgb.copy()

# Marker bilgilerini topla
unique_markers = [m for m in np.unique(markers) if m > 1]
marker_infos = []
for m in unique_markers:
    mask_m = np.uint8(markers == m)
    area = cv2.countNonZero(mask_m)
    if area < 400:
        continue
    cnts, _ = cv2.findContours(mask_m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cnts:
        continue
    cnt = max(cnts, key=cv2.contourArea)
    x, y, w, h = cv2.boundingRect(cnt)
    cx, cy = x + w//2, y + h//2
    marker_infos.append((m, cx, cy, x, y, w, h, area))

# Marker birleştirme (Union-Find)
n = len(marker_infos)
parent = list(range(n))
def find(u):
    while parent[u] != u:
        parent[u] = parent[parent[u]]
        u = parent[u]
    return u
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[rb] = ra

merge_dist = 27
for i in range(n):
    for j in range(i+1, n):
        xi, yi = marker_infos[i][1], marker_infos[i][2]
        xj, yj = marker_infos[j][1], marker_infos[j][2]
        if np.hypot(xi - xj, yi - yj) < merge_dist:
            union(i, j)

clusters = {}
for idx in range(n):
    root = find(idx)
    clusters.setdefault(root, []).append(marker_infos[idx])

apple_count = 0
for cluster in clusters.values():
    xs = [c[3] for c in cluster]
    ys = [c[4] for c in cluster]
    ws = [c[5] for c in cluster]
    hs = [c[6] for c in cluster]
    x_min = min(xs)
    y_min = min(ys)
    x_max = max([xs[i] + ws[i] for i in range(len(xs))])
    y_max = max([ys[i] + hs[i] for i in range(len(ys))])
    cx = (x_min + x_max)//2
    cy = (y_min + y_max)//2
    apple_count += 1
    cv2.rectangle(result, (x_min, y_min), (x_max, y_max), (255, 255, 255), 3)
    cv2.putText(result, str(apple_count), (cx - 20, cy + 10),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 0), 3)

cv2.putText(result, f'Elma Sayisi: {apple_count}', (50, 100),
            cv2.FONT_HERSHEY_SIMPLEX, 2.0, (255, 255, 255), 5)

print(f"✅ Tespit edilen elma sayısı: {apple_count}")


# constrained_layout=True ile otomatik sıkıştırma
plt.figure(figsize=(16, 10), constrained_layout=True)

# Font boyutu
t_fs = 10 

# 1. Satır
ax1 = plt.subplot(4, 3, 1)
ax1.set_title('1. Orijinal', fontsize=t_fs)
ax1.imshow(img_rgb)
ax1.axis('off')

ax2 = plt.subplot(4, 3, 2)
ax2.set_title('2. Ham Maske (HSV)', fontsize=t_fs)
ax2.imshow(mask_raw, cmap='gray')
ax2.axis('off')

ax3 = plt.subplot(4, 3, 3)
ax3.set_title('3. Opening (Gürültü)', fontsize=t_fs)
ax3.imshow(mask_open, cmap='gray')
ax3.axis('off')

# 2. Satır
ax4 = plt.subplot(4, 3, 4)
ax4.set_title('4. Closing (Delikler)', fontsize=t_fs)
ax4.imshow(mask_closed, cmap='gray')
ax4.axis('off')

ax5 = plt.subplot(4, 3, 5)
ax5.set_title('5. Gaussian Blur', fontsize=t_fs)
ax5.imshow(mask_blur, cmap='gray')
ax5.axis('off')

ax6 = plt.subplot(4, 3, 6)
ax6.set_title('6. CC Temizliği (Area≥100)', fontsize=t_fs)
ax6.imshow(mask_open_clean, cmap='gray')
ax6.axis('off')

# 3. Satır
ax7 = plt.subplot(4, 3, 7)
ax7.set_title('7. Median Blur', fontsize=t_fs)
ax7.imshow(mask_median, cmap='gray')
ax7.axis('off')

ax8 = plt.subplot(4, 3, 8)
ax8.set_title('8. Erode (Distance için)', fontsize=t_fs)
ax8.imshow(mask_for_dist, cmap='gray')
ax8.axis('off')

ax9 = plt.subplot(4, 3, 9)
ax9.set_title('9. Distance Transform', fontsize=t_fs)
ax9.imshow(dist, cmap='gray')
ax9.axis('off')

# 4. Satır
ax10 = plt.subplot(4, 3, 10)
ax10.set_title('10. Peaks (Marker)', fontsize=t_fs)
ax10.imshow(peaks, cmap='gray')
ax10.axis('off')

ax11 = plt.subplot(4, 3, 11)
ax11.set_title('11. Watershed Sınırlar', fontsize=t_fs)
overlay = result.copy()
overlay[markers == -1] = [255, 0, 0]
ax11.imshow(overlay)
ax11.axis('off')

ax12 = plt.subplot(4, 3, 12)
ax12.set_title(f'12. Final: {apple_count} Elma', fontsize=t_fs, fontweight='bold', color='green')
ax12.imshow(result)
ax12.axis('off')

plt.suptitle(f'Elma Tespit Akışı - Tüm Aşamalar (Toplam Elma: {apple_count})', fontsize=14, fontweight='bold')

plt.show()