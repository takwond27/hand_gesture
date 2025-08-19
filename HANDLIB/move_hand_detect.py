import cv2 as cv
import mediapipe as mp
import time as t
import  hand as hsd


def pointsneed(tips,bltip,lm):
    truthtable =[]
    for i in range(5):
        upt = lm[tips[i]]
        lowt = lm[bltip[i]]
        if i==0:

            if lm[4][0] > lm[20][0]:
                if upt[0] > lowt[0] :
                    truthtable.append(1)
                else :
                    truthtable.append(0)
            elif lm[4][0] < lm[20][0]:
                if upt[0] > lowt[0] :
                    truthtable.append(0)
                else :
                    truthtable.append(1)
            else:
                pass

        else :
            if upt[1] > lowt[1]:
                truthtable.append(0)
            else:
                truthtable.append(1)


    return truthtable

def movement_direction(ob_table):
    mvd = None
    if sum(ob_table) == 5:
        mvd = "S"
    elif sum(ob_table) == 4:
        mvd = "L"
    elif sum(ob_table) == 0:
        mvd = "B"
    elif ((sum(ob_table) == 1) & (ob_table[0])):
        mvd = "R"
    elif ((sum(ob_table)==2) & (ob_table[1] & ob_table[-1])):
        mvd = "F"
    else:
        mvd = "s"
    return mvd



def main():
    cap = cv.VideoCapture(0)
    detector = hsd.Hands_Sign()
    ptime = 0
    while True:
        success, img = cap.read()
        img = detector.find_hands(img)
        lm = detector.hand_pos(img)
        if lm :
            tips = [4,8,12,16,20]
            bltip = [3,9,11,15,19]
            rqt = pointsneed(tips,bltip,lm)
            move_code = movement_direction(rqt)
        
        else :
            move_code = "s"

        ctime = t.time()
        fps = 1/(ctime - ptime)
        ptime = ctime
        cv.putText(img, f"Fps : {int(fps)}", (10, 70), cv.FONT_HERSHEY_PLAIN,
                   3, (0, 255, 0), 2)
        cv.imshow("IMAGE", img)
        cv.waitKey(5)
        

        



if __name__ == "__main__":
    main()



