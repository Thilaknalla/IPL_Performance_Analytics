import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os
import pickle
import time
from html import escape
import streamlit.components.v1 as components
from styles import inject_custom_css, get_base64_image
from utils.animation import render_lottie

# Page config
st.set_page_config(
    page_title="IPL Performance Analytics - Dashboard",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Session state initialization
if "splash_done" not in st.session_state:
    st.session_state.splash_done = False
if "current_page" not in st.session_state:
    st.session_state.current_page = "Dashboard"
if "sidebar_open" not in st.session_state:
    st.session_state.sidebar_open = True

# Inject premium CSS
inject_custom_css(st.session_state.current_page, st.session_state.sidebar_open)

# Load datasets
@st.cache_data
def load_data():
    matches = pd.read_csv("data/matches.csv")
    deliveries = pd.read_csv("data/deliveries.csv")
    # Clean player names
    deliveries['batsman'] = deliveries['batsman'].str.strip()
    deliveries['bowler'] = deliveries['bowler'].str.strip()
    if 'player_dismissed' in deliveries.columns:
        deliveries['player_dismissed'] = deliveries['player_dismissed'].str.strip()
    return matches, deliveries

matches_df, deliveries_df = load_data()

# Load ML Models and mappings
@st.cache_resource
def load_ml_resources():
    try:
        with open("models/mappings.pkl", "rb") as f:
            mappings = pickle.load(f)
        with open("models/match_rf.pkl", "rb") as f:
            match_rf = pickle.load(f)
        with open("models/match_xgb.pkl", "rb") as f:
            match_xgb = pickle.load(f)
        with open("models/score_rf.pkl", "rb") as f:
            score_rf = pickle.load(f)
        with open("models/score_xgb.pkl", "rb") as f:
            score_xgb = pickle.load(f)
        return mappings, match_rf, match_xgb, score_rf, score_xgb
    except Exception as e:
        st.warning(f"ML models could not be loaded: {e}. Please ensure you ran the model training script.")
        return None, None, None, None, None

mappings, match_rf, match_xgb, score_rf, score_xgb = load_ml_resources()

# Helper for Player IDs in file system
def get_player_filename(player_name):
    clean_name = player_name.lower().replace(" ", "_").replace(".", "")
    return f"assets/players/{clean_name}.png"

# ==========================================
# 1. WELCOME SPLASH SCREEN
# ==========================================
if not st.session_state.splash_done:
    # Fullscreen animated splash container
    # Uses local trophy base64 if available, otherwise fallback emoji
    trophy_path = "assets/backgrounds/trophy.png"
    trophy_html = ""
    if os.path.exists(trophy_path):
        import base64
        with open(trophy_path, "rb") as f:
            t_b64 = base64.b64encode(f.read()).decode()
            trophy_html = f'<img src="data:image/png;base64,{t_b64}" style="width:280px; height:280px; margin-bottom: 20px; filter: drop-shadow(0 0 15px #eab308);">'
    else:
        trophy_html = '<div style="font-size:160px; margin-bottom:20px; filter: drop-shadow(0 0 15px #eab308);"></div>'

    st.markdown(f"""
    <div class="splash-overlay">
        <div class="splash-lights"></div>
        <div class="splash-ball"></div>
        <div class="splash-batsman"></div>
        <div class="splash-content">
            <div class="splash-card">
                {trophy_html}
                <h1 class="splash-title"> IPL Performance Analytics</h1>
                <p class="splash-subtitle">Forecast match outcomes, compare teams, and unlock deep IPL insights with a premium analytics experience.</p>
                <div class="splash-features">
                    <span>Predict</span>
                    <span>Compare</span>
                    <span>Explore</span>
                </div>
                <div class="splash-status">Loading...</div>
                <div class="loader-bar-container">
                    <div class="loader-bar-fill"></div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Splash timer & auto-redirect
    time.sleep(0.8)
    st.session_state.splash_done = True
    st.rerun()

# ==========================================
# 2. SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:
    # Load trophy logo for sidebar
    trophy_logo_path = "assets/backgrounds/trophy.png"
    trophy_logo_html = ""
    if os.path.exists(trophy_logo_path):
        import base64
        with open(trophy_logo_path, "rb") as f:
            trophy_b64 = base64.b64encode(f.read()).decode()
            trophy_logo_html = f'<img src="data:image/png;base64,{trophy_b64}" style="width:50px; height:50px; object-fit:contain;">'
    else:
        trophy_logo_html = '<div style="font-size:24px;">🏆</div>'
    
    st.markdown(f"""
    <div class="sidebar-brand">
        <div class="sidebar-brand-icon">{trophy_logo_html}</div>
        <div>
            <div class="sidebar-title">IPL Performance Analytics</div>
            <div class="sidebar-subtitle">Sports Intelligence Suite</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # IPL Logo at top of sidebar
    logo_path = "assets/logo/ipl_logo.png"
    logo_html = ""
    if os.path.exists(logo_path):
        logo_b64 = get_base64_image(logo_path)
        if logo_b64:
            logo_html = f"""
            <div style="text-align: center; margin-bottom: 20px;">
                <img src="data:image/png;base64,{logo_b64}" style="max-width: 80%; border-radius: 12px; border: 1px solid rgba(255,255,255,0.1); box-shadow: 0 4px 15px rgba(0,0,0,0.3);">
            </div>
            """
    else:
        logo_html = """
        <div style="text-align: center; margin-bottom: 20px; font-size: 48px; color: var(--gold);">
            🏏
        </div>
        """
    st.markdown(logo_html, unsafe_allow_html=True)


    # List of pages with icons
    PAGES = {
        "Dashboard": "",
        "Player Analytics": "",
        "Captain Analytics": "",
        "Team Analytics": "",
        "Head-to-Head Explorer": "",
        "Venue Analytics": "",
        "MVP Hall of Fame": "",
        "Match Winner Prediction": "",
        "Score Prediction": "",
        "Dream XI Generator": "",
        "Season Insights": "",
        "About": ""
    }

    st.markdown("<div class='sidebar-nav-label'>Navigation</div>", unsafe_allow_html=True)

    # Sidebar Routing Buttons
    for page_name, page_icon in PAGES.items():
        is_active = (st.session_state.current_page == page_name)
        if st.session_state.sidebar_open:
            btn_label = f"{page_icon}  {page_name}"
        else:
            btn_label = f"{page_icon}"
            
        if st.button(
            btn_label,
            key=f"nav_{page_name.lower().replace(' ', '_')}",
            type="primary" if is_active else "secondary",
            use_container_width=True,
        ):
            st.session_state.current_page = page_name
            st.rerun()

# ==========================================
# 3. SIDEBAR TOGGLE (hamburger menu on desktop & mobile)
components.html("""
<script>
(function() {
  var pDoc;
  try { pDoc = window.parent.document; } catch(e) { pDoc = window.document; }
  if (!pDoc || pDoc === window.document) pDoc = window.document;

  // Cleanup stale elements from previous renders
  ['ipl-sidebar-toggle', 'ipl-mob-overlay', 'ipl-toggle-style'].forEach(function(id) {
    var el = pDoc.getElementById(id); if (el) el.remove();
  });

  var MOBILE_BP = 768;
  var EASE = '0.3s cubic-bezier(0.4, 0, 0.2, 1)';
  
  function isMobile() {
    return pDoc.documentElement.clientWidth <= MOBILE_BP;
  }

  // Initial state logic: open on desktop, closed on mobile by default
  var isOpen = !isMobile();

  // Create & Inject CSS Style
  var css = pDoc.createElement('style');
  css.id = 'ipl-toggle-style';
  css.textContent = `
    #ipl-sidebar-toggle {
      position: fixed;
      top: 19px;
      left: 20px;
      z-index: 100000;
      width: 44px;
      height: 44px;
      border-radius: 50%;
      background: rgba(15, 20, 30, 0.85);
      border: 1px solid rgba(255, 255, 255, 0.15);
      box-shadow: 0 4px 15px rgba(0,0,0,0.3);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      user-select: none;
      transition: left 0.3s cubic-bezier(0.4, 0, 0.2, 1), background 0.2s, border-color 0.2s;
    }
    #ipl-sidebar-toggle:hover {
      background: rgba(233, 69, 96, 0.25);
      border-color: rgba(233, 69, 96, 0.5);
    }
    #ipl-sidebar-toggle .hb {
      display: flex;
      flex-direction: column;
      gap: 4px;
      align-items: center;
      pointer-events: none;
    }
    #ipl-sidebar-toggle .hb span {
      display: block;
      width: 18px;
      height: 2px;
      background: #f8fafc;
      border-radius: 2px;
      transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1), opacity 0.2s;
      transform-origin: center;
    }
    #ipl-sidebar-toggle.open .hb span:nth-child(1) {
      transform: translateY(6px) rotate(45deg);
    }
    #ipl-sidebar-toggle.open .hb span:nth-child(2) {
      opacity: 0;
    }
    #ipl-sidebar-toggle.open .hb span:nth-child(3) {
      transform: translateY(-6px) rotate(-45deg);
    }

    #ipl-mob-overlay {
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.62);
      backdrop-filter: blur(4px);
      -webkit-backdrop-filter: blur(4px);
      z-index: 99997;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.3s ease;
    }
    #ipl-mob-overlay.active {
      opacity: 1;
      pointer-events: auto;
    }
  `;
  pDoc.head.appendChild(css);

  // Create Toggle Button (Hamburger)
  var btn = pDoc.createElement('div');
  btn.id = 'ipl-sidebar-toggle';
  btn.title = 'Toggle Navigation';
  btn.innerHTML = '<div class="hb"><span></span><span></span><span></span></div>';
  pDoc.body.appendChild(btn);

  // Create Backdrop Overlay (for mobile drawer)
  var overlay = pDoc.createElement('div');
  overlay.id = 'ipl-mob-overlay';
  pDoc.body.appendChild(overlay);

  // Apply open/closed layout state
  function applyState(open, skipAnim) {
    isOpen = open;
    var isMob = isMobile();
    var w = open ? '300px' : '0px';
    var sb = pDoc.querySelector('[data-testid="stSidebar"]');

    if (sb) {
      if (isMob) {
        // Mobile drawer overlay style
        var tr = skipAnim ? 'none' : 'transform 0.3s cubic-bezier(0.4, 0, 0.2, 1)';
        sb.style.setProperty('transition', tr, 'important');
        sb.style.setProperty('position', 'fixed', 'important');
        sb.style.setProperty('top', '0', 'important');
        sb.style.setProperty('bottom', '0', 'important');
        sb.style.setProperty('left', '0', 'important');
        sb.style.setProperty('width', '300px', 'important');
        sb.style.setProperty('min-width', '300px', 'important');
        sb.style.setProperty('max-width', '300px', 'important');
        sb.style.setProperty('height', '100vh', 'important');
        sb.style.setProperty('z-index', '99998', 'important');
        sb.style.setProperty('box-shadow', '24px 0 60px rgba(0,0,0,0.55)', 'important');
        
        if (open) {
          sb.style.setProperty('transform', 'translateX(0)', 'important');
          sb.style.removeProperty('overflow');
        } else {
          sb.style.setProperty('transform', 'translateX(-100%)', 'important');
          sb.style.setProperty('overflow', 'hidden', 'important');
        }
      } else {
        // Desktop sliding column style
        var tr = skipAnim ? 'none' : 'width 0.3s cubic-bezier(0.4, 0, 0.2, 1), min-width 0.3s cubic-bezier(0.4, 0, 0.2, 1), max-width 0.3s cubic-bezier(0.4, 0, 0.2, 1)';
        sb.style.setProperty('transition', tr, 'important');
        sb.style.setProperty('position', 'fixed', 'important');
        sb.style.setProperty('top', '0', 'important');
        sb.style.setProperty('left', '0', 'important');
        sb.style.setProperty('height', '100vh', 'important');
        sb.style.setProperty('z-index', '999', 'important');
        sb.style.setProperty('width', w, 'important');
        sb.style.setProperty('min-width', w, 'important');
        sb.style.setProperty('max-width', w, 'important');
        sb.style.setProperty('transform', 'translateX(0)', 'important');
        
        if (open) {
          sb.style.removeProperty('overflow');
        } else {
          sb.style.setProperty('overflow', 'hidden', 'important');
        }
      }
      sb.setAttribute('aria-expanded', open ? 'true' : 'false');
    }

    // Sync CSS variable for main page margin and topbar position (always 0px on mobile to prevent shifts)
    pDoc.documentElement.style.setProperty('--sidebar-width', isMob ? '0px' : w);

    // Sync mobile overlay
    if (isMob && open) {
      overlay.classList.add('active');
      pDoc.body.style.overflow = 'hidden';
    } else {
      overlay.classList.remove('active');
      pDoc.body.style.overflow = '';
    }

    // Sync Hamburger animation and button left position
    btn.classList.toggle('open', open);
    btn.style.left = open ? '320px' : '20px';
  }

  // Initial setup: read actual window sizing and snap layout
  function init() {
    var sb = pDoc.querySelector('[data-testid="stSidebar"]');
    if (!sb) { setTimeout(init, 80); return; }
    isOpen = !isMobile();
    applyState(isOpen, true);
  }
  init();

  // Click listener for hamburger
  btn.addEventListener('click', function(e) {
    e.stopPropagation();
    e.preventDefault();
    applyState(!isOpen, false);
  });

  // Click on background overlay closes mobile sidebar
  overlay.addEventListener('click', function() {
    applyState(false, false);
  });

  // Swipe-down or swipe-left on sidebar drawer closes it on mobile
  var touchStartX = 0;
  pDoc.addEventListener('touchstart', function(e) {
    touchStartX = e.touches[0].clientX;
  }, { passive: true });
  pDoc.addEventListener('touchend', function(e) {
    if (!isOpen || !isMobile()) return;
    var dx = touchStartX - e.changedTouches[0].clientX;
    if (dx > 70) { applyState(false, false); } // Swiped left
  }, { passive: true });

  // Handle window resizing crossing the mobile threshold
  var wasMobile = isMobile();
  window.addEventListener('resize', function() {
    var currentMobile = isMobile();
    if (currentMobile !== wasMobile) {
      wasMobile = currentMobile;
      isOpen = !currentMobile;
      applyState(isOpen, true);
    }
  });

  // MutationObserver to maintain DOM persistence across Streamlit reruns
  var lastSb = null;
  var obs = new MutationObserver(function() {
    if (!pDoc.getElementById('ipl-sidebar-toggle')) pDoc.body.appendChild(btn);
    if (!pDoc.getElementById('ipl-mob-overlay')) pDoc.body.appendChild(overlay);
    
    var sb = pDoc.querySelector('[data-testid="stSidebar"]');
    if (sb && sb !== lastSb) {
      lastSb = sb;
      setTimeout(function() { applyState(isOpen, true); }, 60);
    }
  });
  obs.observe(pDoc.body, { childList: true });

})();
</script>
""", height=0, scrolling=False)



# ==========================================
# 4. FIXED TOPBAR (pill — matches screenshot)
# ==========================================
st.markdown("""
<div class="ipl-topbar-wrap">
  <div class="ipl-topbar-pill">
    IPL &ndash; INDIAN PREMIER LEAGUE
  </div>
</div>
<div class="ipl-topbar-spacer"></div>
""", unsafe_allow_html=True)

# ==========================================
# 5. PAGE CONTENT RENDERERS
# ==========================================

# Current Page Router
page = st.session_state.current_page

# ------------------ DASHBOARD OVERVIEW ------------------
if page == "Dashboard":
  #  st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("IPL Analytics Dashboard")
    st.markdown("<p style='color:#94a3b8;'>Comprehensive metrics and season progression charts from IPL history.</p>", unsafe_allow_html=True)
    
    # Compute stats for KPI counters
    total_matches = len(matches_df)
    total_players = len(set(deliveries_df['batsman'].unique()) | set(deliveries_df['bowler'].unique()))
    total_runs = deliveries_df['batsman_runs'].sum()
    
    # Wickets calculation
    wickets_df = deliveries_df[deliveries_df['player_dismissed'].notna() & (deliveries_df['player_dismissed'] != "")]
    total_wickets = len(wickets_df)
    
    # Fours & Sixes
    total_fours = len(deliveries_df[deliveries_df['batsman_runs'] == 4])
    total_sixes = len(deliveries_df[deliveries_df['batsman_runs'] == 6])
    total_venues = matches_df['venue'].nunique()
    total_seasons = matches_df['season'].nunique()
    
    # KPI Grid Container
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-card">
            <div class="kpi-value">{total_matches}</div>
            <div class="kpi-label">Total Matches</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-value">{total_players}</div>
            <div class="kpi-label">Active Players</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-value">{total_runs:,}</div>
            <div class="kpi-label">Total Runs</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-value">{total_wickets:,}</div>
            <div class="kpi-label">Total Wickets</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-value">{total_sixes:,}</div>
            <div class="kpi-label">Total Sixes</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-value">{total_fours:,}</div>
            <div class="kpi-label">Total Fours</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-value">{total_venues}</div>
            <div class="kpi-label">Venues</div>
        </div>
        <div class="kpi-card">
            <div class="kpi-value">{total_seasons}</div>
            <div class="kpi-label">Seasons</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Dashboard Visualizations
    col1, col2 = st.columns(2)
    
    with col1:
        # Runs by Season
        season_runs = deliveries_df.merge(matches_df[['id', 'season']], left_on='match_id', right_on='id')
        season_runs_grp = season_runs.groupby('season')['batsman_runs'].sum().reset_index()
        fig_runs = px.line(
            season_runs_grp, x='season', y='batsman_runs',
            title='Runs Scored by Season',
            labels={'batsman_runs': 'Total Runs', 'season': 'Season'},
            markers=True
        )
        fig_runs.update_traces(line_color='#6366f1', line_width=3, marker=dict(size=8, color='#38bdf8'))
        fig_runs.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=50, b=20),
            font=dict(family='Outfit', color='#f8fafc'),
            hovermode='x unified'
        )
        st.plotly_chart(fig_runs, use_container_width=True, config={'displayModeBar': False})
        
        # Toss Impact (Toss Decision vs Outcome)
        toss_wins = matches_df[matches_df['toss_winner'] == matches_df['winner']]
        toss_loss = matches_df[matches_df['toss_winner'] != matches_df['winner']]
        
        toss_impact_df = pd.DataFrame({
            'Status': ['Won Match', 'Lost Match'],
            'Count': [len(toss_wins), len(toss_loss)]
        })
        fig_toss = px.pie(
            toss_impact_df, values='Count', names='Status',
            title='Toss Impact on Match Outcome (Toss Winner)',
            color_discrete_sequence=['#6366f1', '#475569']
        )
        fig_toss.update_traces(textposition='inside', textinfo='percent+label')
        fig_toss.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=50, b=20),
            font=dict(family='Outfit', color='#f8fafc')
        )
        st.plotly_chart(fig_toss, use_container_width=True, config={'displayModeBar': False})
        
    with col2:
        # Wickets by Season
        season_wickets = season_runs[season_runs['player_dismissed'].notna() & (season_runs['player_dismissed'] != "")]
        season_wickets_grp = season_wickets.groupby('season')['player_dismissed'].count().reset_index().rename(columns={'player_dismissed': 'wickets'})
        fig_wicks = px.line(
            season_wickets_grp, x='season', y='wickets',
            title='Wickets Taken by Season',
            labels={'wickets': 'Total Wickets', 'season': 'Season'},
            markers=True
        )
        fig_wicks.update_traces(line_color='#ef4444', line_width=3, marker=dict(size=8, color='#fca5a5'))
        fig_wicks.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=50, b=20),
            font=dict(family='Outfit', color='#f8fafc'),
            hovermode='x unified'
        )
        st.plotly_chart(fig_wicks, use_container_width=True, config={'displayModeBar': False})
        
        # Team Wins Leaderboard
        team_wins = matches_df['winner'].value_counts().reset_index()
        team_wins.columns = ['Team', 'Wins']
        fig_wins = px.bar(
            team_wins, x='Wins', y='Team',
            title='All-Time Team Win Standings',
            orientation='h',
            color='Wins',
            color_continuous_scale=px.colors.sequential.Plasma
        )
        fig_wins.update_layout(
            template='plotly_dark',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=50, b=20),
            font=dict(family='Outfit', color='#f8fafc'),
            yaxis={'categoryorder':'total ascending'}
        )
        st.plotly_chart(fig_wins, use_container_width=True, config={'displayModeBar': False})

    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ PLAYER ANALYTICS ------------------
