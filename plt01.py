# 시각화 예제
import matplotlib.pyplot as plt
from matplotlib import rc

# 한글 폰트 설정
rc("font", family="gulim")

# 그래프를 그릴 영역 생성
plt.figure(figsize=(4,2), dpi=300)

# 데이터를 준비한다
ydata = [ 80, 30, 70, 120, 50 ]

# 선그래프를 그린다
plt.plot(ydata)

# 그래프 제목 지정
plt.title("예제 그래프")

plt.show()

#==================================================================

# 그래프를 그릴 영역 생성
plt.figure(figsize=(10,4), dpi=600)\

xdata = [ "봄", "여름", "가을", "겨울" ]
ydata = [ 80, 30, 70, 40 ]

plt.title("떡갈비")  # 차트 제목
plt.xlabel("계절")   # x축 제목
plt.ylabel("언급수") # y축 제목

plt.plot(xdata, ydata, marker="D", color="r", lw="3" )

# 출력된 이미지를 파일로 저장
# 확장자를 보고 해당 확장자 파일로 저장
plt.savefig("plt01.png")
plt.show()
