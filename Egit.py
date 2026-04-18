from ultralytics import YOLO

# Windows için kritik koruma kalkanı
if __name__ == '__main__':
    # 1. Modeli yükle
    model = YOLO('yolo11n.pt')

    # 2. Eğitimi RTX 3050 (device=0) üzerinde başlat
    model.train(
        data='data.yaml',
        epochs=100,
        imgsz=1024, # Şartnamedeki detaylar için yüksek çözünürlük [cite: 52]
        device=0,   # RTX 3050'yi ateşle
        workers=2,  # Windows'ta hata almamak için 2 veya 4 iyidir
        name='teknofest_deneme_1'
    )