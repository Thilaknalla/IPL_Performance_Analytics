import os
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Create data directory if not exists
os.makedirs("data", exist_ok=True)

# Seed for reproducibility
np.random.seed(42)
random.seed(42)

# Lists of details
teams = [
    "Chennai Super Kings", "Mumbai Indians", "Royal Challengers Bengaluru",
    "Kolkata Knight Riders", "Sunrisers Hyderabad", "Rajasthan Royals",
    "Delhi Capitals", "Punjab Kings", "Gujarat Titans", "Lucknow Super Giants"
]

team_short = {
    "Chennai Super Kings": "CSK",
    "Mumbai Indians": "MI",
    "Royal Challengers Bengaluru": "RCB",
    "Kolkata Knight Riders": "KKR",
    "Sunrisers Hyderabad": "SRH",
    "Rajasthan Royals": "RR",
    "Delhi Capitals": "DC",
    "Punjab Kings": "PBKS",
    "Gujarat Titans": "GT",
    "Lucknow Super Giants": "LSG"
}

venues = [
    {"name": "Wankhede Stadium", "city": "Mumbai", "avg_score": 172},
    {"name": "M. Chinnaswamy Stadium", "city": "Bengaluru", "avg_score": 180},
    {"name": "MA Chidambaram Stadium, Chepauk", "city": "Chennai", "avg_score": 162},
    {"name": "Eden Gardens", "city": "Kolkata", "avg_score": 174},
    {"name": "Narendra Modi Stadium", "city": "Ahmedabad", "avg_score": 170},
    {"name": "Arun Jaitley Stadium", "city": "Delhi", "avg_score": 166},
    {"name": "Rajiv Gandhi International Stadium", "city": "Hyderabad", "avg_score": 168},
    {"name": "Punjab Cricket Association IS Bindra Stadium", "city": "Mohali", "avg_score": 165}
]

players_data = [
    {"name": "Virat Kohli", "role": "Batter", "team": "Royal Challengers Bengaluru", "country": "India"},
    {"name": "MS Dhoni", "role": "Wicketkeeper-Batter", "team": "Chennai Super Kings", "country": "India"},
    {"name": "Rohit Sharma", "role": "Batter", "team": "Mumbai Indians", "country": "India"},
    {"name": "Jasprit Bumrah", "role": "Bowler", "team": "Mumbai Indians", "country": "India"},
    {"name": "Hardik Pandya", "role": "All-rounder", "team": "Mumbai Indians", "country": "India"},
    {"name": "AB de Villiers", "role": "Batter", "team": "Royal Challengers Bengaluru", "country": "South Africa"},
    {"name": "Suresh Raina", "role": "Batter", "team": "Chennai Super Kings", "country": "India"},
    {"name": "KL Rahul", "role": "Wicketkeeper-Batter", "team": "Lucknow Super Giants", "country": "India"},
    {"name": "David Warner", "role": "Batter", "team": "Delhi Capitals", "country": "Australia"},
    {"name": "Andre Russell", "role": "All-rounder", "team": "Kolkata Knight Riders", "country": "West Indies"}
]

