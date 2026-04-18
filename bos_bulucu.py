import os
import shutil
from ultralytics import YOLO

# 1. En son eğittiğin (en zeki sandığımız) modeli yükle
model = YOLO('runs/detect/teknofest_deneme_13/weights/best.pt')

# 2. Yollarını ayarla
source_folder = "C:/Users/MUSTAFA/Desktop/data_guncelleme_frames"  # Tüm framelerin olduğu klasörün adı
output_folder = 'dataset_icin_bos_kareler'
os.makedirs(output_folder, exist_ok=True)

if __name__ == '__main__':
    print("Aga motoru çalıştırdım, boş kareleri arıyorum...")

    for img_name in os.listdir(source_folder):
        if img_name.endswith(('.jpg', '.png', '.jpeg')):
            img_path = os.path.join(source_folder, img_name)

            # Modelin tahmin yapmasını sağla
            # conf=0.20 yapıyoruz ki en ufak şüphede bile "burada bir şey var" desin
            results = model.predict(source=img_path, conf=0.20, verbose=False)

            # Eğer model bu karede HİÇBİR nesne bulamadıysa (boş kareyse)
            if len(results[0].boxes) == 0:
                shutil.copy(img_path, os.path.join(output_folder, img_name))
                print(f"Boş kare bulundu ve kopyalandı: {img_name}")

    print(f"İşlem bitti kral. Boş kareler '{output_folder}' klasöründe seni bekliyor.")