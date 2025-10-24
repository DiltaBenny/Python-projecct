import streamlit as st
import random

# 🎮 Basic setup
st.set_page_config(page_title="Multiplayer Stone Paper Scissors Pencil", page_icon="🎯")
st.title("🪨 Stone • 📄 Paper • ✂️ Scissors • ✏️ Pencil")
st.write("Play Stone–Paper–Scissors–Pencil with your friends or against computers! Supports up to 5 players 😎")

# --- Initialize session state ---
if "scores" not in st.session_state:
    st.session_state.scores = {}
if "num_players" not in st.session_state:
    st.session_state.num_players = 2

# --- Sidebar ---
st.sidebar.header("Game Settings")
num_players = st.sidebar.slider("Select Number of Players:", 2, 5, st.session_state.num_players)
st.session_state.num_players = num_players

# Initialize scores
for i in range(1, num_players + 1):
    player_name = f"Player {i}"
    if player_name not in st.session_state.scores:
        st.session_state.scores[player_name] = 0

# Choices & Emoji
choices = ["Stone", "Paper", "Scissors", "Pencil"]
emoji = {"Stone": "🪨", "Paper": "📄", "Scissors": "✂️", "Pencil": "✏️"}

st.markdown("---")

# --- Player Type and Choices ---
st.subheader("✋ Player Moves")
player_choices = {}
cols = st.columns(num_players)

for i, col in enumerate(cols, start=1):
    with col:
        player_name = f"Player {i}"
        player_type = st.radio(
            f"{player_name} Type",
            ["Human", "Computer"],
            key=f"type_{i}",
            horizontal=True
        )

        if player_type == "Human":
            choice = st.selectbox(f"{player_name} Move", choices, key=f"p{i}")
        else:
            choice = random.choice(choices)
            st.write(f"🤖 Computer chose: {emoji[choice]} {choice}")

        player_choices[player_name] = choice

# --- Determine Winner Function ---
def find_winners(player_choices):
    unique_moves = set(player_choices.values())

    # All players chose same move
    if len(unique_moves) == 1:
        return [], "It's a tie! 🤝"

    # Rules for who beats whom
    win_map = {
        "Stone": ["Scissors", "Pencil"],
        "Scissors": ["Paper", "Pencil"],
        "Paper": ["Stone"],
        "Pencil": ["Paper"]
    }

    # Determine possible winners
    move_strength = {}
    for move in unique_moves:
        defeated = [m for m in unique_moves if m in win_map[move]]
        move_strength[move] = len(defeated)

    # Find max strength
    max_strength = max(move_strength.values())
    winning_moves = [move for move, strength in move_strength.items() if strength == max_strength]

    if len(winning_moves) == 1:
        winners = [p for p, m in player_choices.items() if m == winning_moves[0]]
        return winners, f"{', '.join(winners)} win(s)! 🎉"
    else:
        return [], "It's a tie! 🤝"

# --- Play Button ---
if st.button("🎮 Play"):
    winners, result_text = find_winners(player_choices)

    st.subheader("📊 Results")
    for p, move in player_choices.items():
        st.write(f"**{p} chose:** {emoji[move]} {move}")

    if winners:
        for winner in winners:
            st.session_state.scores[winner] += 1
        st.success(result_text)
        st.balloons()
    else:
        st.info(result_text)

# --- Scoreboard ---
st.markdown("---")
st.subheader("🏆 Scoreboard")

score_cols = st.columns(num_players)
for i, col in enumerate(score_cols, start=1):
    player_name = f"Player {i}"
    with col:
        st.metric(player_name, st.session_state.scores[player_name])

# --- Reset Scores ---
if st.button("🔁 Reset Scores"):
    for player in st.session_state.scores:
        st.session_state.scores[player] = 0
    st.info("Scores reset successfully!")

# --- Footer ---
st.markdown("---")
st.caption("Built with ❤️ using Streamlit — Multiplayer + Computer Mode + Pencil Edition")
