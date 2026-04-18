from ultralytics import YOLO
import cv2

# Aga bak, dosyayı burada sadece adıyla çağırıyoruz
model = YOLO('best_eski.pt')

print("Aga model başarıyla yüklendi! RTX 3050 motoru ısınıyor...")

# Eğer klasöründe test_video.mp4 varsa bunu çalıştır
# Yoksa kamerayı denemek için 0 yaz: cap = cv2.VideoCapture(0)
cap = cv2.VideoCapture('test_video.mp4')

while cap.isOpened():
    ret, frame = cap.read()
    if not ret: break

    # RTX 3050'yi (CUDA) kullanarak tahmin yap
    results = model.predict(source=frame, device=0, conf=0.25)

    # Sonucu ekranda göster
    cv2.imshow("Teknofest Yerel Test", results[0].plot())

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()