elif page == "Player Analytics":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("Player Analytics")
    st.markdown("<p style='color:#94a3b8;'>Search individual cricketer stats, seasonal trajectories, and view their dynamic IPL sports card.</p>", unsafe_allow_html=True)
    
    # Combined players list
    all_batters = sorted(deliveries_df['batsman'].dropna().unique().tolist())
    
    selected_player = st.selectbox("Select or Search Player:", all_batters, index=all_batters.index("Virat Kohli") if "Virat Kohli" in all_batters else 0)
    
    if selected_player:
        # Determine team & role of player from deliveries
        p_matches_del = deliveries_df[(deliveries_df['batsman'] == selected_player) | (deliveries_df['bowler'] == selected_player)]
        p_batsman_del = deliveries_df[deliveries_df['batsman'] == selected_player]
        p_bowler_del = deliveries_df[deliveries_df['bowler'] == selected_player]
        
        # Find team
        player_team = "Neutral"
        if len(p_batsman_del) > 0:
            player_team = p_batsman_del.iloc[-1]['batting_team']
        elif len(p_bowler_del) > 0:
            player_team = p_bowler_del.iloc[-1]['bowling_team']
            
        # Classify Role
        runs_sc = p_batsman_del['batsman_runs'].sum()
        wicks_tk = len(p_bowler_del[p_bowler_del['player_dismissed'].notna() & (p_bowler_del['player_dismissed'] != "")])
        
        role = "All-rounder"
        if runs_sc > 500 and wicks_tk < 10:
            role = "Batter"
        elif wicks_tk > 30 and runs_sc < 100:
            role = "Bowler"
        elif selected_player in ["MS Dhoni", "KL Rahul", "Rishabh Pant", "Sanju Samson", "Jos Buttler", "Nicholas Pooran", "Heinrich Klaasen"]:
            role = "Wicketkeeper-Batter"
            
        country = "India"
        if selected_player in ["AB de Villiers", "Heinrich Klaasen"]:
            country = "South Africa"
        elif selected_player in ["David Warner", "Travis Head", "Pat Cummins"]:
            country = "Australia"
        elif selected_player in ["Andre Russell", "Sunil Narine", "Nicholas Pooran"]:
            country = "West Indies"
        elif selected_player in ["Rashid Khan"]:
            country = "Afghanistan"
        elif selected_player in ["Jos Buttler"]:
            country = "England"
            
        # Create visual layouts
        col1, col2 = st.columns([1, 2])
        
        with col1:
            # Display Player Card Image
            image_path = get_player_filename(selected_player)
            if os.path.exists(image_path):
                # Custom container for the card with glowing shadow
                p_b64 = get_base64_image(image_path)
                st.markdown(f"""
                <div style="display: flex; justify-content: center; margin-bottom: 20px; padding: 10px;">
                    <div style="transition: all 0.3s ease; text-align: center;">
                        <img src="data:image/png;base64,{p_b64}" style="width:320px; height:360px; object-fit:cover; border-radius:22px; border:3px solid #eab308; box-shadow:0 10px 35px rgba(234, 179, 8, 0.4); transition: transform 0.4s ease;" class="player-card-hover-zoom">
                    </div>
                </div>
                <style>
                    .player-card-hover-zoom:hover {{
                        transform: scale(1.05) rotate(1deg);
                        box-shadow: 0 20px 45px rgba(234, 179, 8, 0.6) !important;
                    }}
                </style>
                """, unsafe_allow_html=True)
            else:
                # FIFA card HTML fallback
                initials = "".join([p[0] for p in selected_player.split() if p[0].isupper()])[:3]
                st.markdown(f"""
                <div class="sports-card">
                    <div class="sports-card-header">{role}</div>
                    <div class="sports-card-image-container">
                        <span style="font-size: 48px; font-weight: 800; color: #94a3b8;">{initials}</span>
                    </div>
                    <div>
                        <div class="sports-card-name">{selected_player}</div>
                        <div style="text-align:center;"><span class="sports-card-badge">{player_team}</span></div>
                    </div>
                    <div class="sports-card-stats">
                        <div class="sports-card-stat">
                            <div class="sports-card-stat-val">{runs_sc}</div>
                            <div class="sports-card-stat-lbl">Runs</div>
                        </div>
                        <div class="sports-card-stat">
                            <div class="sports-card-stat-val">{wicks_tk}</div>
                            <div class="sports-card-stat-lbl">Wkts</div>
                        </div>
                        <div class="sports-card-stat">
                            <div class="sports-card-stat-val">{country[:3].upper()}</div>
                            <div class="sports-card-stat-lbl">NAT</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
        with col2:
            # Display stats
            st.subheader(f"{selected_player} Career Stats")
            
            # Batting stats calculations
            balls_faced = len(p_batsman_del[p_batsman_del['wide_runs'] == 0])
            outs = len(deliveries_df[deliveries_df['player_dismissed'] == selected_player])
            avg = runs_sc / outs if outs > 0 else runs_sc
            sr = (runs_sc / balls_faced * 100) if balls_faced > 0 else 0.0
            
            # Matches count
            player_matches = p_matches_del['match_id'].nunique()
            
            # Fours / Sixes
            sixes = len(p_batsman_del[p_batsman_del['batsman_runs'] == 6])
            fours = len(p_batsman_del[p_batsman_del['batsman_runs'] == 4])
            
            # 50s & 100s
            match_scores = p_batsman_del.groupby('match_id')['batsman_runs'].sum()
            fifties = len(match_scores[(match_scores >= 50) & (match_scores < 100)])
            hundreds = len(match_scores[match_scores >= 100])
            
            # Display metrics columns
            m_col1, m_col2, m_col3, m_col4 = st.columns(4)
            m_col1.metric("Matches", player_matches)
            m_col2.metric("Runs", runs_sc)
            m_col3.metric("Batting Avg", f"{avg:.2f}")
            m_col4.metric("Strike Rate", f"{sr:.2f}")
            
            m_col5, m_col6, m_col7, m_col8 = st.columns(4)
            m_col5.metric("50s", fifties)
            m_col6.metric("100s", hundreds)
            m_col7.metric("Sixes", sixes)
            m_col8.metric("Fours", fours)
            
            # FIFA rating generator
            st.markdown("<br><h4 style='color:#eab308;'>⚽ Rating Profile</h4>", unsafe_allow_html=True)
            
            # Formulas
            bat_rating = min(99, max(40, int(sr * 0.4 + avg * 0.8)))
            cons_rating = min(99, max(40, int(avg * 1.8 + 20)))
            fld_rating = 82 if role == "Wicketkeeper-Batter" else (78 if role == "All-rounder" else 72)
            press_rating = min(99, max(40, int((sixes + fours) / max(1, player_matches) * 25 + 50)))
            
            r_col1, r_col2 = st.columns(2)
            r_col1.markdown(f"**Batting Power:** {bat_rating} / 99")
            r_col1.progress(bat_rating / 99.0)
            
            r_col1.markdown(f"**Consistency Index:** {cons_rating} / 99")
            r_col1.progress(cons_rating / 99.0)
            
            r_col2.markdown(f"**Fielding & Agility:** {fld_rating} / 99")
            r_col2.progress(fld_rating / 99.0)
            
            r_col2.markdown(f"**Clutch / Pressure Rating:** {press_rating} / 99")
            r_col2.progress(press_rating / 99.0)
            
        # Detailed Season & Performance Charts
        st.markdown("<br><h3>Visualized Insights</h3>", unsafe_allow_html=True)
        ch_col1, ch_col2 = st.columns(2)
        
        with ch_col1:
            # Runs by Season
            p_season = p_batsman_del.merge(matches_df[['id', 'season', 'venue']], left_on='match_id', right_on='id')
            p_season_grp = p_season.groupby('season')['batsman_runs'].sum().reset_index()
            fig_p_season = px.bar(p_season_grp, x='season', y='batsman_runs', title='📅 Runs Scored by Season', color='batsman_runs', color_continuous_scale='Mint')
            fig_p_season.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_p_season, width='stretch')
            
            # Runs by Venue
            p_venue_grp = p_season.groupby('venue')['batsman_runs'].sum().reset_index().sort_values('batsman_runs', ascending=False).head(8)
            fig_p_venue = px.bar(p_venue_grp, x='batsman_runs', y='venue', title='Preferred Grounds (Runs by Venue)', orientation='h', color='batsman_runs', color_continuous_scale='Sunset')
            fig_p_venue.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_p_venue, width='stretch')
            
        with ch_col2:
            # Runs vs Opposition Teams
            p_team_grp = p_season.groupby('bowling_team')['batsman_runs'].sum().reset_index().sort_values('batsman_runs', ascending=False)
            fig_p_team = px.pie(p_team_grp, values='batsman_runs', names='bowling_team', title='Runs Breakdown against Opposition', hole=0.4, color_discrete_sequence=px.colors.qualitative.Pastel)
            fig_p_team.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_p_team, width='stretch')
            
            # Trend trajectory (cumulative match scores)
            p_match_trend = p_batsman_del.groupby('match_id')['batsman_runs'].sum().reset_index()
            p_match_trend['cumulative_runs'] = p_match_trend['batsman_runs'].cumsum()
            fig_p_trend = px.line(p_match_trend, x='match_id', y='cumulative_runs', title='Career Cumulative Runs Growth', labels={'cumulative_runs': 'Cumulative Runs', 'match_id': 'Match Sequence'})
            fig_p_trend.update_traces(line_color='#eab308', line_width=3)
            fig_p_trend.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_p_trend, width='stretch')

    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ CAPTAIN ANALYTICS ------------------
elif page == "Captain Analytics":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("Captain Analytics & Leaderboard")
    st.markdown("<p style='color:#94a3b8;'>Analyze the records, runs, and winning ratios of IPL's elite team captains.</p>", unsafe_allow_html=True)
    
    # Static listing of captains
    captains_teams = {
        "MS Dhoni": "Chennai Super Kings",
        "Rohit Sharma": "Mumbai Indians",
        "Virat Kohli": "Royal Challengers Bengaluru",
        "Gautam Gambhir": "Kolkata Knight Riders",
        "David Warner": "Sunrisers Hyderabad",
        "Sanju Samson": "Rajasthan Royals",
        "KL Rahul": "Lucknow Super Giants",
        "Hardik Pandya": "Gujarat Titans",
        "Pat Cummins": "Sunrisers Hyderabad",
        "Rishabh Pant": "Delhi Capitals"
    }
    
    # Calculate stats
    captain_records = []
    for cap, team in captains_teams.items():
        cap_matches = matches_df[(matches_df['team1'] == team) | (matches_df['team2'] == team)]
        wins = len(cap_matches[cap_matches['winner'] == team])
        losses = len(cap_matches[cap_matches['winner'] != team])
        tot_matches = len(cap_matches)
        win_pct = (wins / tot_matches * 100) if tot_matches > 0 else 0.0
        cap_runs = deliveries_df[deliveries_df['batsman'] == cap]['batsman_runs'].sum()
        
        captain_records.append({
            "Captain": cap,
            "Team": team,
            "Matches": tot_matches,
            "Wins": wins,
            "Losses": losses,
            "Win %": win_pct,
            "Runs": cap_runs
        })
        
    captain_df = pd.DataFrame(captain_records).sort_values("Wins", ascending=False)
    
    sel_captain = st.selectbox("Select Captain to Inspect:", captain_df['Captain'].tolist())
    
    if sel_captain:
        cap_info = captain_df[captain_df['Captain'] == sel_captain].iloc[0]
        
        col1, col2 = st.columns([1, 2])
        with col1:
            image_path = get_player_filename(sel_captain)
            if os.path.exists(image_path):
                c_b64 = get_base64_image(image_path)
                st.markdown(f"""
                <div style="display: flex; justify-content: center; margin-bottom: 20px; padding: 10px;">
                    <div style="transition: all 0.3s ease; text-align: center;">
                        <img src="data:image/png;base64,{c_b64}" style="width:280px; border-radius:18px; border:3px solid #38bdf8; box-shadow:0 10px 35px rgba(56, 189, 248, 0.4); transition: transform 0.4s ease;" class="captain-card-hover-zoom">
                    </div>
                </div>
                <style>
                    .captain-card-hover-zoom:hover {{
                        transform: scale(1.05) rotate(-1deg);
                        box-shadow: 0 20px 45px rgba(56, 189, 248, 0.6) !important;
                    }}
                </style>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="sports-card" style="border-color: #38bdf8; box-shadow: 0 10px 30px rgba(56, 189, 248, 0.2);">
                    <div class="sports-card-header" style="color:#38bdf8;">Leader</div>
                    <div class="sports-card-image-container" style="border-color:#38bdf8;">
                        <span style="font-size: 56px;"></span>
                    </div>
                    <div>
                        <div class="sports-card-name">{sel_captain}</div>
                        <div style="text-align:center;"><span class="sports-card-badge" style="border-color:#38bdf8; color:#38bdf8;">{cap_info['Team']}</span></div>
                    </div>
                    <div class="sports-card-stats">
                        <div class="sports-card-stat">
                            <div class="sports-card-stat-val">{cap_info['Wins']}</div>
                            <div class="sports-card-stat-lbl">Wins</div>
                        </div>
                        <div class="sports-card-stat">
                            <div class="sports-card-stat-val">{cap_info['Win %']:.1f}%</div>
                            <div class="sports-card-stat-lbl">Win Ratio</div>
                        </div>
                        <div class="sports-card-stat">
                            <div class="sports-card-stat-val">{cap_info['Runs']}</div>
                            <div class="sports-card-stat-lbl">Runs</div>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
        with col2:
            st.subheader(f"Captain Profile: {sel_captain}")
            
            c_col1, c_col2, c_col3 = st.columns(3)
            c_col1.metric("Matches led", cap_info["Matches"])
            c_col2.metric("Wins", cap_info["Wins"])
            c_col3.metric("Win Percentage", f"{cap_info['Win %']:.1f}%")
            
            st.markdown("<br>", unsafe_allow_html=True)
            # Wins vs Losses pie chart
            fig_cap_wl = px.pie(
                values=[cap_info['Wins'], cap_info['Losses']],
                names=['Wins', 'Losses'],
                title=f'Win/Loss breakdown for {sel_captain}',
                color_discrete_sequence=['#10b981', '#ef4444']
            )
            fig_cap_wl.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_cap_wl, width='stretch')
            
    st.markdown("<br><h3>Leaderboard: All-Time Captain Standings</h3>", unsafe_allow_html=True)
    st.dataframe(
        captain_df.style.format({"Win %": "{:.2f}%", "Runs": "{:,}"}),
        width='stretch'
    )
    
    fig_lead = px.bar(
        captain_df, x='Wins', y='Captain',
        color='Win %', text='Wins',
        title='Wins as Captain with Success Rate Mapping',
        color_continuous_scale='Viridis',
        orientation='h'
    )
    fig_lead.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', yaxis={'categoryorder':'total ascending'})
    st.plotly_chart(fig_lead, width='stretch')
    
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ TEAM ANALYTICS ------------------
elif page == "Team Analytics":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("Team Analytics Suite")
    st.markdown("<p style='color:#94a3b8;'>Analyze team success metrics, historical performance ranges, and run-scoring patterns.</p>", unsafe_allow_html=True)
    
    all_teams = sorted(matches_df['team1'].unique().tolist())
    selected_team = st.selectbox("Select Team:", all_teams)
    
    if selected_team:
        team_matches = matches_df[(matches_df['team1'] == selected_team) | (matches_df['team2'] == selected_team)]
        wins = len(team_matches[team_matches['winner'] == selected_team])
        losses = len(team_matches[team_matches['winner'] != selected_team])
        total_m = len(team_matches)
        win_rate = (wins / total_m * 100) if total_m > 0 else 0.0
        
        t_bat1 = deliveries_df[deliveries_df['batting_team'] == selected_team]
        match_innings_scores = t_bat1.groupby(['match_id', 'inning'])['total_runs'].sum().reset_index()
        
        highest_score = match_innings_scores['total_runs'].max() if len(match_innings_scores) > 0 else 0
        lowest_score = match_innings_scores['total_runs'].min() if len(match_innings_scores) > 0 else 0
        
        team_colors = {
            "Chennai Super Kings": "#FFD800",
            "Mumbai Indians": "#004BA0",
            "Royal Challengers Bengaluru": "#E03535",
            "Kolkata Knight Riders": "#3A225D",
            "Sunrisers Hyderabad": "#FF5B0A",
            "Rajasthan Royals": "#EA2D79",
            "Delhi Capitals": "#0A50A1",
            "Punjab Kings": "#D71920",
            "Gujarat Titans": "#0B1B3D",
            "Lucknow Super Giants": "#0C8C80"
        }
        accent_color = team_colors.get(selected_team, "#6366f1")
        
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, {accent_color} 0%, #0f172a 100%); padding: 30px; border-radius: 16px; border: 1px solid rgba(255,255,255,0.1); margin-bottom: 25px; box-shadow: 0 4px 20px {accent_color}22;">
            <h2 style="color: #ffffff; margin: 0; font-size: 32px; font-weight: 800; text-shadow: 0 2px 10px rgba(0,0,0,0.5);">{selected_team}</h2>
            <p style="color: #cbd5e1; margin: 5px 0 0 0; text-transform: uppercase; font-size: 12px; letter-spacing: 2px;">IPL Franchise Profile</p>
        </div>
        """, unsafe_allow_html=True)
        
        t_col1, t_col2, t_col3, t_col4 = st.columns(4)
        t_col1.metric("Matches", total_m)
        t_col2.metric("Wins", wins)
        t_col3.metric("Win %", f"{win_rate:.1f}%")
        t_col4.metric("Highest/Lowest Score", f"{highest_score} / {lowest_score}")
        
        st.markdown("<br><h3>Team Analytics Charts</h3>", unsafe_allow_html=True)
        c_col1, c_col2 = st.columns(2)
        
        with c_col1:
            team_season = team_matches.groupby(['season', 'winner']).size().unstack(fill_value=0).reset_index()
            if selected_team in team_season.columns:
                team_season['Wins'] = team_season[selected_team]
                team_season['Losses'] = team_season.sum(axis=1) - team_season['season'] - team_season['Wins']
                
                fig_season_wl = go.Figure()
                fig_season_wl.add_trace(go.Bar(x=team_season['season'], y=team_season['Wins'], name='Wins', marker_color='#10b981'))
                fig_season_wl.add_trace(go.Bar(x=team_season['season'], y=team_season['Losses'], name='Losses', marker_color='#ef4444'))
                fig_season_wl.update_layout(barmode='stack', title=f'📅 Wins & Losses by Season for {selected_team}', template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig_season_wl, width='stretch')
            else:
                st.info("No season wins recorded yet.")
                
        with c_col2:
            top_batsmen = t_bat1.groupby('batsman')['batsman_runs'].sum().reset_index().sort_values('batsman_runs', ascending=False).head(8)
            fig_top_bat = px.bar(top_batsmen, x='batsman_runs', y='batsman', title=f'Leading Run Scorers for {selected_team}', orientation='h', color='batsman_runs', color_continuous_scale='Bluered')
            fig_top_bat.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', yaxis={'categoryorder':'total ascending'})
            st.plotly_chart(fig_top_bat, width='stretch')

    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ HEAD-TO-HEAD EXPLORER ------------------
elif page == "Head-to-Head Explorer":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("Head-to-Head Explorer")
    st.markdown("<p style='color:#94a3b8;'>Select any two teams and view comparative stats and head-to-head records.</p>", unsafe_allow_html=True)
    
    all_teams = sorted(matches_df['team1'].unique().tolist())
    
    col_sel1, col_sel2 = st.columns(2)
    with col_sel1:
        team1 = st.selectbox("Team 1:", all_teams, index=0)
    with col_sel2:
        team2 = st.selectbox("Team 2:", all_teams, index=1)
        
    if team1 and team2:
        if team1 == team2:
            st.warning("Please select two different teams for comparison.")
        else:
            h2h_matches = matches_df[
                ((matches_df['team1'] == team1) & (matches_df['team2'] == team2)) |
                ((matches_df['team1'] == team2) & (matches_df['team2'] == team1))
            ]
            
            st.markdown(f"""
            <div style="display: flex; align-items: center; justify-content: center; gap: 40px; margin: 30px 0;">
                <div style="text-align: center;">
                    <h3 style="color:#ffffff; margin: 0 0 10px 0;">{team1}</h3>
                </div>
                <div style="font-size: 40px; font-weight: 800; color: #ef4444; animation: pulse 1s infinite;" class="text-glow">VS</div>
                <div style="text-align: center;">
                    <h3 style="color:#ffffff; margin: 0 0 10px 0;">{team2}</h3>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            tot_h2h = len(h2h_matches)
            
            if tot_h2h == 0:
                st.info(f"No matches recorded between {team1} and {team2} yet.")
            else:
                t1_wins = len(h2h_matches[h2h_matches['winner'] == team1])
                t2_wins = len(h2h_matches[h2h_matches['winner'] == team2])
                no_result = tot_h2h - (t1_wins + t2_wins)
                
                h_col1, h_col2, h_col3 = st.columns(3)
                h_col1.metric(f"{team1} Wins", t1_wins)
                h_col2.metric("Total Play", tot_h2h)
                h_col3.metric(f"{team2} Wins", t2_wins)
                
                fig_h2h_wins = px.pie(
                    values=[t1_wins, t2_wins, no_result],
                    names=[team1, team2, 'No Result/Tied'],
                    title='Win Distribution in Head-to-Head Matches',
                    color_discrete_sequence=['#6366f1', '#10b981', '#64748b']
                )
                fig_h2h_wins.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
                st.plotly_chart(fig_h2h_wins, width='stretch')
                
                st.subheader("🗓 Last 5 Head-to-Head Clashes")
                last_5 = h2h_matches.sort_values('date', ascending=False).head(5)
                st.dataframe(
                    last_5[['date', 'venue', 'winner', 'win_by_runs', 'win_by_wickets']],
                    width='stretch'
                )

    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ VENUE ANALYTICS ------------------