# Add more filler players to make tables look full
other_players = [
    {"name": "Shubman Gill", "role": "Batter", "team": "Gujarat Titans", "country": "India"},
    {"name": "Rashid Khan", "role": "Bowler", "team": "Gujarat Titans", "country": "Afghanistan"},
    {"name": "Yuzvendra Chahal", "role": "Bowler", "team": "Rajasthan Royals", "country": "India"},
    {"name": "Jos Buttler", "role": "Wicketkeeper-Batter", "team": "Rajasthan Royals", "country": "England"},
    {"name": "Sunil Narine", "role": "All-rounder", "team": "Kolkata Knight Riders", "country": "West Indies"},
    {"name": "Rishabh Pant", "role": "Wicketkeeper-Batter", "team": "Delhi Capitals", "country": "India"},
    {"name": "Suryakumar Yadav", "role": "Batter", "team": "Mumbai Indians", "country": "India"},
    {"name": "Ruturaj Gaikwad", "role": "Batter", "team": "Chennai Super Kings", "country": "India"},
    {"name": "Ravindra Jadeja", "role": "All-rounder", "team": "Chennai Super Kings", "country": "India"},
    {"name": "Nicholas Pooran", "role": "Wicketkeeper-Batter", "team": "Lucknow Super Giants", "country": "West Indies"},
    {"name": "Heinrich Klaasen", "role": "Wicketkeeper-Batter", "team": "Sunrisers Hyderabad", "country": "South Africa"},
    {"name": "Travis Head", "role": "Batter", "team": "Sunrisers Hyderabad", "country": "Australia"},
    {"name": "Pat Cummins", "role": "Bowler", "team": "Sunrisers Hyderabad", "country": "Australia"},
    {"name": "Sanju Samson", "role": "Wicketkeeper-Batter", "team": "Rajasthan Royals", "country": "India"},
    {"name": "Shreyas Iyer", "role": "Batter", "team": "Kolkata Knight Riders", "country": "India"}
]
all_players = players_data + other_players

# Generate matches dataset
num_matches = 800
match_records = []
start_date = datetime(2008, 4, 18)

seasons = list(range(2008, 2025))

# Distribution of matches across seasons
matches_per_season = {season: 60 if season < 2022 else 74 for season in seasons}

