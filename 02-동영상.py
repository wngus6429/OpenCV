# 2. 동영상 출력

import cv2

print(cv2.__version__)

# 동영상 파일 읽기
cap = cv2.VideoCapture('skyrim.mp4')

# 동영상 파일이 열리지 않았을 때
if not cap.isOpened():
    print("동영상을 열 수 없습니다.")
    exit()

# 동영상 파일이 열렸을 때
while cap.isOpened():
    ret, frame = cap.read() # 성공여부, 프레임
    if not ret:
        print("더 이상 가져올 프레임이 없음")
        break
    cv2.imshow('skyrim', frame)
    if cv2.waitKey(24) == ord('q'): # q를 누르면 종료
        print('사용자 Q 입력에 의해 종료됨')
        break

cap.release() # 자원 해제
cv2.destroyAllWindows() # 모든 창 닫기