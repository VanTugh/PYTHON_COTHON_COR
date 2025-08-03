import cv2
import dlib

# Khởi tạo bộ phát hiện khuôn mặt và bộ nhận diện đặc điểm khuôn mặt
face_detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor(r"D:\PYTHON\LamQuen\shape_predictor_68_face_landmarks.dat")

# Ảnh 1 - Vẽ toàn bộ 68 điểm
img = cv2.imread(r"C:\Users\welcome\OneDrive\Desktop\TKW\BTVN\Bai2\parkchaeyoung.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

faces = face_detector(gray)
for face in faces:
    landmarks = predictor(gray, face)
    for i in range(68):
        x = landmarks.part(i).x
        y = landmarks.part(i).y
        cv2.circle(img, (x, y), 2, (0, 0, 255), -1)  # vẽ tất cả các điểm

cv2.imshow("Full 68 Landmarks", img)

# Ảnh 2 - Chỉ vẽ điểm miệng và môi (48–67)
img_mouth = cv2.imread(r"C:\Users\welcome\OneDrive\Desktop\TKW\BTVN\Bai2\21406.jpg")
gray_mouth = cv2.cvtColor(img_mouth, cv2.COLOR_BGR2GRAY)

faces_mouth = face_detector(gray_mouth)
for face in faces_mouth:
    landmarks = predictor(gray_mouth, face)
    for i in range(42, 68):  # Chỉ lấy điểm miệng và môi
        x = landmarks.part(i).x
        y = landmarks.part(i).y
        cv2.circle(img_mouth, (x, y), 2, (255, 0, 0), -1)  # vẽ bằng màu xanh dương

cv2.imshow("Only Mouth Landmarks", img_mouth)

cv2.waitKey(0)
cv2.destroyAllWindows()


# 0–16: đường viền mặt

# 17–21: lông mày trái

# 22–26: lông mày phải

# 27–35: sống mũi

# 36–41: mắt trái

# 42–47: mắt phải

# 48–67: miệng và môi

# phát hiện
# for face in faces:
#     x1 = face.left()
#     x2= face.right()
#     y1=face.top()
#     y2= face.bottom() print(len(faces))
#     cv2.rectangle(img=img , pt1=(x1,y1), pt2=(x2,y2), color=(0,255,0), thickness=2)
    #break chỉ dùng cho 1 khuôn mặt
    
# tạo cửa sổ
