import pygame #게임 및 애니메이션 제작
import random #랜덤한 값 생성
import math #수학 계산 기능

pygame.init() #pygame 초기화

#화면 크기 설정
WIDTH = 800
HEIGHT = 800

#set_mode() : 화면 생성 함수
#display : pygame 안에서 화면 관리를 담당하는 모듈

#1. pygame에서 2. display라는 화면 관리 모듈을 찾아서
#3. set_mode()로 가로 800px, 세로 800px인 창을 만들고 4. 만들어진 화면을 screen이라는 변수에 저장한다.
screen = pygame.display.set_mode((WIDTH, HEIGHT))

#창의 제목 설정
pygame.display.set_caption("Christmas Tree")

#프로그램 실행 여부
running = True

#time : 시간 관리를 담당하는 모듈
#Clock() : 시간과 반복 속도를 관리하는 객체 생성

#pygame 라이브러리에 시간과 반복 속도를 관리하는 객체 생성
clock = pygame.time.Clock()

#눈 개수 랜덤 생성
snow = []

for i in range(100):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    size = random.randint(1, 4)  #사이즈 1~4 랜덤 뽑기
    speed = random.randint(1, 3) #스피드 1~3 랜덤 뽑기

    snow.append([x, y, size, speed])

#트리 만들기
tree = []

for i in range(2000):
    y = random.randint(150, 599)

    #지그재그 트리 만들기 위해 트리가 몇 번째 층인지 계산
    layer = (y - 150) // 150
    #층과 높이에 따른 트리의 가로 반너비 계산
    width = layer * 45 + int(((y - 150) % 150 / 150) ** 0.65 * 95)
    # 트리 중심인 400을 기준으로 랜덤 x좌표 생성
    x = random.randint(400 - width, 400 + width)
    tree.append([x, y])

#전구 만들기
lights = []

#사용 가능한 전구 색상 4가지
colors = [(255, 210, 120),
            (255, 240, 196),
            (232, 172, 80),
            (255, 250, 230)]

for i in range(50):
    #random.choice(tree) : 기존 트리 점 중 하나의 좌표 선택
    x, y = random.choice(tree)
    #색상 4개 중 하나 선택
    color = random.choice(colors)
    # 전구 밝기_math.pi : 원주율(약 3.14)
    #전구마다 반짝이는 타이밍을 다르게 설정
    phase = random.uniform(0, 2 * math.pi)

    lights.append([x, y, color, phase])

#별 만들기
star = []

for i in range(10):
    #360도를 10등분하고 라디안으로 변환
    angle = math.radians(i * 36 - 90)

    if i % 2 == 0:
        radius = 25
    else:
        radius = 10

    x = 400 + math.cos(angle) * radius
    y = 125 + math.sin(angle) * radius

    star.append((x, y))

#선물 상자 좌표, 크기, 색상
gifts = [
    [145, 575, 70, 65, (150, 35, 45)],
    [210, 550, 85, 85, (40, 110, 80)],
    [290, 580, 75, 65, (220, 180, 100)],
    [360, 535, 95, 105, (170, 50, 60)],
    [450, 560, 90, 80, (130, 105, 80)],
    [535, 585, 85, 60, (190, 145, 95)]
]

#전체 위치 아래로 이동
for a in tree:
    a[1] += 60

for l in lights:
    l[1] += 60

#별의 모든 꼭짓점을 아래로 60px 이동
star = [(x, y + 60) for x, y in star]

for g in gifts:
    g[0] += 20
    g[1] += 60

#별 주변에 빛 추가
#투명도를 사용할 수 있는 120x120 크기의 별도 화면 생성
glow = pygame.Surface((120, 120), pygame.SRCALPHA)

for r in range(60, 0, -1):
    #alpha : 투명도
    #중심에 가까워질수록 불투명하게 설정
    alpha = int(90 * (1 - r / 60))
    #투명도가 적용된 금빛 원을 glow 화면에 그림
    pygame.draw.circle(glow, (255, 215, 100, alpha), (60, 60), r)

#크리스마스 문구
#Georgia 글꼴, 크기 38, 기울임꼴 설정
font = pygame.font.SysFont("Georgia", 38, italic=True)
#문구를 금빛 색상의 이미지처럼 생성
#True는 글자의 가장자리를 부드럽게 처리
message = font.render("Merry Christmas", True, (255, 220, 150))
#화면에 표시할 객체의 데이터 생성 완료

#메인 루프: 이벤트 처리 및 화면 렌더링
while running:
    #발생한 사용자 이벤트 확인
    for event in pygame.event.get():
        #창 닫기 이벤트 : pygame.QUIT
        if event.type == pygame.QUIT:
            running = False

    #배경색 칠하기
    screen.fill((0, 0, 0))

    #2000번 반복해서 초록색 점 그리기
    for t in tree:
        pygame.draw.circle(screen, (0, 180, 70), (t[0], t[1]), 2)

    #전구 시간 측정
    time = pygame.time.get_ticks() / 1000

    #전구 추가
    for l in lights:
        #시간에 따라 전구 밝기를 0~1 사이에서 변화시킴
        brightness = (math.sin(time * 3 + l[3]) + 1) / 2
        #밝기 범위를 55~100%로 조절
        brightness = 0.55 + brightness * 0.45

        color = tuple(int(c * brightness) for c in l[2])

        pygame.draw.circle(screen, color, (l[0], l[1]), 4)

    #blit() : 다른 화면이나 이미지 등을 지정한 좌표에 붙여주는 기능
    #준비해둔 별빛 화면에 붙이기
    screen.blit(glow, (340, 125))
    #polygon() : 여러 개의 좌표를 순서대로 연결해서 도형 그리는 함수
    #별 추가_별 색상 칠하기
    pygame.draw.polygon(screen, (255, 215, 100), star)

    #선물 상자
    for g in gifts:
        x, y, w, h, color = g

        #밝은 색과 어두운 색
        light = tuple(min(255, c + 30) for c in color)
        dark = tuple(int(c * 0.7) for c in color)

        #상자 윗면
        pygame.draw.polygon(screen, light,
                            [(x, y), (x + 7, y - 7),
                             (x + w + 7, y - 7), (x + w, y)])

        #상자 옆면
        pygame.draw.polygon(screen, dark,
                            [(x + w, y), (x + w + 7, y - 7),
                             (x + w + 7, y + h - 7), (x + w, y + h)])

        #상자 앞면
        pygame.draw.rect(screen, color, (x, y, w, h))

        #세로 리본
        pygame.draw.rect(screen, (255, 220, 150),
                         (x + w // 2 - 4, y, 8, h))

        #가로 리본
        pygame.draw.rect(screen, (255, 220, 150),
                         (x, y + h // 2 - 4, w, 8))

    #눈 떨어뜨리기
    for s in snow:
        #각 눈에 저장된 속도에 따라 아래로 1~3px 이동
        #무작위로 생성되는 스피드 랜덤으로 저장해서 y에 추가
        s[1] += s[3]

        #눈이 화면 벗어나면 다시 처음부터
        if s[1] > HEIGHT:
            s[1] = 0

        #pygame.draw.circle () : 원을 그릴 함수
        #screen 안에 원을 그려라_(255, 255, 255) 색깔_(x, y) 원의 중심 좌표_3 반지름
        pygame.draw.circle(screen, (255, 255, 255), (s[0], s[1]), s[2])

    # 크리스마스 문구
    screen.blit(message, (400 - message.get_width() // 2, 95))

    #지금까지 그린거 화면에 보여주는 함수
    pygame.display.flip()

    #초당 최대 10프레임으로 제한
    clock.tick(10)

pygame.quit()
