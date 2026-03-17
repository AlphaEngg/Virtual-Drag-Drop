#  TEST 1
import cv2
from cvzone.HandTrackingModule import HandDetector

cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)
detector = HandDetector(detectionCon=1)
colorR = (255, 0, 255)

cx, cy, w, h = 100, 100, 200, 200

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)
    hands, img = detector.findHands(img,flipType=False)
    #img = detector.findHands(img)

    if hands:



        hand1 = hands[0]
        lmlist1 = hand1["lmList"]
        #print(lmlist1[8])
        l, _, _ = detector.findDistance(lmlist1[8][:2], lmlist1[12][:2], img)
        # Assuming p1 and p2 contain three values (x, y, z) and we ignore z
        #x1, y1, _ = lmlist1[8]  # Unpack x, y, and ignore z for p1
        #x2, y2, _ = lmlist1[12]  # Unpack x, y, and ignore z for p2

        # Now you can call the findDistance function
        #l = detector.findDistance((x1, y1), (x2, y2), img)


        cursor = lmlist1[8]

        # print(cursor)

        if (cx - w // 2 < cursor[0] < cx + w // 2 and
                cy - h // 2 < cursor[1] < cy + h // 2):
            colorR = 0, 255, 0
            cx, cy = cursor[0], cursor[1]
        else:
            colorR = 255, 0, 255

    cv2.rectangle(img, (cx - w // 2, cy - h // 2),
                  (cx + w // 2, cy + h // 2), colorR, cv2.FILLED)

    cv2.imshow("Image", img)
    cv2.waitKey(1)