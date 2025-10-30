import cv2
import time
import mediapipe as mp
import os
import pyautogui



cap =cv2.VideoCapture(0)
mpHands = mp.solutions.hands
hands =mpHands.Hands()
mpDraw = mp.solutions.drawing_utils
pTime=0
cTime=0

if not os.path.exists("screenshots"):
    os.makedirs("screenshots")

screen_w, screen_h = pyautogui.size()


frame_count=0

while True:
    frame_count+=1
    success, img = cap.read()
    imgRGb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGb)
    h, w, c = img.shape
    fingers_tips=[4,8,12,16,20]

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:
            cv2.putText(img, f"Hands: {len(results.multi_hand_landmarks)}", (10, 120),cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)
            landmarks =handLms.landmark
            index_finger=landmarks[8]
            x, y = int(index_finger.x * screen_w), int(index_finger.y * screen_h)
            if frame_count%3==0:
                pyautogui.moveTo(x,y,duration=0.00)



            finger_state=[]
            if landmarks[fingers_tips[0]].y < landmarks[fingers_tips[0]-1].y:
                finger_state.append(1)
            else:
                finger_state.append(0)
            for tip in fingers_tips[1:]:
                if landmarks[tip].y < landmarks[tip - 2].y:
                    finger_state.append(1)
                else:
                    finger_state.append(0)  
            total_fingers =finger_state.count(1)
            text= "Open" if total_fingers >2 else "closed"
            cv2.putText(img, f"Fingers: {total_fingers} - {text}", (10, 170),cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)


            for id, lm in enumerate(handLms.landmark):
                
               
                cx, cy = int(lm.x * w), int(lm.y * h)
                
                if id == 4:
                    cv2.circle(img, (cx, cy), 10, (0, 255, 0), cv2.FILLED)
    #fps
    cTime=time.time()
    fps=1/(cTime-pTime)
    pTime=cTime
    cv2.putText(img, "FPS:"+str(int(fps)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 255), 3)

    if not success:
        break

    cv2.imshow("Webcam", img)
    key=cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key== ord('s'):
        filename = f"screenshots/screen_{int(time.time())}.png"
        cv2.imwrite(filename, img)
        print(f"[INFO] Screenshot saved: {filename}")
cap.release()
cv2.destroyAllWindows()
