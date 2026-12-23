import pygame
import random
import sys

pygame.init()

# 画面設定
TILE = 30
COLS = 21
ROWS = 21
WIDTH = COLS * TILE
HEIGHT = ROWS * TILE + 50

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Pacman")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)

# 色
BLACK = (0, 0, 0)
BLUE = (30, 50, 220)
YELLOW = (255, 230, 0)
WHITE = (255, 255, 255)
RED = (255, 50, 50)
PINK = (255, 120, 200)

# 迷路（# = 壁、. = ドット）
maze = [
"#####################",
"#.........#.........#",
"#.###.###.#.###.###.#",
"#...................#",
"#.###.#.#####.#.###.#",
"#.....#...#...#.....#",
"#####.###.#.###.#####",
"#......... ........#",
"#.###.##   ##.###..#",
"#...#.........#....#",
"###.#.##   ##.#.####",
"#.....#     #......#",
"#.###.#######.###..#",
"#........#........#",
"#.###.##.#.##.###..#",
"#...#.........#....#",
"###.#.#######.#.####",
"#.................#",
"#.###.###.###.###.#",
"#..................#",
"#####################"
]

# 迷路をリストに変換
maze = [list(row.ljust(COLS, "#")[:COLS]) for row in maze]

# プレイヤー
player_x = 1
player_y = 1
direction = (0, 0)

# 敵
ghosts = [
    [COLS - 2, 1, RED],
    [COLS - 2, ROWS - 2, PINK]
]

score = 0
game_over = False
win = False

def can_move(x, y):
    return (
        0 <= x < COLS and
        0 <= y < ROWS and
        maze[y][x] != "#"
    )

def draw():
    screen.fill(BLACK)

    # 迷路とドット
    for y in range(ROWS):
        for x in range(COLS):
            px = x * TILE
            py = y * TILE

            if maze[y][x] == "#":
                pygame.draw.rect(
                    screen, BLUE,
                    (px, py, TILE, TILE)
                )
            elif maze[y][x] == ".":
                pygame.draw.circle(
                    screen, WHITE,
                    (px + TILE//2, py + TILE//2), 4
                )

    # プレイヤー
    pygame.draw.circle(
        screen, YELLOW,
        (player_x*TILE + TILE//2,
         player_y*TILE + TILE//2),
        TILE//2 - 2
    )

    # 敵
    for gx, gy, color in ghosts:
        pygame.draw.circle(
            screen, color,
            (gx*TILE + TILE//2,
             gy*TILE + TILE//2),
            TILE//2 - 2
        )

    # スコア
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, ROWS*TILE + 10))

    if game_over or win:
        message = "GAME OVER!" if game_over else "YOU WIN!"
        result = font.render(message, True, YELLOW)
        screen.blit(
            result,
            (WIDTH//2 - result.get_width()//2, HEIGHT//2)
        )

    pygame.display.flip()

# メインループ
move_timer = 0
ghost_timer = 0

while True:
    dt = clock.tick(60)
    move_timer += dt
    ghost_timer += dt

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direction = (0, -1)
            elif event.key == pygame.K_DOWN:
                direction = (0, 1)
            elif event.key == pygame.K_LEFT:
                direction = (-1, 0)
            elif event.key == pygame.K_RIGHT:
                direction = (1, 0)

            if event.key == pygame.K_r and (game_over or win):
                pygame.quit()
                sys.exit()

    if not game_over and not win:

        # プレイヤー移動
        if move_timer > 130:
            move_timer = 0

            nx = player_x + direction[0]
            ny = player_y + direction[1]

            if can_move(nx, ny):
                player_x = nx
                player_y = ny

                if maze[player_y][player_x] == ".":
                    maze[player_y][player_x] = " "
                    score += 10

        # 敵の移動
        if ghost_timer > 450:
            ghost_timer = 0

            for ghost in ghosts:
                gx, gy, color = ghost

                moves = [
                    (gx+1, gy),
                    (gx-1, gy),
                    (gx, gy+1),
                    (gx, gy-1)
                ]

                valid = [
                    (x, y) for x, y in moves
                    if can_move(x, y)
                ]

                if valid:
                    # プレイヤーに近づく方向を優先
                    valid.sort(
                        key=lambda p:
                        abs(p[0]-player_x) +
                        abs(p[1]-player_y)
                    )

                    # ときどきランダムに動く
                    if random.random() < 0.3:
                        nx, ny = random.choice(valid)
                    else:
                        nx, ny = valid[0]

                    ghost[0] = nx
                    ghost[1] = ny

        # 敵との接触判定
        for gx, gy, color in ghosts:
            if player_x == gx and player_y == gy:
                game_over = True

        # ドットが残っているか確認
        remaining = any(
            "." in row for row in maze
        )

        if not remaining:
            win = True

    draw()