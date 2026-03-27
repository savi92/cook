# 시각화 예제
import matplotlib.pyplot as plt
from matplotlib import rc

# 한글 폰트 설정
rc("font", family="gulim")

# 세로운 챠트를 그린다.
plt.figure(figsize=(10,4), dpi=600)

# 과일 가격 데이터 생성
apple  = [ 500, 600, 450, 900, 200 ]
orange = [ 400, 500, 100, 700, 800 ]
xdata  = [ "1월", "2월", "3월", "4월", "5월" ]

plt.plot(apple, label= "사과", marker="o", color="g", lw="3", markerfacecolor="#dddddd", linestyle="-." )
plt.plot(orange, label= "오렌지", marker="D", color="c", lw="3", markerfacecolor="#000000")

plt.xticks(range(0, 5, 1), xdata)

plt.legend() # 범례
plt.title("과일가격")   # 챠트 제목
plt.xlabel("날짜")     # x축 제목
plt.ylabel("가격")     # y축 제목
plt.grid()            # 챠트에 격자 표시

plt.ylim(0,1000)   # y축 최소, 최대값 지정
plt.xlim(0, 5)     # x축 최소, 최대값 지정

plt.show()
