import random
import streamlit as st

st.set_page_config(page_title="Stone Paper Scissors", page_icon="🎮", layout="centered")

# Initialize session state so scores persist across button clicks
if "user_score" not in st.session_state:
    st.session_state.user_score = 0
if "comp_score" not in st.session_state:
    st.session_state.comp_score = 0
if "ties" not in st.session_state:
    st.session_state.ties = 0
if "last_result" not in st.session_state:
    st.session_state.last_result = None
if "history" not in st.session_state:
    st.session_state.history = []

CHOICES = {
    "Stone": "🪨",
    "Paper": "📄",
    "Scissors": "✂️",
}

def play_round(user_move: str):
    comp_move = random.choice(list(CHOICES.keys()))

    if user_move == comp_move:
        st.session_state.ties += 1
        outcome = "Tie"
        banner = f"It's a Tie! Both chose {CHOICES[user_move]} **{user_move}**."
    elif (
        (user_move == "Stone" and comp_move == "Scissors")
        or (user_move == "Paper" and comp_move == "Stone")
        or (user_move == "Scissors" and comp_move == "Paper")
    ):
        st.session_state.user_score += 1
        outcome = "You Win"
        banner = f"You Win! {CHOICES[user_move]} **{user_move}** beats {CHOICES[comp_move]} **{comp_move}**."
    else:
        st.session_state.comp_score += 1
        outcome = "Computer Wins"
        banner = f"Computer Wins! {CHOICES[comp_move]} **{comp_move}** beats {CHOICES[user_move]} **{user_move}**."

    st.session_state.last_result = (outcome, banner)
    st.session_state.history.insert(
        0,
        {
            "Round": len(st.session_state.history) + 1,
            "Your Move": f"{CHOICES[user_move]} {user_move}",
            "Computer Move": f"{CHOICES[comp_move]} {comp_move}",
            "Result": outcome,
        },
    )

def reset_game():
    st.session_state.user_score = 0
    st.session_state.comp_score = 0
    st.session_state.ties = 0
    st.session_state.last_result = None
    st.session_state.history = []

# --- UI Layout ---
st.title("🎮 Stone, Paper, Scissors")
st.caption("Click a button below to make your move against the computer.")

# Live Scoreboard
col1, col2, col3 = st.columns(3)
col1.metric("You", st.session_state.user_score)
col2.metric("Ties", st.session_state.ties)
col3.metric("Computer", st.session_state.comp_score)

st.divider()

# Move Buttons
st.subheader("Choose Your Move")
b1, b2, b3 = st.columns(3)
with b1:
    st.button("🪨 Stone", use_container_width=True, on_click=play_round, args=("Stone",))
with b2:
    st.button("📄 Paper", use_container_width=True, on_click=play_round, args=("Paper",))
with b3:
    st.button("✂️ Scissors", use_container_width=True, on_click=play_round, args=("Scissors",))

# Round Outcome Banner
if st.session_state.last_result:
    outcome, banner = st.session_state.last_result
    if outcome == "You Win":
        st.success(banner)
    elif outcome == "Computer Wins":
        st.error(banner)
    else:
        st.info(banner)

# Match History Table & Reset
if st.session_state.history:
    st.subheader("Match History")
    st.dataframe(st.session_state.history, use_container_width=True, hide_index=True)
    st.button("🔄 Reset Scores", on_click=reset_game)