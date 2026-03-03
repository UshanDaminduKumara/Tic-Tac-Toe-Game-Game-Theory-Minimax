#pip install numpy pygame
import sys
import pygame
import numpy as np
import engine  # Import your formal minimax logic

# --- CONFIGURATION ---
pygame.init()
WIDTH, HEIGHT = 600, 600
LINE_WIDTH = 12
BOARD_ROWS, BOARD_COLS = 3, 3
SQUARE_SIZE = WIDTH // BOARD_COLS
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25

# YOUR SPECIFIC COLORS
BG_COLOR = (0, 179, 104)      # #00B368 (Pro Green)
LINE_COLOR = (240, 248, 255)  # #F0F8FF (Light Blue)
WHITE = (255, 255, 255)       # #FFFFFF (White)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('TIC TAC TOE - PRO GREEN THEME')

msg_font = pygame.font.SysFont('Arial', 75, bold=True)
hint_font = pygame.font.SysFont('Arial', 22, bold=False)

board = np.zeros((BOARD_ROWS, BOARD_COLS))

# --- DRAWING FUNCTIONS ---
def draw_lines():
    screen.fill(BG_COLOR)
    for i in range(1, BOARD_ROWS):
        # Horizontal lines
        pygame.draw.line(screen, LINE_COLOR, (0, i * SQUARE_SIZE), (WIDTH, i * SQUARE_SIZE), LINE_WIDTH)
        # Vertical lines
        pygame.draw.line(screen, LINE_COLOR, (i * SQUARE_SIZE, 0), (i * SQUARE_SIZE, HEIGHT), LINE_WIDTH)

def draw_figures():
    for row in range(BOARD_ROWS):
        for col in range(BOARD_COLS):
            if board[row][col] == 1: # User (O)
                pygame.draw.circle(screen, WHITE, (int(col * SQUARE_SIZE + SQUARE_SIZE // 2), int(row * SQUARE_SIZE + SQUARE_SIZE // 2)), CIRCLE_RADIUS, CIRCLE_WIDTH)
            elif board[row][col] == 2: # AI (X)
                # Drawing X using white lines
                pygame.draw.line(screen, WHITE, (col * SQUARE_SIZE + SQUARE_SIZE // 4, row * SQUARE_SIZE + SQUARE_SIZE // 4), (col * SQUARE_SIZE + 3 * SQUARE_SIZE // 4, row * SQUARE_SIZE + 3 * SQUARE_SIZE // 4), CROSS_WIDTH)
                pygame.draw.line(screen, WHITE, (col * SQUARE_SIZE + SQUARE_SIZE // 4, row * SQUARE_SIZE + 3 * SQUARE_SIZE // 4), (col * SQUARE_SIZE + 3 * SQUARE_SIZE // 4, row * SQUARE_SIZE + SQUARE_SIZE // 4), CROSS_WIDTH)

def show_result(message):
    # Text in green to pop against the white box
    text_surface = msg_font.render(message, True, BG_COLOR)
    text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT//2))
    
    # White background box for the result message
    bg_rect = text_rect.inflate(40, 20)
    pygame.draw.rect(screen, WHITE, bg_rect, border_radius=15)
    screen.blit(text_surface, text_rect)
    
    # Restart hint in white
    hint_surf = hint_font.render("Press 'R' to Restart", True, WHITE)
    hint_rect = hint_surf.get_rect(center=(WIDTH//2, HEIGHT//2 + 90))
    screen.blit(hint_surf, hint_rect)

# --- UTILS ---
def check_win(player, check_board):
    for col in range(BOARD_COLS):
        if check_board[0][col] == player and check_board[1][col] == player and check_board[2][col] == player: return True
    for row in range(BOARD_ROWS):
        if check_board[row][0] == player and check_board[row][1] == player and check_board[row][2] == player: return True
    if check_board[0][0] == player and check_board[1][1] == player and check_board[2][2] == player: return True
    if check_board[0][2] == player and check_board[1][1] == player and check_board[2][0] == player: return True
    return False

def is_board_full(check_board):
    return not np.any(check_board == 0)

# --- MAIN LOOP ---
draw_lines()
player = 1 
game_over = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN and not game_over and player == 1:
            mouseX = event.pos[0] // SQUARE_SIZE
            mouseY = event.pos[1] // SQUARE_SIZE

            if board[mouseY][mouseX] == 0:
                board[mouseY][mouseX] = 1
                if engine.TERMINAL_TEST(board, check_win, is_board_full):
                    game_over = True
                else:
                    player = 2 

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                board = np.zeros((BOARD_ROWS, BOARD_COLS))
                draw_lines()
                game_over = False
                player = 1

    if player == 2 and not game_over:
        action = engine.MINIMAX_DECISION(board, check_win, is_board_full)
        if action:
            board[action[0]][action[1]] = 2
            if engine.TERMINAL_TEST(board, check_win, is_board_full):
                game_over = True
            else:
                player = 1

    draw_figures()

    if game_over:
        if check_win(1, board):
            show_result("I WIN!")
        elif check_win(2, board):
            show_result("AI WIN!")
        else:
            show_result("DRAW!")

    pygame.display.update()