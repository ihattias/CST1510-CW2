import streamlit as st
from auth import register_user, login_user
from database import create_tables, add_favourite, get_favourites, update_favourite, delete_favourite
from players import load_players, Player

st.set_page_config(page_title="Football Dashboard", layout="wide")

create_tables()

if "username" not in st.session_state:
    st.session_state.username = None

st.title("Premier League Dashboard")
st.subheader("2024/25 Player Statistics")

# Login and registration
if st.session_state.username is None:
    option = st.radio("Choose an option", ["Login", "Register"])

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if option == "Login":
        if st.button("Login"):
            if login_user(username, password):
                st.session_state.username = username.strip()
                st.rerun()
            else:
                st.error("Invalid username or password")

    else:
        if st.button("Register"):
            if register_user(username, password):
                st.success("Account created! You can now log in.")
            else:
                st.error("Username already exists or invalid details.")

    st.stop()

# Welcome message and logout
st.success("Welcome, " + st.session_state.username)

if st.sidebar.button("Logout"):
    st.session_state.username = None
    st.rerun()

# Load football data
try:
    players = load_players()
except ValueError as error:
    st.error(str(error))
    st.stop()

# Player statistics and club filter
st.header("Player Statistics")

clubs = ["All Clubs"] + sorted(players["Club"].unique().tolist())

selected_club = st.selectbox("Select a club", clubs)

if selected_club == "All Clubs":
    filtered_players = players
else:
    filtered_players = players[players["Club"] == selected_club]

st.dataframe(filtered_players)

# Statistics overview
st.header("Statistics Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Player Records", len(filtered_players))
col2.metric("Total Goals", int(filtered_players["Goals"].sum()))
col3.metric("Total Assists", int(filtered_players["Assists"].sum()))

# Goalscorer chart
st.subheader("Top 10 Goalscorers")

top_scorers = filtered_players.nlargest(10, "Goals")

st.bar_chart(top_scorers.set_index("Player Name")["Goals"])

# Individual player analysis
st.header("Individual Player Analysis")

if not filtered_players.empty:
    selected_player = st.selectbox(
        "Select a player",
        filtered_players["Player Name"].unique()
    )

    row = filtered_players[
        filtered_players["Player Name"] == selected_player
    ].iloc[0]

    player = Player(
        row["Player Name"],
        row["Club"],
        row["Goals"],
        row["Assists"]
    )

    st.write("Club:", player.club)
    st.metric("Goals", player.goals)
    st.metric("Assists", player.assists)
    st.metric("Goal Contributions", player.goal_contributions())

    # Add favourite player
    notes = st.text_area("Notes about this player")

    if st.button("Add to Favourites"):
        add_favourite(
            st.session_state.username,
            player.name,
            player.club,
            notes
        )
        st.success("Player added to favourites!")

# Display favourite players
st.header("My Favourite Players")

favourites = get_favourites(st.session_state.username)

if favourites:
    for favourite in favourites:
        st.subheader(favourite[1] + " - " + favourite[2])

        edited_notes = st.text_area(
            "Player notes",
            value=favourite[3] or "",
            key=f"notes_{favourite[0]}"
        )

        col1, col2 = st.columns(2)

        # Update favourite player notes
        if col1.button("Update Notes", key=f"update_{favourite[0]}"):
            update_favourite(
                st.session_state.username,
                favourite[0],
                edited_notes
            )
            st.rerun()

        # Delete favourite player
        if col2.button("Delete Player", key=f"delete_{favourite[0]}"):
            delete_favourite(
                st.session_state.username,
                favourite[0]
            )
            st.rerun()

        st.divider()
else:
    st.info("You have no favourite players yet.")