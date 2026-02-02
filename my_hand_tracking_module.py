import cv2
import mediapipe as mp
import time


video = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
)
mp_draw = mp.solutions.drawing_utils

curr_time = 0
prev_time = 0


while True:
    ret, frame = video.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)

    if results.multi_hand_landmarks:

        for handlms in results.multi_hand_landmarks:

            Lm_List = []

            for index in range(21):

                lm = handlms.landmark[index]
                h, w, _ = frame.shape
                cx, cy = int(lm.x * w), int(lm.y * h)

                Lm_List.append((index, cx, cy))

            if Lm_List[8][2] < Lm_List[7][2] and Lm_List[16][2] < Lm_List[15][2] and Lm_List[4][2] < Lm_List[3][2] and Lm_List[12][2] < Lm_List[11][2] and Lm_List[20][2] < Lm_List[19][2]:
                cv2.putText(
                    frame, '5', (10, 450), cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 128), 3
                )
            

            elif Lm_List[8][2] < Lm_List[7][2] and Lm_List[16][2] < Lm_List[15][2] and Lm_List[4][2] < Lm_List[3][2] and Lm_List[12][2] < Lm_List[11][2]:
                cv2.putText(
                    frame, '4', (10, 450), cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 128), 3
                )

            
            elif Lm_List[8][2] < Lm_List[7][2] and Lm_List[4][2] < Lm_List[3][2] and Lm_List[12][2] < Lm_List[11][2]:
                cv2.putText(
                    frame, '3', (10, 450), cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 128), 3
                )

            elif Lm_List[8][2] < Lm_List[7][2] and Lm_List[4][2] < Lm_List[3][2]:
                cv2.putText(
                    frame, '2', (10, 450), cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 128), 3
                ) 

            elif Lm_List[4][1] < Lm_List[3][1]:
                cv2.putText(
                    frame, '1', (10, 450), cv2.FONT_HERSHEY_PLAIN, 3, (0, 0, 128), 3
                )
            
            mp_draw.draw_landmarks(
                frame,
                handlms,
                mp_hands.HAND_CONNECTIONS,
                mp_draw.DrawingSpec(color=(0, 0, 255), thickness=2, circle_radius=2),
                mp_draw.DrawingSpec(color=(0, 0, 0), thickness=2),
            )

    curr_time = time.time()
    fps = 1 / (curr_time - prev_time)
    prev_time = curr_time

    cv2.putText(
        frame, str(f"FPS = {int(fps)}"), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (200, 100, 255), 3
    )

    cv2.imshow("Window", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


video.release()
cv2.destroyAllWindows()
