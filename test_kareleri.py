import cv2
import os

# 1. AYARLAR
video_yolu = r'C:\Users\MUSTAFA\Desktop\CENG FİLES\TEKNOFEST\2021 Örnek Video.mp4'  # Video yolun
output_klasoru = 'data_guncelleme_frames'  # Karelerin gideceği yer
hedef_fps = 7.5

# Klasör yoksa oluşturalım
if not os.path.exists(output_klasoru):
    os.makedirs(output_klasoru)

# 2. VİDEOYU AÇ
cap = cv2.VideoCapture(video_yolu)
orijinal_fps = cap.get(cv2.CAP_PROP_FPS)

# Kaç karede bir örnek alacağımızı hesaplayalım
# Örn: 30 FPS videoda 7.5 FPS için her 4 karede bir alırız (30 / 7.5 = 4)
atlama_miktari = round(orijinal_fps / hedef_fps)

print(f"Orijinal FPS: {orijinal_fps}")
print(f"Her {atlama_miktari}. kare kaydedilecek (Hedef: {hedef_fps} FPS)")

frame_sayac = 0
kaydedilen_sayac = 0

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Sadece hesapladığımız aralıktaki kareleri al
    if frame_sayac % atlama_miktari == 0:
        dosya_adi = f"frame_{kaydedilen_sayac:04d}.jpg"
        kayit_yolu = os.path.join(output_klasoru, dosya_adi)

        # Kareyi kaydet
        cv2.imwrite(kayit_yolu, frame)
        kaydedilen_sayac += 1

    frame_sayac += 1

    # İlerleme durumu (Konsolda gör)
    if kaydedilen_sayac % 10 == 0:
        print(f"Şu ana kadar {kaydedilen_sayac} kare ayıklandı...", end="\r")

cap.release()
print(f"\nİşlem bitti aga! Toplam {kaydedilen_sayac} kare '{output_klasoru}' klasörüne atıldı.")