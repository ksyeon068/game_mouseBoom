import random
import  pygame
#########################################################################################################
#기본 초기화 (반드시 해야 하는 것들)

pygame.init()  

# 화면크기설정
screen_width=480
screen_height=640
screen = pygame.display.set_mode((screen_width, screen_height))

#배경넣기
background=pygame.image.load("C:\\KIMSEYEON\\python\\pygame1\\GameBg.jpg")

#캐릭터넣기
character=pygame.image.load("C:\\KIMSEYEON\\python\\pygame1\\Ch.png")
character = character.convert_alpha()  # 투명배경 있을 경우 권장
character_original = character  # 원본 저장
character_size=character.get_rect().size 
character_width=character_size[0]
character_hight=character_size[1]
character_x_pos=(screen_width/2)-(character_width/2) #화면 정 가운데부분
character_y_pos=screen_height - (character_hight - -50) #화면 세로 크기 가장 아랫부분

#npc(적)
Boom=pygame.image.load("C:\\KIMSEYEON\\python\\pygame1\\Boom.png")
Boom = Boom.convert_alpha()  # 투명배경 있을 경우 권장
Boom_original = Boom  # 원본 저장
Boom_size=Boom.get_rect().size 
Boom_width=Boom_size[0]
Boom_hight=Boom_size[1]
Boom_x_pos=random.randint(0, screen_width - Boom_width)
Boom_y_pos=0


#이동할 좌표
to_x = 0

#캐릭터 방향좌포
direction = "left" #기본방향

#이동속도
character_speed=10
Boom_speed=8

# 화면 타이틀 설정
pygame.display.set_caption("Game") #게임 이름

#fps
clock =pygame.time.Clock()

#########################################################################################################
#1. 사용자 게임 초기화(배경, 게임이미지, 좌표, 속도, 폰트 등)

running= True 
while running:
    dt = clock.tick(60)  #게임 화면의 초당 프레임 수를 설정 숫자가 낮으면 느려지고 높으면 빨라짐
   
    #2.이벤트 처리 (키보드, 마우스 등)
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            running = False 
        if event.type == pygame.KEYDOWN: #키가 눌러졌는지 확인
            if event.key == pygame.K_LEFT: #키 누르면 x축 -5만큼 움직여.
                to_x -= character_speed
                direction = "left"
            if event.key == pygame.K_RIGHT:
                to_x += character_speed
                direction = "right"
        if event.type == pygame.KEYUP: #방향키를 손에서 때면 멈춤
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                to_x = 0

    

    #3. 게임 캐릭터 위치 정의
    character_x_pos += to_x #그 위치를 반영해
    
    #화면밖으로 나가지않게하는 조건문
    if character_x_pos < 0 :
        character_x_pos = 0
    elif character_x_pos > screen_width - character_width :
        character_x_pos = screen_width - character_width

    Boom_y_pos += Boom_speed

    if Boom_y_pos > screen_height:
        Boom_y_pos = 0
        Boom_x_pos =random.randint(0, screen_width - Boom_width)

     #이미지 뒤집기
    if direction == "right":
        character = pygame.transform.flip(character_original, True, False)
    else:
        character = character_original

    #4. 충돌처리
    character_rect=character.get_rect()
    character_rect.left= character_x_pos
    character_rect.top= character_y_pos

    Boom_rect=Boom.get_rect()
    Boom_rect.left= Boom_x_pos
    Boom_rect.top= Boom_y_pos

    if character_rect.colliderect(Boom_rect):
        print("GAME OVER")
        running = False

    #5. 화면그리기
    screen.blit(background,(0,0)) #배경
    screen.blit(character,(character_x_pos,character_y_pos)) #캐릭터
    screen.blit(Boom,(Boom_x_pos,Boom_y_pos)) #npc(적)
    


    pygame.display.update() 

pygame.quit()



