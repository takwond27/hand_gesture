import cv2 as cv
import mediapipe as mp
import time as t


class Hands_Sign :
    def __init__(self,static_image_mode=False,
               max_num_hands=2,
               model_complexity=1,
               min_detection_confidence=0.5,
               min_tracking_confidence=0.5):
        self.img_mode = static_image_mode
        self.max_hands = max_num_hands
        self.model_complexity = model_complexity
        self.detect_conf = min_detection_confidence
        self.track_conf = min_tracking_confidence
        self.rgb =None
        self.result = None

        self.mpHands = mp.solutions.hands
        self.hands = self.mpHands.Hands(self.img_mode,self.max_hands,
                                        self.model_complexity,self.detect_conf,
                                        self.track_conf)
        self.mpDraw = mp.solutions.drawing_utils

    def find_hands(self,img,draw = True):
        self.rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
        self.result = self.hands.process(self.rgb)
        if self.result.multi_hand_landmarks:
            for handlms in self.result.multi_hand_landmarks:
                if draw:
                    self.mpDraw.draw_landmarks(img, handlms, self.mpHands.HAND_CONNECTIONS)
        return img

    def hand_pos(self,img,handno = 0,draw = True):
        self.lmlist = []
        h, w, _ = img.shape
        if self.result.multi_hand_landmarks:
            myhand = self.result.multi_hand_landmarks[handno]
            for _ , lm in enumerate(myhand.landmark):
                cx , cy = int(lm.x * w), int(lm.y * h)
                self.lmlist.append([cx,cy])
                if draw:
                    cv.circle(img,(cx, cy),10,
                              (255,0,255),cv.FILLED)

        return self.lmlist




def main():
    cap = cv.VideoCapture(0)
    detector = Hands_Sign()
    ptime = 0
    while True:
        success, img = cap.read()
        img = detector.find_hands(img)
        lm = detector.hand_pos(img)
        if lm :
            print(lm[3])
        ctime = t.time()
        fps = 1/(ctime - ptime)
        ptime = ctime
        cv.putText(img, f"Fps : {int(fps)}", (10, 70), cv.FONT_HERSHEY_PLAIN,
                   3, (0, 255, 0), 2)
        cv.imshow("IMAGE", img)
        cv.waitKey(5)



if __name__ == "__main__":
    main()
    
    
