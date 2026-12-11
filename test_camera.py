import cv2

URL = "http://10.30.236.51:4747/video"  # remplace par ton IP et ton port

cap = cv2.VideoCapture(URL)

if not cap.isOpened():
    raise SystemExit("Impossible d'ouvrir le flux : vérifie l'IP et le Wi-Fi")

while True:
    ok, frame = cap.read()
    if not ok:
        break
    cv2.imshow("Camera du telephone", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):  # appuie sur q pour quitter
        break

cap.release()
cv2.destroyAllWindows()
