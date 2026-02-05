# Import necessary libraries
import pandas as pd
import numpy as np
import os

def calculate_elo_rankings():
    """Berechnet die aktuellen Elo-Werte basierend auf der historischen results.csv"""
    file_path = os.path.join('..', 'data', 'results.csv')
    if not os.path.exists(file_path):
        print(f"❌ Datei nicht gefunden: {file_path}")
        return {}

    df = pd.read_csv(file_path)
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')

    # Elo-Parameter
    k_factor = 30 
    elo_ratings = {}

    def get_elo(team):
        return elo_ratings.get(team, 1500)

    print("📊 Berechne Elo-Werte aus der Historie...")
    for index, row in df.iterrows():
        home, away = row['home_team'], row['away_team']
        r_home, r_away = get_elo(home), get_elo(away)

        # Erwartungswert
        e_home = 1 / (1 + 10 ** ((r_away - r_home) / 400))
        e_away = 1 - e_home

        # Ergebnis
        if row['home_score'] > row['away_score']:
            s_home, s_away = 1, 0
        elif row['home_score'] < row['away_score']:
            s_home, s_away = 0, 1
        else:
            s_home, s_away = 0.5, 0.5

        # Update
        elo_ratings[home] = r_home + k_factor * (s_home - e_home)
        elo_ratings[away] = r_away + k_factor * (s_away - e_away)
    
    return elo_ratings

def simulate_match(team_a, team_b, elo_dict):
    """Simuliert ein Spiel zwischen zwei Teams basierend auf ihren Elo-Werten"""
    elo_a = elo_dict.get(team_a, 1500)
    elo_b = elo_dict.get(team_b, 1500)

    # Siegwahrscheinlichkeit Team A
    expected_a = 1 / (1 + 10 ** ((elo_b - elo_a) / 400))
    
    # Tore simulieren via Poisson-Verteilung
    # (1.35 Tore ist der historische Schnitt pro Team)
    lambda_a = 1.35 * (expected_a / 0.5)
    lambda_b = 1.35 * ((1 - expected_a) / 0.5)

    score_a = np.random.poisson(lambda_a)
    score_b = np.random.poisson(lambda_b)

    return score_a, score_b

def simulate_group(group_name, teams, elo_dict):
    """Simuliert alle Spiele einer Gruppe und erstellt eine Tabelle"""
    print(f"\n--- Simulation Gruppe {group_name} ---")
    results = []
    
    # Jeder gegen jeden
    for i in range(len(teams)):
        for j in range(i + 1, len(teams)):
            t1, t2 = teams[i], teams[j]
            s1, s2 = simulate_match(t1, t2, elo_dict)
            print(f"{t1} {s1}:{s2} {t2}")
            results.append((t1, t2, s1, s2))

    # Tabelle berechnen
    table = {team: {'points': 0, 'goals_for': 0, 'goals_against': 0} for team in teams}
    for t1, t2, s1, s2 in results:
        table[t1]['goals_for'] += s1
        table[t1]['goals_against'] += s2
        table[t2]['goals_for'] += s2
        table[t2]['goals_against'] += s1
        
        if s1 > s2:
            table[t1]['points'] += 3
        elif s2 > s1:
            table[t2]['points'] += 3
        else:
            table[t1]['points'] += 1
            table[t2]['points'] += 1

    # Sortieren nach Punkten und Tordifferenz
    sorted_table = sorted(table.items(), 
                         key=lambda x: (x[1]['points'], x[1]['goals_for'] - x[1]['goals_against']), 
                         reverse=True)
    
    print(f"\nEndstand Gruppe {group_name}:")
    for team, stats in sorted_table:
        diff = stats['goals_for'] - stats['goals_against']
        print(f"{team:15} | Pkt: {stats['points']} | Tore: {stats['goals_for']}:{stats['goals_against']} ({diff:+})")

if __name__ == "__main__":
    # 1. Elo berechnen
    elo_ratings = calculate_elo_rankings()

    # 2. Beispiel-Gruppe A für 2026 (offizielle Teilnehmer teils noch offen)
    # Wir nehmen hier Mexiko und starke Qualifikanten/Teilnehmer
    gruppe_a = ["Mexico", "South Africa", "South Korea", ""] 
    gruppe_b = ["Kanada", "Katar", "Switzerland", ""]
    gruppe_c = ["Brazil", "Marokko", "Haiti", "Schottland"]
    gruppe_d = ["USA", "Paraguay", "Australien", ""]
    gruppe_e = ["Germany", "Curacao", "Ivory Coast", "Ecuador"]
    gruppe_f = ["Netherland", "Japan", "", "Tunisia"]
    gruppe_g = ["Belgium", "Egypt", "Iran", "New Zealand"]
    gruppe_h = ["Spain", "Cap Verde", "Saudi Arabia", "Uruguay"]
    gruppe_i = ["France", "Senegal", "Norway", ""]
    gruppe_j = ["Argentina", "Algeria", "Austria", "Jordan"]
    gruppe_k = ["Portugal", "Usbekistan", "Columbia", ""]
    gruppe_l = ["England", "Croatia", "Ghana", "Panama"]



    

    # 3. Simulation starten
    res_A = simulate_group("A", gruppe_a, elo_ratings)
    res_B = simulate_group("B", gruppe_b, elo_ratings)
    res_C = simulate_group("C", gruppe_c, elo_ratings)
    res_D = simulate_group("D", gruppe_d, elo_ratings)
    res_E = simulate_group("E", gruppe_e, elo_ratings)
    res_F = simulate_group("F", gruppe_f, elo_ratings)
    res_G = simulate_group("G", gruppe_g, elo_ratings)
    res_H = simulate_group("H", gruppe_h, elo_ratings)
    res_I = simulate_group("I", gruppe_i, elo_ratings)
    res_J = simulate_group("J", gruppe_j, elo_ratings)
    res_K = simulate_group("K", gruppe_k, elo_ratings)
    res_L = simulate_group("L", gruppe_l, elo_ratings)

# %%



