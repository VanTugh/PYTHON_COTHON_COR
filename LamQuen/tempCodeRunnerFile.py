for i in range(68):
        x=land.part(i).x
        y=land.part(i).y
        cv2.circle(img, (x, y), 2, (0, 0, 255), -1)  # chấm đỏ