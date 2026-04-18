from ultralytics import YOLO
import cv2
import time

model = YOLO('runs/detect/teknofest_deneme_13/weights/best.pt')
cap = cv2.VideoCapture('C:/Users/MUSTAFA/Desktop/CENG FİLES/TEKNOFEST/video.mp4')  # Videon yoksa 0 yazıp kamerayı aç

while cap.isOpened():
    start_time = time.time()  # Zamanı başlat
    ret, frame = cap.read()
    if not ret: break

    # Tahmin (imgsz=1024 insanları görmesi için kritik)
    results = model.predict(source=frame, device=0, conf=0.25, imgsz=1024)

    # FPS Hesaplama
    end_time = time.time()
    fps = 1 / (end_time - start_time)

    # Ekrana FPS yazdır ve göster
    annotated_frame = results[0].plot()
    cv2.putText(annotated_frame, f"FPS: {int(fps)}", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("RTX 3050 Canlı Test", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()