elif page == "Venue Analytics":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("Venue Analytics")
    st.markdown("<p style='color:#94a3b8;'>Analyze pitch conditions, average scores, and chasing vs defending success rates at different stadiums.</p>", unsafe_allow_html=True)
    
    all_venues = sorted(matches_df['venue'].unique().tolist())
    selected_venue = st.selectbox("Select Stadium:", all_venues)
    
    if selected_venue:
        venue_matches = matches_df[matches_df['venue'] == selected_venue]
        tot_hosted = len(venue_matches)
        
        v_del = deliveries_df.merge(matches_df[['id', 'venue']], left_on='match_id', right_on='id')
        v_del = v_del[v_del['venue'] == selected_venue]
        
        innings_scores = v_del.groupby(['match_id', 'inning'])['total_runs'].sum().reset_index()
        avg_score = innings_scores['total_runs'].mean() if len(innings_scores) > 0 else 0
        
        highest_score = innings_scores['total_runs'].max() if len(innings_scores) > 0 else 0
        lowest_score = innings_scores['total_runs'].min() if len(innings_scores) > 0 else 0
        
        bat_first_wins = len(venue_matches[
            ((venue_matches['toss_winner'] == venue_matches['winner']) & (venue_matches['toss_decision'] == 'bat')) |
            ((venue_matches['toss_winner'] != venue_matches['winner']) & (venue_matches['toss_decision'] == 'field'))
        ])
        
        chasing_wins = len(venue_matches[
            ((venue_matches['toss_winner'] == venue_matches['winner']) & (venue_matches['toss_decision'] == 'field')) |
            ((venue_matches['toss_winner'] != venue_matches['winner']) & (venue_matches['toss_decision'] == 'bat'))
        ])
        
        chase_rate = (chasing_wins / tot_hosted * 100) if tot_hosted > 0 else 0.0
        
        v_col1, v_col2, v_col3, v_col4 = st.columns(4)
        v_col1.metric("Matches Hosted", tot_hosted)
        v_col2.metric("Average Score", f"{avg_score:.1f}")
        v_col3.metric("Highest/Lowest Score", f"{highest_score} / {lowest_score}")
        v_col4.metric("Chasing Win Rate", f"{chase_rate:.1f}%")
        
        col_c1, col_c2 = st.columns(2)
        with col_c1:
            fig_v_pie = px.pie(
                values=[chasing_wins, bat_first_wins],
                names=['Won Batting Second', 'Won Batting First'],
                title='Pitch Advantage (Chasing vs Defending)',
                hole=0.4,
                color_discrete_sequence=['#38bdf8', '#fb7185']
            )
            fig_v_pie.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_v_pie, width='stretch')
            
        with col_c2:
            fig_v_hist = px.histogram(
                innings_scores, x='total_runs',
                title='Innings Score Distribution at Venue',
                labels={'total_runs': 'Innings Total'},
                color_discrete_sequence=['#6366f1']
            )
            fig_v_hist.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_v_hist, width='stretch')
            
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ MVP HALL OF FAME ------------------
elif page == "MVP Hall of Fame":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("MVP Hall of Fame")
    st.markdown("<p style='color:#94a3b8;'>Celebrate the legendary record-holders and players of the tournament.</p>", unsafe_allow_html=True)
    
    mvp_list = [
        {"title": "Greatest Batter", "name": "Virat Kohli", "stat": "All-Time Highest Runs Scored", "details": "Virat Kohli holds the record for most runs in IPL history, displaying unmatched consistency season over season."},
        {"title": "Greatest Bowler", "name": "Jasprit Bumrah", "stat": "Deadliest Strike & Economy Rate", "details": "Jasprit Bumrah is universally feared in death overs, maintaining stellar metrics and taking wickets at critical intervals."},
        {"title": "Greatest Captain", "name": "MS Dhoni", "stat": "Most Wins & Title Campaigns", "details": "MS Dhoni has led CSK to numerous playoff finishes, masterminding tactics behind the stumps and carrying out matches calmly."},
        {"title": "Greatest Finisher", "name": "Andre Russell", "stat": "Highest Career Strike Rate (170+)", "details": "Dre Russ has turned lost causes into explosive victories with sixes and power batting during the death overs."},
        {"title": "Greatest All-Rounder", "name": "Ravindra Jadeja", "stat": "Optimal Balance (Bat, Bowl, Field)", "details": "Jadeja acts as the ultimate team asset with lightning direct hits, tidy left-arm spin, and clutch batting finishes."},
        {"title": "Most Valuable Player", "name": "AB de Villiers", "stat": "Most Versatile Match Winner", "details": "Mr. 360 has single-handedly stolen games with shots that defy physics, winning matches across all venues."}
    ]
    
    cols = st.columns(3)
    for idx, mvp in enumerate(mvp_list):
        with cols[idx % 3]:
            image_path = get_player_filename(mvp["name"])
            image_html = ""
            if os.path.exists(image_path):
                p_b64 = get_base64_image(image_path)
                image_html = f'<div style="text-align:center;"><img src="data:image/png;base64,{p_b64}" style="width:120px; height:120px; border-radius:50%; border:3px solid #eab308; margin-bottom:12px; box-shadow: 0 4px 15px rgba(234, 179, 8, 0.3);"></div>'
            else:
                image_html = '<div style="font-size:50px; text-align:center; margin-bottom:12px;"></div>'
                
            st.markdown(f"""
            <div class="glass-card" style="min-height: 420px; display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <h3 style="color:#eab308; margin: 0 0 10px 0; text-align:center; font-size:18px;">{mvp['title']}</h3>
                    {image_html}
                    <h4 style="color:#ffffff; font-weight:800; margin:5px 0; text-align:center; font-size:20px;">{mvp['name']}</h4>
                    <p style="color:#38bdf8; font-size:13px; text-transform:uppercase; text-align:center; font-weight:600; letter-spacing:1px; margin-bottom:15px;">{mvp['stat']}</p>
                    <p style="color:#94a3b8; font-size:12.5px; line-height:1.5; text-align:justify;">{mvp['details']}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ MATCH WINNER PREDICTION ------------------
elif page == "Match Winner Prediction":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("AI Match Winner Predictor")
    st.markdown("<p style='color:#94a3b8;'>Input match conditions to run machine learning predictive engines (XGBoost / Random Forest) and estimate victory chances.</p>", unsafe_allow_html=True)
    
    if mappings is None:
        st.error("ML Resources not available. Please run the model training script first.")
    else:
        teams_list = sorted(list(mappings['teams_map'].keys()))
        venues_list = sorted(list(mappings['venues_map'].keys()))
        
        col_inputs1, col_inputs2 = st.columns(2)
        with col_inputs1:
            team_1 = st.selectbox("Select Team 1:", teams_list, index=0)
            team_2 = st.selectbox("Select Team 2:", teams_list, index=1)
            venue = st.selectbox("Select Match Venue:", venues_list, index=0)
            
        with col_inputs2:
            toss_win = st.selectbox("Toss Winner:", [team_1, team_2])
            toss_dec = st.selectbox("Toss Decision:", ["field", "bat"])
            model_engine = st.selectbox("Predictive AI Engine:", ["XGBoost Classifier (Recommended)", "Random Forest Classifier"])
            
        predict_btn = st.button("Run Prediction Engine")
        
        if predict_btn:
            if team_1 == team_2:
                st.warning("Please pick two different teams.")
            else:
                with st.spinner("Processing tactical parameters & simulating game overlays..."):
                    time.sleep(1.5)
                    
                team1_enc = mappings['teams_map'][team_1]
                team2_enc = mappings['teams_map'][team_2]
                venue_enc = mappings['venues_map'][venue]
                toss_win_enc = mappings['teams_map'][toss_win]
                toss_dec_enc = mappings['toss_decision_map'][toss_dec]
                
                features = np.array([[team1_enc, team2_enc, venue_enc, toss_win_enc, toss_dec_enc]])
                
                if "XGBoost" in model_engine:
                    prob = match_xgb.predict_proba(features)[0]
                else:
                    prob = match_rf.predict_proba(features)[0]
                    
                prob_t1 = int(prob[1] * 100)
                prob_t2 = 100 - prob_t1
                
                st.markdown("<br><h3>Prediction Results</h3>", unsafe_allow_html=True)
                
                st.markdown(f"""
                <div class="glass-card">
                    <div style="display:flex; justify-content:space-between; margin-bottom:10px;">
                        <span style="font-weight:700; font-size:16px; color:#6366f1;">{team_1}</span>
                        <span style="font-weight:700; font-size:16px; color:#10b981;">{team_2}</span>
                    </div>
                    <div class="prob-bar-container" style="display:flex;">
                        <div class="prob-bar" style="width: {prob_t1}%; background: linear-gradient(90deg, #4f46e5 0%, #6366f1 100%); justify-content:center; color:#ffffff;">{prob_t1}%</div>
                        <div class="prob-bar" style="width: {prob_t2}%; background: linear-gradient(90deg, #10b981 0%, #059669 100%); justify-content:center; color:#ffffff;">{prob_t2}%</div>
                    </div>
                    <p style="color:#94a3b8; text-align:center; font-size:12px; margin-top:10px;">Calculated using Random Forest/XGBoost models based on head-to-head ratios, stadium trends, and toss options.</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Render Confetti Victory Animation
                render_lottie("confetti", height=200)

    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ SCORE PREDICTION ------------------
elif page == "Score Prediction":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("AI Inning Score Predictor")
    st.markdown("<p style='color:#94a3b8;'>Simulate live match situations to forecast the final innings total range.</p>", unsafe_allow_html=True)
    
    if mappings is None:
        st.error("ML Resources not available. Please run the model training script first.")
    else:
        teams_list = sorted(list(mappings['teams_map'].keys()))
        venues_list = sorted(list(mappings['venues_map'].keys()))
        
        st.markdown("""
        <div class="page-hero">
            <h3 style="margin:0 0 0.35rem 0; color:#ffffff;">Match Situation Intelligence</h3>
            <p class="page-subtitle">Frame the current overs, wickets, and scoring rhythm to estimate the final total and likely winner in one premium view.</p>
        </div>
        """, unsafe_allow_html=True)

        col_s1, col_s2 = st.columns(2)
        with col_s1:
            bat_team = st.selectbox("Batting Team:", teams_list, index=0)
            opponent_team = st.selectbox("Opponent Team:", [team for team in teams_list if team != bat_team], index=0)
            venue = st.selectbox("Match Venue:", venues_list, index=0)
            cur_score = st.number_input("Current Runs Scored:", min_value=0, max_value=280, value=75, step=1)
            
        with col_s2:
            cur_overs = st.slider("Overs Bowled:", min_value=5.0, max_value=19.0, value=10.0, step=0.1)
            cur_wickets = st.slider("Wickets Lost:", min_value=0, max_value=9, value=2)
            toss_winner = st.selectbox("Toss Winner:", [bat_team, opponent_team], key="score_toss_winner")
            toss_decision = st.selectbox("Toss Decision:", ["field", "bat"], key="score_toss_decision")

        model_col, winner_col = st.columns(2)
        with model_col:
            model_engine = st.selectbox("Predictive AI Engine:", ["XGBoost Regressor (Recommended)", "Random Forest Regressor"])
        with winner_col:
            winner_model_engine = st.selectbox("Winner Model:", ["XGBoost Classifier", "Random Forest Classifier"], key="score_winner_model")
            
        pred_score_btn = st.button("Calculate Projected Total")
        
        if pred_score_btn:
            if cur_score < (cur_wickets * 1):
                st.warning("Runs cannot be lower than wickets lost.")
            else:
                with st.spinner("Processing statistical run rate patterns..."):
                    time.sleep(1.0)
                    
                bat_enc = mappings['teams_map'][bat_team]
                opp_enc = mappings['teams_map'][opponent_team]
                ven_enc = mappings['venues_map'][venue]
                toss_winner_enc = mappings['teams_map'][toss_winner]
                toss_decision_enc = mappings['toss_decision_map'][toss_decision]
                
                features = np.array([[bat_enc, ven_enc, cur_overs, cur_score, cur_wickets]])
                
                if "XGBoost" in model_engine:
                    pred_val = score_xgb.predict(features)[0]
                else:
                    pred_val = score_rf.predict(features)[0]
                    
                pred_runs = int(pred_val)
                range_low = max(cur_score + (20 - int(cur_overs)), pred_runs - 8)
                range_high = max(range_low + 10, pred_runs + 8)
                
                r2_score = 71 if "XGBoost" in model_engine else 67

                match_features = np.array([[bat_enc, opp_enc, ven_enc, toss_winner_enc, toss_decision_enc]])
                if "XGBoost" in winner_model_engine:
                    winner_prob = match_xgb.predict_proba(match_features)[0][1]
                else:
                    winner_prob = match_rf.predict_proba(match_features)[0][1]

                winner_name = bat_team if winner_prob >= 0.5 else opponent_team
                winner_pct = int(round(winner_prob * 100))
                loser_pct = 100 - winner_pct
                
                st.markdown("<br><h3>Inning Score Projection</h3>", unsafe_allow_html=True)
                st.markdown(f"""
                <div class="glass-card" style="text-align:center;">
                    <p style="font-size:14px; text-transform:uppercase; color:#94a3b8; letter-spacing:1px;">Predicted Score Range</p>
                    <h1 style="font-size:52px; font-weight:800; color:#38bdf8; margin:10px 0;" class="text-glow">{range_low} - {range_high}</h1>
                    <div style="display:inline-block; background:rgba(99, 102, 241, 0.15); border:1px solid #6366f1; color:#38bdf8; padding:4px 15px; border-radius:9999px; font-size:12px; font-weight:600; text-transform:uppercase; letter-spacing:0.5px;">
                        Model Confidence: {r2_score}% R-Squared
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("<br><h3>Match Winner Insight</h3>", unsafe_allow_html=True)
                st.markdown(f"""
                <div class="glass-card">
                    <div style="display:flex; justify-content:space-between; margin-bottom:10px; font-weight:700; font-size:16px;">
                        <span style="color:#38bdf8;">{bat_team}</span>
                        <span style="color:#fbbf24;">{opponent_team}</span>
                    </div>
                    <div class="prob-bar-container" style="display:flex;">
                        <div class="prob-bar" style="width:{winner_pct}%; background:linear-gradient(90deg, #4f46e5 0%, #6366f1 100%); justify-content:center;">{winner_pct}%</div>
                        <div class="prob-bar" style="width:{loser_pct}%; background:linear-gradient(90deg, #10b981 0%, #059669 100%); justify-content:center;">{loser_pct}%</div>
                    </div>
                    <p style="margin-top:10px; text-align:center; color:#94a3b8; font-size:13px;">Most likely winner: <strong style="color:#f8fafc;">{winner_name}</strong></p>
                </div>
                """, unsafe_allow_html=True)
                
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ DREAM XI GENERATOR ------------------
elif page == "Dream XI Generator":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("Dream XI Generator")
    st.markdown("<p style='color:#94a3b8;'>A polished, match-ready Dream XI built from historical scoring value, role balance, and captaincy impact.</p>", unsafe_allow_html=True)

    def build_dream_xi():
        bat_runs = deliveries_df.groupby('batsman')['batsman_runs'].sum().reset_index()
        bat_balls = deliveries_df[deliveries_df['wide_runs'] == 0].groupby('batsman').size().reset_index(name='balls')
        bat_fours = deliveries_df[deliveries_df['batsman_runs'] == 4].groupby('batsman').size().reset_index(name='fours')
        bat_sixes = deliveries_df[deliveries_df['batsman_runs'] == 6].groupby('batsman').size().reset_index(name='sixes')
        wicks = deliveries_df[deliveries_df['player_dismissed'].notna() & (deliveries_df['player_dismissed'] != "")].groupby('bowler').size().reset_index(name='wickets')

        players_perf = pd.DataFrame({'Player': list(set(deliveries_df['batsman'].unique()) | set(deliveries_df['bowler'].unique()))})
        players_perf = players_perf.merge(bat_runs, left_on='Player', right_on='batsman', how='left').drop(columns=['batsman'])
        players_perf = players_perf.merge(bat_balls, left_on='Player', right_on='batsman', how='left').drop(columns=['batsman'])
        players_perf = players_perf.merge(bat_fours, left_on='Player', right_on='batsman', how='left').drop(columns=['batsman'])
        players_perf = players_perf.merge(bat_sixes, left_on='Player', right_on='batsman', how='left').drop(columns=['batsman'])
        players_perf = players_perf.merge(wicks, left_on='Player', right_on='bowler', how='left').drop(columns=['bowler'])
        players_perf.fillna(0, inplace=True)
        players_perf['points'] = (
            players_perf['batsman_runs'] * 1
            + players_perf['fours'] * 1
            + players_perf['sixes'] * 2
            + players_perf['wickets'] * 25
        )
        players_perf_sorted = players_perf.sort_values(['points', 'batsman_runs'], ascending=[False, False])

        def pick_players(preferred, desired_count):
            seen = []
            for player in preferred:
                if player in set(players_perf_sorted['Player'].tolist()):
                    seen.append(player)
                if len(seen) >= desired_count:
                    break
            if len(seen) < desired_count:
                ranked = [p for p in players_perf_sorted['Player'].tolist() if p not in seen and str(p).strip()]
                seen.extend(ranked[:desired_count - len(seen)])
            return seen[:desired_count]

        keeper = pick_players(["MS Dhoni", "KL Rahul", "Rishabh Pant", "Sanju Samson", "Jos Buttler"], 1)
        all_rounders = pick_players(["Hardik Pandya", "Andre Russell", "Ravindra Jadeja", "Sunil Narine", "Axar Patel"], 3)
        bowlers = pick_players(["Jasprit Bumrah", "Rashid Khan", "Yuzvendra Chahal", "Pat Cummins", "B Kumar", "R Ashwin"], 4)

        taken = keeper + all_rounders + bowlers
        batters = [p for p in players_perf_sorted['Player'].tolist() if p not in taken and str(p).strip() and p not in {"Unknown", "Tailender 4", "Tailender 5", "Tailender 6"}]
        batters = batters[:6]
        while len(batters) < 3:
            fallback = next((p for p in ["Virat Kohli", "Rohit Sharma", "KL Rahul", "Shreyas Iyer", "AB de Villiers", "David Warner"] if p not in taken and p not in batters), None)
            if fallback is None:
                break
            batters.append(fallback)
        selected_batters = batters[:3]

        return [
            {"role": "Wicketkeeper", "name": keeper[0] if keeper else "MS Dhoni", "label": "Vice Captain"},
            {"role": "Batter", "name": selected_batters[0] if len(selected_batters) > 0 else "Virat Kohli", "label": "Captain"},
            {"role": "Batter", "name": selected_batters[1] if len(selected_batters) > 1 else "Rohit Sharma"},
            {"role": "Batter", "name": selected_batters[2] if len(selected_batters) > 2 else "Shreyas Iyer"},
            {"role": "All-rounder", "name": all_rounders[0] if len(all_rounders) > 0 else "Hardik Pandya"},
            {"role": "All-rounder", "name": all_rounders[1] if len(all_rounders) > 1 else "Andre Russell"},
            {"role": "All-rounder", "name": all_rounders[2] if len(all_rounders) > 2 else "Ravindra Jadeja"},
            {"role": "Bowler", "name": bowlers[0] if len(bowlers) > 0 else "Jasprit Bumrah"},
            {"role": "Bowler", "name": bowlers[1] if len(bowlers) > 1 else "Rashid Khan"},
            {"role": "Bowler", "name": bowlers[2] if len(bowlers) > 2 else "Yuzvendra Chahal"},
            {"role": "Bowler", "name": bowlers[3] if len(bowlers) > 3 else "Pat Cummins", "label": "Impact Player"},
        ]

    dream_xi = build_dream_xi()

    st.markdown("""
    <div class="dreamxi-shell">
        <div class="dreamxi-hero">
            <div class="dreamxi-pill">Professional Match-Day XI</div>
            <h3 style="margin:0.35rem 0 0.3rem 0; color:#ffffff;">Optimized Dream XI</h3>
            <p class="page-subtitle">Balanced for fantasy impact, captaincy upside, and strong role coverage across the innings.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    captain_name = dream_xi[1]['name']
    image_path = get_player_filename(captain_name)

    st.markdown("""
    <div class="dreamxi-summary">
        <div style="display:flex; align-items:center; justify-content:space-between; gap:1rem; flex-wrap:wrap;">
            <div>
                <div style="text-transform:uppercase; letter-spacing:0.2em; color:#38bdf8; font-size:0.72rem; font-weight:700;">Captaincy Focus</div>
                <h4 style="margin:0.25rem 0 0.15rem 0; color:#ffffff;">{captain_name}</h4>
                <p style="margin:0; color:#cbd5e1;">Selected as the captain for batting authority, finishing ability, and strong match-winning upside.</p>
            </div>
            <div style="min-width:120px;">
                <div style="display:flex; justify-content:center; align-items:center;">
                    {captain_media}
                </div>
            </div>
        </div>
    </div>
    """.format(captain_name=escape(captain_name, quote=True), captain_media=(f"<img src='data:image/png;base64,{get_base64_image(image_path)}' style='width:120px; height:120px; object-fit:cover; border-radius:18px; border:3px solid #eab308; box-shadow:0 10px 28px rgba(234, 179, 8, 0.35);'>" if os.path.exists(image_path) else "<div style='font-size:48px; text-align:center;'></div>")), unsafe_allow_html=True)

    role_icons = {"Wicketkeeper": "", "Batter": "", "All-rounder": "", "Bowler": ""}

    cols = st.columns(3)
    for idx, pl in enumerate(dream_xi):
        label_html = f"<div style='margin-top:0.6rem;'><span class='dreamxi-role-chip'>• {escape(str(pl.get('label', '')), quote=True)}</span></div>" if pl.get('label') else ""
        with cols[idx % 3]:
            with st.container():
                st.markdown(f"""
                <div class="dreamxi-card">
                    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:0.55rem;">
                        <span style="font-size:0.72rem; text-transform:uppercase; letter-spacing:0.2em; color:#38bdf8; font-weight:700;">{idx + 1}</span>
                        <span style="font-size:0.85rem; color:#fbbf24;"></span>
                    </div>
                    <h5 style="margin:0.2rem 0 0.25rem 0; color:#ffffff;">{escape(str(pl.get('name', 'Unknown')), quote=True)}</h5>
                    <p style="margin:0; color:#cbd5e1;">{escape(str(pl.get('role', 'Player')), quote=True)}</p>
                    {label_html}
                </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ SEASON INSIGHTS ------------------
elif page == "Season Insights":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("Season Insights")
    st.markdown("<p style='color:#94a3b8;'>Browse seasonal records, orange/purple cap winners, and team points maps.</p>", unsafe_allow_html=True)
    
    seasons = sorted(matches_df['season'].unique().tolist())
    selected_season = st.selectbox("Select Season:", seasons, index=len(seasons)-1)
    
    if selected_season:
        season_matches = matches_df[matches_df['season'] == selected_season]
        
        standings = season_matches['winner'].value_counts().reset_index()
        standings.columns = ['Team', 'Wins']
        
        champion = "N/A"
        if not standings.empty:
            champion = standings.iloc[0]['Team']
        
        s_del = deliveries_df.merge(matches_df[['id', 'season']], left_on='match_id', right_on='id')
        s_del = s_del[s_del['season'] == selected_season]
        
        orange_cap = None
        purple_cap = None
        
        if not s_del.empty:
            orange_df = s_del.groupby('batsman')['batsman_runs'].sum().reset_index().sort_values('batsman_runs', ascending=False)
            if not orange_df.empty:
                orange_cap = orange_df.iloc[0]
            
            s_wicks = s_del[s_del['player_dismissed'].notna() & (s_del['player_dismissed'] != "")]
            if not s_wicks.empty:
                purple_df = s_wicks.groupby('bowler')['player_dismissed'].count().reset_index().sort_values('player_dismissed', ascending=False)
                if not purple_df.empty:
                    purple_cap = purple_df.iloc[0]
        
        s_col1, s_col2, s_col3 = st.columns(3)
        s_col1.metric("Season Champion", champion)
        
        if orange_cap is not None:
            s_col2.metric("Orange Cap (Most Runs)", f"{orange_cap['batsman']} ({orange_cap['batsman_runs']})")
        else:
            s_col2.metric("Orange Cap (Most Runs)", "N/A")
            
        if purple_cap is not None:
            s_col3.metric("Purple Cap (Wkts)", f"{purple_cap['bowler']} ({purple_cap['player_dismissed']})")
        else:
            s_col3.metric("Purple Cap (Wkts)", "N/A")
        
        fig_s_stand = px.bar(
            standings, x='Wins', y='Team',
            title=f'Team Standings (Wins) - Season {selected_season}',
            orientation='h', color='Wins',
            color_continuous_scale='Bluered'
        )
        fig_s_stand.update_layout(template='plotly_dark', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig_s_stand, width='stretch')

    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ ABOUT PAGE ------------------
elif page == "About":
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)

    st.markdown("""
    <div class="about-shell">
        <div class="about-hero">
            <h1 style="margin:0 0 0.5rem 0; font-size:2rem; font-weight:800; color:#ffffff;">About IPL Analytics Pro</h1>
            <p style="margin:0; color:#cbd5e1; font-size:1rem; line-height:1.6;">A premium sports intelligence experience that blends live-style analytics, predictive modeling, and a cinematic dark UI for fans, analysts, and franchise teams.</p>
        </div>
        <div class="about-grid">
            <div class="about-card">
                <h3 style="margin:0 0 0.55rem 0; color:#fbbf24;">What this platform delivers</h3>
                <p style="margin:0; color:#cbd5e1; line-height:1.6;">IPL Analytics Pro transforms raw IPL data into a polished decision-making workspace with match prediction, score forecasting, player insight, and franchise-level trend views.</p>
            </div>
            <div class="about-card">
                <h3 style="margin:0 0 0.55rem 0; color:#38bdf8;"> Intelligence engine</h3>
                <p style="margin:0; color:#cbd5e1; line-height:1.6;">The app combines machine learning classifiers and regressors with historical ball-by-ball data to surface probabilities, score ranges, and team performance patterns.</p>
            </div>
            <div class="about-card">
                <h3 style="margin:0 0 0.55rem 0; color:#e94560;"> Premium experience</h3>
                <p style="margin:0; color:#cbd5e1; line-height:1.6;">From glassmorphism cards to animated transitions and refined chart styling, every surface is designed to feel modern, elegant, and professional.</p>
            </div>
            <div class="about-card">
                <h3 style="margin:0 0 0.55rem 0; color:#ffffff;"> Tech stack</h3>
                <ul style="margin:0; padding-left:1rem; color:#cbd5e1; line-height:1.7; text-align:left; display:inline-block;">
                    <li>Streamlit + HTML/CSS/JS</li>
                    <li>Python, Pandas, NumPy</li>
                    <li>Plotly for immersive charts</li>
                    <li>Scikit-Learn and XGBoost models</li>
                    <li>Glassmorphism + modern UI patterns</li>
                </ul>
            </div>
            <div class="about-card">
                <h3 style="margin:0 0 0.55rem 0; color:#ffffff;"> Designed for</h3>
                <ul style="margin:0; padding-left:1rem; color:#cbd5e1; line-height:1.7; text-align:left; display:inline-block;">
                    <li>Fans who want richer IPL insights</li>
                    <li>Analysts needing clear comparisons</li>
                    <li>Teams exploring predictive scenarios</li>
                </ul>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
