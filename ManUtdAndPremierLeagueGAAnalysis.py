import matplotlib.pyplot as plt
import pandas as pd
import soccerdata as sd


# Comparar Man Utd 2024-2025 Golos marcados com 2025-2026 nas jornadas jogadas
FBRef2024 = sd.FBref(leagues="ENG-Premier League", seasons=2024)
FBRef2025 = sd.FBref(leagues="ENG-Premier League", seasons=2025)

Team = "Manchester Utd"

Team_Season_Stats_2024 = FBRef2024.read_team_match_stats(team=Team)
Goals_Scored_2024 = Team_Season_Stats_2024["GF"]
Values_2024 = []

Team_Season_Stats_2025 = FBRef2025.read_team_match_stats(team=Team)
Goals_Scored_2025 = Team_Season_Stats_2025["GF"].dropna()
Values_2025 = []

WeekdaysPlayed = 0
GoalsScored = 0

for i in range(len(Goals_Scored_2025)):
    GoalsScored += int(Goals_Scored_2025[i])
    Values_2025.append(GoalsScored)
    WeekdaysPlayed += 1

GoalsScored = 0
for i in range(WeekdaysPlayed):
    GoalsScored += int(Goals_Scored_2024[i])
    Values_2024.append(GoalsScored)



DataFrame = pd.DataFrame({'2024-2025':Values_2024,
                  '2025-2026':Values_2025})

Graph = DataFrame.plot.bar()
Graph.set_title("Man Utd Goals Scored")
Graph.set_xlabel("Weekdays")
Graph.set_ylabel("Goals Scored")
plt.show()
# Podemos ver que este ano o Man Utd está mais finalizador.
# Curiosamente, a distância entre os valores das duas seasons não é mais acentuada porque o United marca 4 frente ao Everton, na 13ª jornada


# Comparar G+A de 2024-2025 com 2025-2026 dos top 10 jogadores. Não que seja justo verificar 38 jornadas com 15 (na altura deste script)
# mas dá para ver se há algum jogador a manter uma boa contribuição para Golos da equipa

NumPlayers = 10

PlayerSeasonStatsGA = FBRef2024.read_player_season_stats()['Performance']['G+A']
PlayerSeason2024StatsGASorted = PlayerSeasonStatsGA.sort_values(ascending=False).head(NumPlayers)
PlayerNamesAndValues2024 = {}
for i in range(len(PlayerSeason2024StatsGASorted)):
    PlayerNamesAndValues2024[PlayerSeason2024StatsGASorted.index[i][3]] = PlayerSeason2024StatsGASorted[i]

PlayerSeasonStatsGA = FBRef2025.read_player_season_stats()['Performance']['G+A']
PlayerSeason2025StatsGASorted = PlayerSeasonStatsGA.sort_values(ascending=False).head(NumPlayers)
PlayerNamesAndValues2025 = {}
for i in range(len(PlayerSeason2025StatsGASorted)):
    PlayerNamesAndValues2025[PlayerSeason2025StatsGASorted.index[i][3]] = PlayerSeason2025StatsGASorted[i]

DataFrame = pd.DataFrame({'2024-2025':PlayerNamesAndValues2024,
                          '2025-2026':PlayerNamesAndValues2025})

Graph = DataFrame.plot.bar()
Graph.set_title("Seasons 2024-2025 & 2025-2026 G+A")
Graph.set_xlabel("Player")
Graph.set_ylabel("G+A")
plt.show()
# Podemos confirmar que apenas o Haaland e o Mbeumo são os únicos que aparecem tanto em 2024-2025 como 2025-2026
# O Haaland já quase igualou as suas contribuições com pouco mais de um terço da época percorrida
# O Mbeumo, mesmo mudando de equipa, está a conseguir ser igualmente importante
# Aumentando o número de jogadores a ver, certamente encontramos mais alguns que entram nas duas seasons