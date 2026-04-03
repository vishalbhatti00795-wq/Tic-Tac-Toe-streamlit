import streamlit as st
import numpy as np

# Initialize board
if "board" not in st.session_state:
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.game_over = False


def check_winner(b):
    if 3 in np.sum(b, axis=1) or 3 in np.sum(b, axis=0):
        return 'X'
    if -3 in np.sum(b, axis=1) or -3 in np.sum(b, axis=0):
        return 'O'
    if np.trace(b) == 3 or np.trace(np.flip(b)) == 3:
        return 'X'
    if np.trace(b) == -3 or np.trace(np.flip(b)) == -3:
        return 'O'
    if not 0 in b:
        return 'Draw'
    return None


def make_move(row, col):
    if st.session_state.board[row][col] == 0 and not st.session_state.game_over:
        st.session_state.board[row][col] = st.session_state.current
        result = check_winner(st.session_state.board)

        if result:
            st.session_state.game_over = True
            if result == "Draw":
                st.success("It's a Draw 🤝")
            else:
                st.success(f"{result} Wins 🎉")
        else:
            st.session_state.current *= -1


def reset_game():
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.game_over = False


# UI Title
st.title("🎮 Tic Tac Toe")

player = "X" if st.session_state.current == 1 else "O"
st.write(f"### Current Player: {player}")

# Create grid
for i in range(3):
    cols = st.columns(3)
    for j in range(3):
        value = st.session_state.board[i][j]
        symbol = " "
        if value == 1:
            symbol = "X"
        elif value == -1:
            symbol = "O"

        if cols[j].button(symbol, key=f"{i}-{j}", use_container_width=True):
            make_move(i, j)

# Reset Button
st.button("🔄 Restart Game", on_click=reset_game)