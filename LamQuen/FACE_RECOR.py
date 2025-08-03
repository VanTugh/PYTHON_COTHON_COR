# import cv2
# import dlib
# import os

# Thư mục chứa ảnh
# folder_all = r"D:\PYTHON\FACE_RECOR"


# face_detector = dlib.get_frontal_face_detector()
# predictor = dlib.shape_predictor(r"D:\PYTHON\LamQuen\shape_predictor_68_face_landmarks.dat")


# for filename in os.listdir(folder_all):
#     image_add = os.path.join(folder_all, filename)
#     img = cv2.imread(image_add)

#     if img is None:
#         print(f"Lỗi khi đọc ảnh: {filename}")
#         continue

#     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

#     faces = face_detector(gray)
#     for face in faces:
#         land = predictor(gray, face)
#         for i in range(68):
#             x = land.part(i).x
#             y = land.part(i).y
#             cv2.circle(img, (x, y), 2, (0, 0, 255), -1)

#     cv2.imshow(f"Khuon mat: {filename}", img)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()



# cv2	Xử lý ảnh: đọc, hiển thị, vẽ, chuyển đổi	cv2.imread(), cv2.circle()
# dlib	Nhận diện khuôn mặt, xác định điểm	dlib.get_frontal_face_detector()

import cv2
import dlib
import os

# duyệt thư mục chứa ảnh 
open_folder = r"D:\PYTHON\FACE_RECOR"
face_detector= dlib.get_frontal_face_detector() #Tạo bộ phát hiện khuôn mặt của dlib.
predictor= dlib.shape_predictor(r"D:\PYTHON\LamQuen\shape_predictor_68_face_landmarks.dat") # mô hình đã dc huấn luyện để dự đoán
# duyệt
for filename in os.listdir(open_folder):
    img_add= os.path.join(open_folder, filename) # Ghép tên file với đường dẫn thư mục để tạo ra đường dẫn đầy đủ của từng ảnh.
    img = cv2.imread(img_add) #Dùng OpenCV để đọc ảnh từ đường dẫn image_add.
    if img is None:
        print(f"anh {filename} bi loi")
        continue
    change_gray=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) # chuyen anh sang mau xam
    # Gọi bộ phát hiện khuôn mặt để tìm các khuôn mặt có trong ảnh.
    # Biến faces là một danh sách chứa các vùng phát hiện được.
    faces = face_detector(change_gray)
    #Duyệt qua từng khuôn mặt phát hiện được trong ảnh.
    for face in faces:
        land = predictor(change_gray, face)
        for i in range(68):
            x=land.part(i).x
            y=land.part(i).y
            cv2.circle(img,(x,y),2,(0,255,0),-1)
            
    cv2.imshow(f"Khuon mat: {filename}", img)
    #Dừng chương trình và chờ người dùng nhấn một phím bất kỳ để xem ảnh tiếp theo.
    cv2.waitKey(0)
    #Đóng cửa sổ ảnh vừa hiển thị sau khi nhấn phím.
    cv2.destroyAllWindows()


