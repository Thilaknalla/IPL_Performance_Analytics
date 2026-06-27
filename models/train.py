import os
import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from xgboost import XGBClassifier, XGBRegressor

# Ensure models directory exists
os.makedirs("models", exist_ok=True)

def train_models():
    print("Loading data...")
    matches_df = pd.read_csv("data/matches.csv")
    deliveries_df = pd.read_csv("data/deliveries.csv")
    
    # ------------------ ENCODINGS & MAPPINGS ------------------
    # Create maps to consistently encode text values
    all_teams = sorted(list(set(matches_df['team1'].unique()) | set(matches_df['team2'].unique())))
    teams_map = {team: i for i, team in enumerate(all_teams)}
    
    all_venues = sorted(matches_df['venue'].unique().tolist())
    venues_map = {venue: i for i, venue in enumerate(all_venues)}
    
    toss_decision_map = {"field": 0, "bat": 1}
    
    mappings = {
        "teams_map": teams_map,
        "venues_map": venues_map,
        "toss_decision_map": toss_decision_map
    }
    
    with open("models/mappings.pkl", "wb") as f:
        pickle.dump(mappings, f)
    print("Saved encodings mapping to models/mappings.pkl")
    
    # ------------------ MATCH WINNER PREDICTION MODEL ------------------
    print("Preparing match prediction dataset...")
    # Filter valid matches with winner
    match_data = matches_df[matches_df['winner'].notna() & (matches_df['result'] == 'normal')].copy()
    
    # Encode features
    match_data['team1_enc'] = match_data['team1'].map(teams_map)
    match_data['team2_enc'] = match_data['team2'].map(teams_map)
    match_data['venue_enc'] = match_data['venue'].map(venues_map)
    match_data['toss_winner_enc'] = match_data['toss_winner'].map(teams_map)
    match_data['toss_dec_enc'] = match_data['toss_decision'].map(toss_decision_map)
    
    # Target: 1 if winner is team1, 0 if winner is team2
    match_data['target'] = (match_data['winner'] == match_data['team1']).astype(int)
    
    X_match = match_data[['team1_enc', 'team2_enc', 'venue_enc', 'toss_winner_enc', 'toss_dec_enc']]
    y_match = match_data['target']
    
    X_train_m, X_test_m, y_train_m, y_test_m = train_test_split(X_match, y_match, test_size=0.2, random_state=42)
    
    print("Training Random Forest Match Winner Classifier...")
    rf_match = RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42)
    rf_match.fit(X_train_m, y_train_m)
    print(f"RF Match Accuracy: {rf_match.score(X_test_m, y_test_m):.2f}")
    
    print("Training XGBoost Match Winner Classifier...")
    xgb_match = XGBClassifier(n_estimators=100, max_depth=5, learning_rate=0.05, random_state=42)
    xgb_match.fit(X_train_m, y_train_m)
    print(f"XGB Match Accuracy: {xgb_match.score(X_test_m, y_test_m):.2f}")
    
    with open("models/match_rf.pkl", "wb") as f:
        pickle.dump(rf_match, f)
    with open("models/match_xgb.pkl", "wb") as f:
        pickle.dump(xgb_match, f)
        
    # ------------------ SCORE PREDICTION MODEL ------------------
    print("Preparing score prediction dataset...")
    # Add venue to deliveries by merging with matches
    del_merged = deliveries_df.merge(matches_df[['id', 'venue']], left_on='match_id', right_on='id')
    
    # Calculate cumulative features
    del_merged['is_wicket'] = del_merged['player_dismissed'].apply(lambda x: 1 if pd.notnull(x) and x != "" else 0)
    del_merged['cum_runs'] = del_merged.groupby(['match_id', 'inning'])['total_runs'].cumsum()
    del_merged['cum_wickets'] = del_merged.groupby(['match_id', 'inning'])['is_wicket'].cumsum()
    
    # Final score target
    final_scores = del_merged.groupby(['match_id', 'inning'])['total_runs'].sum().reset_index().rename(columns={'total_runs': 'final_score'})
    del_merged = del_merged.merge(final_scores, on=['match_id', 'inning'])
    
    # Sample at the end of each over (group by match, inning, over, take last delivery)
    score_samples = del_merged.groupby(['match_id', 'inning', 'over']).last().reset_index()
    
    # Filter between over 5 and 19 (when score prediction makes sense)
    score_samples = score_samples[(score_samples['over'] >= 5) & (score_samples['over'] <= 19)].copy()
    
    # Encode categorical features
    score_samples['batting_team_enc'] = score_samples['batting_team'].map(teams_map)
    score_samples['venue_enc'] = score_samples['venue'].map(venues_map)
    
    X_score = score_samples[['batting_team_enc', 'venue_enc', 'over', 'cum_runs', 'cum_wickets']]
    y_score = score_samples['final_score']
    
    X_train_s, X_test_s, y_train_s, y_test_s = train_test_split(X_score, y_score, test_size=0.2, random_state=42)
    
    print("Training Random Forest Score Regressor...")
    rf_score = RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
    rf_score.fit(X_train_s, y_train_s)
    # R2 Score
    print(f"RF Score R2: {rf_score.score(X_test_s, y_test_s):.2f}")
    
    print("Training XGBoost Score Regressor...")
    xgb_score = XGBRegressor(n_estimators=100, max_depth=6, learning_rate=0.05, random_state=42)
    xgb_score.fit(X_train_s, y_train_s)
    print(f"XGB Score R2: {xgb_score.score(X_test_s, y_test_s):.2f}")
    
    with open("models/score_rf.pkl", "wb") as f:
        pickle.dump(rf_score, f)
    with open("models/score_xgb.pkl", "wb") as f:
        pickle.dump(xgb_score, f)
        
    print("All models trained and saved to models/ directory!")

if __name__ == "__main__":
    train_models()
