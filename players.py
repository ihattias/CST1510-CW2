import pandas as pd

def load_players():
    try:
        data = pd.read_csv("players.csv")
    except FileNotFoundError:
        raise ValueError("Football dataset could not be found.")
    except pd.errors.ParserError:
        raise ValueError("Football dataset is incorrectly formatted.")

    try:
        data = data[["Player Name", "Club", "Nationality", "Position",
                     "Appearances", "Minutes", "Goals", "Assists"]]
    except KeyError:
        raise ValueError("Required columns are missing from the dataset.")

    numeric_columns = ["Appearances", "Minutes", "Goals", "Assists"]

    for column in numeric_columns:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    data = data.dropna()
    data = data.drop_duplicates()
    return data


class Player:
    def __init__(self, name, club, goals, assists):
        self.name = name
        self.club = club
        self.goals = goals
        self.assists = assists

    def goal_contributions(self):
        return self.goals + self.assists


if __name__ == "__main__":
    players = load_players()
    row = players.iloc[1]

    player = Player(
        row["Player Name"],
        row["Club"],
        row["Goals"],
        row["Assists"]
    )

    print(player.name)
    print(player.goal_contributions())