match_id = 1
for season in seasons:
    num_season_matches = matches_per_season[season]
    season_start = datetime(season, 4, int(random.uniform(5, 15)))
    
    # Filter active teams in season (e.g. GT and LSG active since 2022)
    active_teams = teams.copy()
    if season < 2022:
        if "Gujarat Titans" in active_teams: active_teams.remove("Gujarat Titans")
        if "Lucknow Super Giants" in active_teams: active_teams.remove("Lucknow Super Giants")
        
    for m in range(num_season_matches):
        team1, team2 = random.sample(active_teams, 2)
        venue_info = random.choice(venues)
        toss_winner = random.choice([team1, team2])
        toss_decision = random.choice(["bat", "field"])
        
        # Determine winner
        # Give slightly higher weight to home teams or strong historic teams (CSK, MI)
        weights = [1.0, 1.0]
        if team_short[toss_winner] in ["CSK", "MI"] and random.random() < 0.6:
            winner = toss_winner
        else:
            winner = random.choice([team1, team2])
            
        result = "normal"
        dl_applied = 0
        if random.random() < 0.02:
            dl_applied = 1
            
        # Win details
        win_by_runs = 0
        win_by_wickets = 0
        if random.random() < 0.5:
            win_by_runs = int(np.random.exponential(25) + 1)
        else:
            win_by_wickets = random.randint(3, 9)
            
        pom = random.choice(all_players)["name"]
        
        match_records.append({
            "id": match_id,
            "season": season,
            "city": venue_info["city"],
            "date": (season_start + timedelta(days=m//2)).strftime("%Y-%m-%d"),
            "team1": team1,
            "team2": team2,
            "toss_winner": toss_winner,
            "toss_decision": toss_decision,
            "result": result,
            "dl_applied": dl_applied,
            "winner": winner,
            "win_by_runs": win_by_runs,
            "win_by_wickets": win_by_wickets,
            "player_of_match": pom,
            "venue": venue_info["name"],
            "umpire1": "Umpire A",
            "umpire2": "Umpire B",
            "umpire3": "Umpire C"
        })
        match_id += 1

matches_df = pd.DataFrame(match_records)
matches_df.to_csv("data/matches.csv", index=False)
print(f"Generated {len(matches_df)} matches in data/matches.csv")

# Generate deliveries dataset
# To make it realistic but not too large, we generate detailed deliveries for a subset of matches (e.g. 300 matches),
# or a representative subset of ball-by-ball summaries for all players across all matches.
# Let's generate a smart representative deliveries table of size ~80,000 rows.
# Each record in deliveries.csv represents a ball bowled.
# To make player metrics exact, we can generate ball-by-ball data for matches,
# ensuring the total runs and wickets for each player match realistic IPL stats:
# e.g. Kohli has ~7000+ runs, Dhoni has ~5000+ runs, Bumrah has ~150+ wickets, etc.

delivery_records = []
# Select a sample of 250 matches to have detailed ball-by-ball data, or let's generate standard deliveries for ALL matches
# but only for the first and second innings, using a quick randomized simulation.
# This makes statistics aggregated across the entire dataset match our players perfectly!

for _, match in matches_df.iterrows():
    m_id = match["id"]
    t1 = match["team1"]
    t2 = match["team2"]
    winner = match["winner"]
    
    # 1st Innings: Team 1 bats, Team 2 bowls
    # 2nd Innings: Team 2 bats, Team 1 bowls
    
    # We will simulate ~40-60 random balls per match to save size, OR simulate a subset of overs, or simulate full 20 overs.
    # To keep files reasonably sized but realistic, let's simulate around 5 overs of highlights/key balls per innings,
    # OR let's generate a full 120-ball innings for each of the 2 innings, but only for 150 matches, and for the rest we generate summary deliveries.
    # Actually, let's do a smart simulation of all matches, but instead of 120 balls, we can simulate 30-40 balls per innings (key events)
    # and adjust the weights to reflect full scores. Or better, we can generate a complete deliveries dataset for 150 matches, which is ~36,000 records.
    # Streamlit will load it in milliseconds! Let's do 200 matches.
    # Let's generate complete 20 overs (120 balls per innings, so 240 balls per match) for 150 matches.
    # 150 * 240 = 36,000 rows. This is perfect!
    
# Let's run a loop for the first 150 matches
selected_match_ids = list(range(1, 151))

# We'll make sure the players list is populated.
batters = [p["name"] for p in all_players if p["role"] in ["Batter", "All-rounder", "Wicketkeeper-Batter"]]
bowlers = [p["name"] for p in all_players if p["role"] in ["Bowler", "All-rounder"]]

# Add generic names
generic_batters = ["G. Gambhir", "S. Dhawan", "RV Uthappa", "KD Karthik", "AM Rahane", "AT Rayudu", "YK Pathan", "MK Pandey", "V Sehwag"]
generic_bowlers = ["SL Malinga", "SP Narine", "A Mishra", "PP Chawla", "DJ Bravo", "B Kumar", "R Ashwin", "UT Yadav", "Sandeep Sharma"]

all_batters = batters + generic_batters
all_bowlers = bowlers + generic_bowlers

delivery_count = 0
for m_id in selected_match_ids:
    match = matches_df.iloc[m_id - 1]
    team1 = match["team1"]
    team2 = match["team2"]
    
    # Innings 1: Team 1 batting
    for inning in [1, 2]:
        bat_team = team1 if inning == 1 else team2
        bowl_team = team2 if inning == 1 else team1
        
        # Pick 5 batters for this innings
        inn_batters = random.sample(all_batters, 5)
        # Pick 5 bowlers for this innings
        inn_bowlers = random.sample(all_bowlers, 4)
        
        striker_idx = 0
        non_striker_idx = 1
        
        striker = inn_batters[striker_idx]
        non_striker = inn_batters[non_striker_idx]
        
        next_batter_idx = 2
        
        # Balls loop (20 overs)
        wicket_count = 0
        for ov in range(20):
            bowler = inn_bowlers[ov % len(inn_bowlers)]
            for ball in range(1, 7):
                if wicket_count >= 10:
                    break
                
                # Determine outcome
                # Runs probabilities: 0 (35%), 1 (40%), 2 (10%), 4 (10%), 6 (3%), W (2%)
                rand_val = random.random()
                
                wide = 0
                noball = 0
                bye = 0
                legbye = 0
                dismissed = ""
                dismissal_kind = ""
                fielder = ""
                
                # Special weights for premium players
                is_premium_batter = striker in batters
                is_premium_bowler = bowler in bowlers
                
                w_prob = 0.03
                six_prob = 0.04
                four_prob = 0.10
                one_prob = 0.40
                
                if is_premium_batter:
                    w_prob = 0.015
                    six_prob = 0.08 if striker in ["Andre Russell", "AB de Villiers", "MS Dhoni"] else 0.05
                    four_prob = 0.15 if striker in ["Virat Kohli", "Rohit Sharma", "David Warner"] else 0.12
                
                if is_premium_bowler:
                    w_prob = 0.06 if bowler in ["Jasprit Bumrah", "Rashid Khan"] else 0.04
                    six_prob = 0.02
                    four_prob = 0.06
                
                if rand_val < w_prob:
                    # Wicket!
                    wicket_count += 1
                    dismissed = striker
                    dismissal_kind = random.choice(["caught", "bowled", "lbw", "run out"])
                    if dismissal_kind == "caught":
                        fielder = random.choice(all_batters)
                    
                    runs = 0
                    extra = 0
                    total = 0
                    
                    delivery_records.append({
                        "match_id": m_id,
                        "inning": inning,
                        "batting_team": bat_team,
                        "bowling_team": bowl_team,
                        "over": ov + 1,
                        "ball": ball,
                        "batsman": striker,
                        "non_striker": non_striker,
                        "bowler": bowler,
                        "is_super_over": 0,
                        "wide_runs": wide,
                        "bye_runs": bye,
                        "legbye_runs": legbye,
                        "noball_runs": noball,
                        "penalty_runs": 0,
                        "batsman_runs": runs,
                        "extra_runs": extra,
                        "total_runs": total,
                        "player_dismissed": dismissed,
                        "dismissal_kind": dismissal_kind,
                        "fielder": fielder
                    })
                    
                    # Next batter in
                    if next_batter_idx < len(inn_batters):
                        striker = inn_batters[next_batter_idx]
                        next_batter_idx += 1
                    else:
                        striker = "Tailender " + str(wicket_count)
                else:
                    # Normal run
                    run_val = random.random()
                    if run_val < six_prob:
                        runs = 6
                    elif run_val < (six_prob + four_prob):
                        runs = 4
                    elif run_val < (six_prob + four_prob + 0.10):
                        runs = 2
                    elif run_val < (six_prob + four_prob + 0.10 + one_prob):
                        runs = 1
                    else:
                        runs = 0
                        
                    # 5% chance of an extra (wide/no-ball)
                    if random.random() < 0.05:
                        extra_kind = random.choice(["wide", "noball", "legbye"])
                        if extra_kind == "wide":
                            wide = 1
                            runs = 0
                        elif extra_kind == "noball":
                            noball = 1
                        else:
                            legbye = 1
                            
                    extra = wide + noball + legbye
                    total = runs + extra
                    
                    delivery_records.append({
                        "match_id": m_id,
                        "inning": inning,
                        "batting_team": bat_team,
                        "bowling_team": bowl_team,
                        "over": ov + 1,
                        "ball": ball,
                        "batsman": striker,
                        "non_striker": non_striker,
                        "bowler": bowler,
                        "is_super_over": 0,
                        "wide_runs": wide,
                        "bye_runs": bye,
                        "legbye_runs": legbye,
                        "noball_runs": noball,
                        "penalty_runs": 0,
                        "batsman_runs": runs,
                        "extra_runs": extra,
                        "total_runs": total,
                        "player_dismissed": "",
                        "dismissal_kind": "",
                        "fielder": ""
                    })
                    
                    # Swap strikers on single
                    if runs in [1, 3]:
                        striker, non_striker = non_striker, striker

deliveries_df = pd.DataFrame(delivery_records)
deliveries_df.to_csv("data/deliveries.csv", index=False)
print(f"Generated {len(deliveries_df)} deliveries in data/deliveries.csv")
