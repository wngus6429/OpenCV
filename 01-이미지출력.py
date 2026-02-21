# 환경설정
# pip install opencv-python
# openCV는 다양한 영상 (이미지, 비디오) 처리 라이브러리

import cv2

print(cv2.__version__)

# img = cv2.imread('img.jpg') # 해당 경로의 파일을 읽어옴
# cv2.imshow('img', img) # 해당 파일을 'img'라는 이름의 창에 띄움
# cv2.waitKey(3000) # 키보드 입력을 기다림 해당 시간이 지나면 자동으로 꺼짐
# cv2.destroyAllWindows() # 모든 창을 닫음

# 읽기 옵션
# 1. cv2.IMREAD_COLOR : 컬러 이미지, 투명 영역은 무시
# 2. cv2.IMREAD_GRAYSCALE : 흑백 이미지
# 3. cv2.IMREAD_UNCHANGED : 원본 이미지
img1 = cv2.imread('img.jpg', cv2.IMREAD_COLOR)
img2 = cv2.imread('img.jpg', cv2.IMREAD_GRAYSCALE)
img3 = cv2.imread('img.jpg', cv2.IMREAD_UNCHANGED)

cv2.imshow('img1', img1)
cv2.imshow('img2', img2)
cv2.imshow('img3', img3)

# Shape
# 이미지의 Height, width, channel 정보를 반환
print(img1.shape)
print(img2.shape)
print(img3.shape)

cv2.waitKey(0)
cv2.destroyAllWindows()