import numpy as np

BOARD_ROWS, BOARD_COLS = 3, 3

def ACTIONS(state):
    return [(r, c) for r in range(BOARD_ROWS) for c in range(BOARD_COLS) if state[r][c] == 0]

def TERMINAL_TEST(state, check_win_func, is_full_func):
    return check_win_func(1, state) or check_win_func(2, state) or is_full_func(state)

def UTILITY(state, check_win_func):
    if check_win_func(2, state): return 1
    if check_win_func(1, state): return -1
    return 0

def MINIMAX_DECISION(state, check_win_func, is_full_func):
    best_v = -float('inf')
    best_action = None
    for a in ACTIONS(state):
        temp_state = state.copy()
        temp_state[a[0]][a[1]] = 2 
        v = MIN_VALUE(temp_state, check_win_func, is_full_func)
        if v > best_v:
            best_v = v
            best_action = a
    return best_action

def MAX_VALUE(state, check_win_func, is_full_func):
    if TERMINAL_TEST(state, check_win_func, is_full_func):
        return UTILITY(state, check_win_func)
    v = -float('inf')
    for a in ACTIONS(state):
        temp_state = state.copy()
        temp_state[a[0]][a[1]] = 2
        v = max(v, MIN_VALUE(temp_state, check_win_func, is_full_func))
    return v

def MIN_VALUE(state, check_win_func, is_full_func):
    if TERMINAL_TEST(state, check_win_func, is_full_func):
        return UTILITY(state, check_win_func)
    v = float('inf')
    for a in ACTIONS(state):
        temp_state = state.copy()
        temp_state[a[0]][a[1]] = 1
        v = min(v, MAX_VALUE(temp_state, check_win_func, is_full_func))
    return v