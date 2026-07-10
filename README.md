# 🏏 IPL Performance Analytics 

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit Version](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B.svg)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Plotly-5.18%2B-3F4F75.svg)](https://plotly.com/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.3%2B-F7931E.svg)](https://scikit-learn.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-1.7%2B-1E88E5.svg)](https://xgboost.readthedocs.io/)

>  This project was developed as part of my internship at **Krify Software Solutions**, where I gained hands-on experience in building real-world applications.

A premium, high-performance sports analytics application built with **Streamlit**, **Python**, and **Machine Learning** (Scikit-Learn & XGBoost). This dashboard provides deep-dive sports intelligence from historical Indian Premier League (IPL) data, featuring custom glassmorphism styling, interactive Plotly visualizations, predictive models, and an AI-based fantasy team builder.

---

## 🌟 Key Features

*   **Premium Welcome Splash Screen:** Features custom keyframe animations, glowing gold overlays, and a dynamic progress loader.
*   **Core Dashboard Overview:** Displays high-level tournament statistics (total matches, runs, wickets, centuries, etc.) with glowing glass cards.
*   **Player Analytics:** In-depth interactive batting & bowling analytics, strike rate vs. average graphs, economy rate over time, and individual profile headers.
*   **Captain Analytics:** Leadership performance tracker analyzing match win rates, toss decisions, and historical captain impact.
*   **Head-to-Head (H2H) Explorer:** Dynamic comparisons between any two franchises, displaying win ratios, runs distributions, and margin of victories.
*   **Venue Analytics:** Stadium-specific insights covering average scores, pitch behavior, and toss impact (batting vs. fielding first success rate).
*   **MVP Hall of Fame:** High-performance algorithm determining tournament MVPs based on run contribution, strike rates, wickets, and dot ball percentages.
*   **Match Winner Prediction:** Machine learning classifier (Random Forest vs. XGBoost) estimating win probabilities based on teams, venue, and toss decisions.
*   **Innings Score Prediction:** Real-time regressor forecasting the final innings score based on overs completed, current score, and wickets lost.
*   **Dream XI Generator:** Custom selection optimizer generating the best fantasy 11 under roster restrictions and player analytics.
*   **Season Insights:** Historical progression trends from 2008 through 2024.

---

## 📁 Project Directory Structure

```text
IPL-Performance_Analytics/
├── app.py                      # Main Streamlit dashboard script (Core logic)
├── styles.py                   # Premium Custom CSS injector & glassmorphic layout
├── check_app.py                # Helper script to verify app.py AST syntax
├── requirements.txt            # Required python library dependencies
├── models/
│   ├── train.py                # ML Model training pipeline
│   ├── mappings.pkl            # Encodings for teams, venues, and toss outcomes
│   ├── match_rf.pkl            # Random Forest Classifier (Match outcomes)
│   ├── match_xgb.pkl           # XGBoost Classifier (Match outcomes)
│   ├── score_rf.pkl            # Random Forest Regressor (Score prediction)
│   └── score_xgb.pkl           # XGBoost Regressor (Score prediction)
├── data/
│   ├── matches.csv             # Cleaned historical IPL matches dataset
│   └── deliveries.csv          # Ball-by-ball IPL deliveries dataset
├── utils/
│   ├── generate_data.py        # Generates clean mock IPL datasets
│   ├── generate_assets.py      # Programmatic PIL graphics generator (logos, backgrounds)
│   └── animation.py            # Integration helpers for Lottie animations
└── assets/                     # UI visual assets
    ├── logo/                   # Main logo files
    ├── backgrounds/            # Custom backgrounds for glassmorphic themes
    └── players/                # Programmatically generated player avatars
```

---

## 🛠️ Installation & Setup

Follow these steps to run the IPL Performance Analytics Suite locally:

### 1. Prerequisites
Ensure you have **Python 3.10+** installed on your machine.

### 2. Clone the Repository
```bash
git clone https://github.com/Thilaknalla/IPL-Performance_Analytics.git
cd IPL-Performance_Analytics
```

### 3. Create a Virtual Environment
**Windows:**
```powershell
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Generate Datasets & Asset Library (Optional)
If the datasets or visual assets are missing, generate them using the helper scripts:
```bash
python utils/generate_data.py
python utils/generate_assets.py
```

### 6. Train Machine Learning Models
Train and serialize the Random Forest and XGBoost forecasting models:
```bash
python models/train.py
```

### 7. Launch the Dashboard
Run the Streamlit application:
```bash
streamlit run app.py
```

---

## 🧠 Machine Learning Overview

The application features dual ML modules to forecast match paths:

### 1. Match Winner Prediction
Predicts the winning probability between two teams given contextual game features.
*   **Algorithm Options:** Random Forest Classifier / XGBoost Classifier.
*   **Features Used:** `Team 1`, `Team 2`, `Venue`, `Toss Winner`, `Toss Decision`.

### 2. Live Score Prediction
Forecasts the final first-innings total during an active game (available from over 5 through 19).
*   **Algorithm Options:** Random Forest Regressor / XGBoost Regressor.
*   **Features Used:** `Batting Team`, `Venue`, `Current Over`, `Current Score`, `Wickets Down`.

---

## 🎨 Design Aesthetics & Tech Stack

This project is built to deliver a modern, premium web experience:
*   **Core UI:** Streamlit framework utilizing a highly customized layout logic.
*   **Styling (Vanilla CSS):** Implements **Outfit** Google Typography, custom glassmorphism panels, glowing borders (`box-shadow`), neon neon-accents, and background imagery blended dynamically based on the active tab page.
*   **Data Processing:** Pandas, NumPy, Scikit-learn, XGBoost.
*   **Visualizations:** Plotly Express and Graph Objects custom tailored with dark templates and curated high-contrast color palettes.

---

## 🔄 Flow of Execution

The dashboard executes in the following sequence when launched:

1. **Initialization:**
   * Streamlit configures the page layout, title, and initial session states (splash screen status, active page, and sidebar status).
   * Custom CSS styles (`styles.py`) are injected to apply the premium glassmorphic dark theme.

2. **Data & Resource Pre-loading (Cached):**
   * **Datasets:** `data/matches.csv` and `data/deliveries.csv` are loaded into memory and cached.
   * **Machine Learning Models:** Serialized encoders mapping files (`mappings.pkl`) and ML models (`match_rf.pkl`, `match_xgb.pkl`, `score_rf.pkl`, `score_xgb.pkl`) are cached using `st.cache_resource`.

3. **Welcome Splash Screen:**
   * The app checks `st.session_state.splash_done`. If `False`, it renders a styled splash overlay showing loader animations.
   * After a short sleep interval (0.8s), it sets `splash_done = True` and triggers `st.rerun()`.

4. **Sidebar Navigation & Routing:**
   * The navigation menu renders on the sidebar.
   * User interaction with any menu button updates `st.session_state.current_page` and triggers `st.rerun()`.

5. **Page Rendering (Conditional Execution):**
   * The app routes execution to the selected page module (e.g., Dashboard, Player Analytics, MVP Hall of Fame, Match Winner Prediction).
   * Interactive filters (such as player selectors, team dropdowns, over sliders) re-evaluate and filter the cached dataframes.
   * Plotly charts are dynamically generated and displayed under customized glass cards.
   * For prediction modules, user inputs are mapped using the loaded encoders, passed to the trained Random Forest/XGBoost models, and probabilities/regressions are rendered in real time.
