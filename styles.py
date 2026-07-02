import streamlit as st
import os
import base64


def get_base64_image(image_path):
    """
    Encodes a local image to base64 string for CSS insertion.
    """
    if os.path.exists(image_path):
        try:
            with open(image_path, "rb") as image_file:
                return base64.b64encode(image_file.read()).decode()
        except Exception:
            pass
    return ""


def get_page_bg_url(page_name):
    """
    Gets the local background image path or high-resolution Unsplash fallback URL.
    """
    local_bgs = {
        "Dashboard": "assets/backgrounds/stadium.png",
        "Player Analytics": "assets/backgrounds/cricket_ground.png",
        "Captain Analytics": "assets/backgrounds/trophy.png",
        "Team Analytics": "assets/backgrounds/cricket_ground.png",
        "Head-to-Head Explorer": "assets/backgrounds/cricket_ground.png",
        "Venue Analytics": "assets/backgrounds/stadium.png",
        "MVP Hall of Fame": "assets/backgrounds/trophy.png",
        "Match Winner Prediction": "assets/backgrounds/stadium.png",
        "Score Prediction": "assets/backgrounds/stadium.png",
        "Dream XI Generator": "assets/backgrounds/cricket_ground.png",
        "Season Insights": "assets/backgrounds/stadium.png",
        "About": "assets/backgrounds/cricket_ground.png"
    }

    fallback_urls = {
        "Dashboard": "https://images.unsplash.com/photo-1540747737956-378724044282?q=80&w=1600&auto=format&fit=crop",
        "Player Analytics": "https://images.unsplash.com/photo-1531415080290-bc9b89980a65?q=80&w=1600&auto=format&fit=crop",
        "Captain Analytics": "https://images.unsplash.com/photo-1578269174936-2709b5a8e0e9?q=80&w=1600&auto=format&fit=crop",
        "Team Analytics": "https://images.unsplash.com/photo-1517649763962-0c623066013b?q=80&w=1600&auto=format&fit=crop",
        "Head-to-Head Explorer": "https://images.unsplash.com/photo-1461896836934-ffe607ba8211?q=80&w=1600&auto=format&fit=crop",
        "Venue Analytics": "https://images.unsplash.com/photo-1540747737956-378724044282?q=80&w=1600&auto=format&fit=crop",
        "MVP Hall of Fame": "https://images.unsplash.com/photo-1578269174936-2709b5a8e0e9?q=80&w=1600&auto=format&fit=crop",
        "Match Winner Prediction": "https://images.unsplash.com/photo-1508098682722-e99c43a406b2?q=80&w=1600&auto=format&fit=crop",
        "Score Prediction": "https://images.unsplash.com/photo-1551836022-d5d88e9218df?q=80&w=1600&auto=format&fit=crop",
        "Dream XI Generator": "https://images.unsplash.com/photo-1518063319789-7217e6706b04?q=80&w=1600&auto=format&fit=crop",
        "Season Insights": "https://images.unsplash.com/photo-1540747737956-378724044282?q=80&w=1600&auto=format&fit=crop",
        "About": "https://images.unsplash.com/photo-1531415080290-bc9b89980a65?q=80&w=1600&auto=format&fit=crop"
    }

    path = local_bgs.get(page_name)
    if path and os.path.exists(path):
        b64 = get_base64_image(path)
        if b64:
            return f"url('data:image/png;base64,{b64}')"

    url = fallback_urls.get(page_name, fallback_urls["Dashboard"])
    return f"url('{url}')"


def inject_custom_css(page_name="Dashboard", sidebar_open=True):
    """
    Injects premium dark glassmorphism styling, refined layout constraints,
    dynamic sidebar widths, and viewport page-fit rules.
    """
    bg_style = get_page_bg_url(page_name)
    sidebar_width = "300px" if sidebar_open else "0px"

    st.markdown(f"""
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {{
            --primary: #e94560;
            --primary-glow: rgba(233, 69, 96, 0.28);
            --gold: #fbbf24;
            --bg-dark: #06070c;
            --bg-panel: rgba(9, 13, 22, 0.82);
            --bg-card: rgba(255, 255, 255, 0.05);
            --border-glass: rgba(255, 255, 255, 0.1);
            --text-primary: #f8fafc;
            --text-secondary: #cbd5e1;
            --text-muted: #94a3b8;
            --accent: #38bdf8;
            --sidebar-width: {sidebar_width};
        }}

        html, body {{
            font-family: 'Outfit', sans-serif;
            background: var(--bg-dark);
            color: var(--text-primary);
            margin: 0 !important;
            padding: 0 !important;
            min-height: 100% !important;
            height: 100% !important;
            overflow-x: hidden !important;
            overscroll-behavior: none;
            box-sizing: border-box;
        }}

        * {{
            box-sizing: border-box;
        }}

        #root, .stApp, [data-testid="stAppViewContainer"] {{
            width: 100% !important;
            height: 100% !important;
            min-height: 100vh !important;
            overflow-x: hidden !important;
        }}

        [data-testid="stMain"] {{
            min-height: 100vh !important;
            padding: 0 !important;
            margin-left: var(--sidebar-width) !important;
            width: calc(100% - var(--sidebar-width)) !important;
            transition: margin-left 0.3s cubic-bezier(0.4, 0, 0.2, 1), width 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }}

        [data-testid="stMainBlockContainer"] {{
            padding: 0 1.5rem 1.5rem 1.5rem !important;
            max-width: 100% !important;
            min-height: calc(100vh - 78px) !important;
            box-sizing: border-box;
        }}

        main .block-container {{
            margin-top: 0 !important;
            padding-top: 84px !important;
        }}

        [data-testid="stAppViewContainer"] {{
            background-image:
                radial-gradient(at 0% 0%, rgba(233, 69, 96, 0.15) 0px, transparent 50%),
                radial-gradient(at 100% 100%, rgba(56, 189, 248, 0.14) 0px, transparent 45%),
                linear-gradient(135deg, rgba(6, 7, 12, 0.92), rgba(12, 16, 24, 0.9)),
                {bg_style} !important;
            background-size: cover !important;
            background-position: center !important;
            background-repeat: no-repeat !important;
            background-attachment: fixed !important;
        }}

        [data-testid="stHeader"] {{
            display: none !important;
        }}

        [data-testid="stSidebarContent"] {{
            padding-top: 0.4rem !important;
            overflow-x: hidden !important;
        }}

        /* Hide default Streamlit sidebar toggle button */
        [data-testid="stSidebarCollapseButton"] {{
            display: none !important;
        }}

        [data-testid="stSidebar"] {{
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            height: 100vh !important;
            width: var(--sidebar-width) !important;
            min-width: var(--sidebar-width) !important;
            max-width: var(--sidebar-width) !important;
            background: linear-gradient(180deg, rgba(7, 10, 17, 0.98) 0%, rgba(14, 19, 28, 0.97) 100%) !important;
            backdrop-filter: blur(24px);
            border-right: 1px solid var(--border-glass);
            box-shadow: 24px 0 60px rgba(0, 0, 0, 0.35);
            z-index: 999;
            transition: width 0.3s ease-in-out, min-width 0.3s ease-in-out, max-width 0.3s ease-in-out !important;
            overflow-y: auto;
            overflow-x: hidden !important;
        }}

        /* Topbar adjusts its left margin to slide together with sidebar */
        .topbar-shell {{
            position: fixed;
            top: 0;
            left: var(--sidebar-width);
            right: 0;
            z-index: 998;
            padding: 0.45rem 1.5rem;
            margin-bottom: 0;
            box-sizing: border-box;
            background: rgba(6, 7, 12, 0.94);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border-bottom: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0 10px 30px rgba(0,0,0,0.28);
            transition: left 0.3s ease-in-out;
        }}

        .sidebar-brand {{
            display: flex;
            align-items: center;
            justify-content: {"flex-start" if sidebar_open else "center"};
            gap: 0.75rem;
            padding: {"0.75rem 0.5rem 1rem" if sidebar_open else "0.75rem 0 1rem"};
            border-bottom: 1px solid rgba(255,255,255,0.08);
            margin-bottom: 1rem;
            transition: padding 0.3s ease-in-out, justify-content 0.3s ease-in-out;
        }}

        .sidebar-brand-icon {{
            width: 46px;
            height: 46px;
            display: grid;
            place-items: center;
            border-radius: 14px;
            background: linear-gradient(135deg, rgba(233,69,96,0.2), rgba(251,191,36,0.16));
            box-shadow: inset 0 0 0 1px rgba(255,255,255,0.08);
            font-size: 1.25rem;
        }}

        .sidebar-title {{
            font-size: 1rem;
            font-weight: 800;
            color: var(--text-primary);
            letter-spacing: 0.02em;
            display: {"block" if sidebar_open else "none"};
        }}

        .sidebar-subtitle {{
            font-size: 0.7rem;
            color: var(--text-muted);
            letter-spacing: 0.24em;
            text-transform: uppercase;
            display: {"block" if sidebar_open else "none"};
        }}

        .stSidebar img {{
            max-width: {"80%" if sidebar_open else "40px"} !important;
            transition: max-width 0.3s ease-in-out !important;
        }}

        .sidebar-nav-label {{
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.24em;
            color: var(--text-muted);
            margin: 0.2rem 0 0.5rem 0.35rem;
            display: {"block" if sidebar_open else "none"};
        }}

        .stSidebar .stButton > button {{
            width: 100% !important;
            min-height: 50px !important;
            display: flex !important;
            align-items: center !important;
            justify-content: {"flex-start" if sidebar_open else "center"} !important;
            gap: 0.7rem !important;
            background: rgba(255,255,255,0.03) !important;
            border: 1px solid rgba(255,255,255,0.06) !important;
            border-left: 4px solid transparent !important;
            color: var(--text-secondary) !important;
            text-align: left !important;
            padding: {"0.8rem 0.95rem" if sidebar_open else "0.8rem 0"} !important;
            border-radius: 14px !important;
            font-size: 0.92rem !important;
            font-weight: 600 !important;
            margin: 0.18rem 0 !important;
            transition: all 0.25s ease !important;
            box-shadow: none !important;
            white-space: nowrap !important;
            position: relative;
        }}

        .stSidebar .stButton > button:hover {{
            background: linear-gradient(90deg, rgba(233,69,96,0.16), rgba(56,189,248,0.08)) !important;
            border-color: rgba(233,69,96,0.28) !important;
            border-left: 4px solid var(--accent) !important;
            color: var(--text-primary) !important;
            transform: {"translateX(2px)" if sidebar_open else "none"};
            box-shadow: 0 10px 24px rgba(233,69,96,0.12) !important;
        }}

        /* Active navigation item styling */
        .stSidebar .stButton > button[kind="primary"] {{
            background: linear-gradient(90deg, rgba(233,69,96,0.22), rgba(56,189,248,0.12)) !important;
            border-color: rgba(233,69,96,0.3) !important;
            border-left: 4px solid var(--primary) !important;
            color: var(--text-primary) !important;
            font-weight: 800 !important;
            box-shadow: inset 0 0 0 1px rgba(255,255,255,0.05), 0 0 20px rgba(233, 69, 96, 0.25) !important;
        }}

        .stSidebar .stButton > button[kind="primary"]::after {{
            content: "⮞";
            position: absolute;
            right: 15px;
            color: var(--primary);
            font-size: 11px;
            display: {"block" if sidebar_open else "none"};
            font-weight: 800;
        }}

        /* ── Hide Streamlit chrome ── */
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}

        /* ── Hide Streamlit's default header & sidebar collapse controls ── */
        header[data-testid="stHeader"] {{
            display: none !important;
        }}
        [data-testid="collapsedControl"],
        [data-testid="stSidebarCollapseButton"] {{
            opacity: 0 !important;
            pointer-events: none !important;
            position: absolute !important;
            width: 0 !important;
            height: 0 !important;
            overflow: hidden !important;
        }}

        /* ── Smooth sidebar & main content driven by --sidebar-width CSS var ── */
        /* ── CSS safety-net: aria-expanded state (JS inline styles take priority) ── */
        /* JS fully owns width/transition/overflow via inline !important styles.      */
        /* These rules act as a fallback if JS hasn't run yet.                        */
        [data-testid="stSidebar"][aria-expanded="false"] {{
            width: 0 !important;
            min-width: 0 !important;
            max-width: 0 !important;
            overflow: hidden !important;
            border-right: none !important;
            box-shadow: none !important;
        }}

        /* Hide sidebar inner content when fully collapsed (clipped by overflow:hidden) */
        [data-testid="stSidebar"][aria-expanded="false"] > * {{
            opacity: 0;
            pointer-events: none;
            transition: opacity 0.2s ease;
        }}

        /* Main content fills full width when sidebar is collapsed */
        [data-testid="stSidebar"][aria-expanded="false"] ~ [data-testid="stMain"],
        [data-testid="stSidebar"][aria-expanded="false"] ~ * [data-testid="stMain"] {{
            margin-left: 0 !important;
            width: 100% !important;
        }}

        /* Topbar snaps left when sidebar collapses */
        [data-testid="stSidebar"][aria-expanded="false"] ~ * .ipl-topbar-wrap,
        [data-testid="stSidebar"][aria-expanded="false"] ~ * .topbar-shell {{
            left: 0 !important;
        }}

        /* Main content layout is shifted dynamically by stMain above */

        /* ── Fixed gradient pill topbar ── */
        .ipl-topbar-wrap {{
            position: fixed;
            top: 0;
            left: var(--sidebar-width);
            right: 0;
            z-index: 8000;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 18px 32px;
            pointer-events: none;
            transition: none !important;
        }}

        .ipl-topbar-pill {{
            display: flex;
            align-items: center;
            justify-content: center;
            width: 100%;
            max-width: 960px;
            height: 46px;
            background: linear-gradient(
                90deg,
                rgba(110, 18, 38, 0.95) 0%,
                rgba(60, 20, 55, 0.92) 40%,
                rgba(14, 38, 70, 0.92) 75%,
                rgba(10, 52, 78, 0.95) 100%
            );
            border-radius: 100px;
            border: 1px solid rgba(255,255,255,0.12);
            box-shadow:
                0 6px 35px rgba(0,0,0,0.5),
                inset 0 1px 0 rgba(255,255,255,0.08);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            font-family: 'Outfit', sans-serif;
            font-size: 0.8rem;
            font-weight: 700;
            letter-spacing: 0.22em;
            color: rgba(255,255,255,0.95);
            text-transform: uppercase;
            user-select: none;
            pointer-events: auto;
        }}

        /* Spacer that pushes content below the fixed topbar (18px top + 46px pill + 28px gap) */
        .ipl-topbar-spacer {{
            height: 92px;
            width: 100%;
            display: block;
        }}

        /* Ensure page content never goes under the topbar */
        main .block-container {{
            padding-top: 0 !important;
            margin-top: 0 !important;
        }}

        .fade-in {{
            animation: fadeIn 0.75s cubic-bezier(0.4, 0, 0.2, 1) forwards;
            display: flex;
            flex-direction: column;
            width: 100%;
            box-sizing: border-box;
        }}

        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(10px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}

        .glass-card,
        .kpi-card,
        .sports-card,
        .plotly-chart-card {{
            background: rgba(255,255,255,0.045);
            backdrop-filter: blur(18px);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 18px;
            box-shadow: 0 10px 35px rgba(0,0,0,0.2);
            transition: transform 0.25s ease, border-color 0.25s ease;
        }}

        .glass-card:hover,
        .kpi-card:hover,
        .sports-card:hover,
        .plotly-chart-card:hover {{
            transform: translateY(-4px);
            border-color: rgba(233,69,96,0.28);
        }}

        .kpi-container {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 16px;
            margin-bottom: 24px;
        }}

        .kpi-card {{
            padding: 16px;
            text-align: center;
            position: relative;
            overflow: hidden;
        }}

        .kpi-card::after {{
            content: '';
            position: absolute;
            inset: auto 0 0 0;
            height: 2px;
            background: linear-gradient(90deg, transparent, var(--primary), transparent);
            transform: scaleX(0.5);
            opacity: 0.8;
        }}

        .kpi-value {{
            font-size: 28px;
            font-weight: 800;
            background: linear-gradient(90deg, var(--primary), var(--gold));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 4px;
        }}

        .kpi-label {{
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: var(--text-muted);
        }}

        .stSelectbox > div > div,
        .stTextInput > div > div,
        .stNumberInput > div > div {{
            background: rgba(255,255,255,0.04) !important;
            border: 1px solid rgba(255,255,255,0.08) !important;
            border-radius: 12px !important;
        }}

        .stButton > button {{
            background: linear-gradient(135deg, var(--primary), #c73650) !important;
            border: none !important;
            color: white !important;
            border-radius: 10px !important;
            padding: 0.6rem 1.3rem !important;
            min-height: 46px !important;
            font-weight: 600 !important;
            transition: all 0.3s ease !important;
        }}

        .stButton > button:hover {{
            transform: translateY(-2px);
            box-shadow: 0 10px 24px rgba(233,69,96,0.2) !important;
        }}

        [data-testid="stPlotlyChart"] > div {{
            border-radius: 18px !important;
            overflow: hidden;
            box-shadow: 0 12px 40px rgba(0,0,0,0.18);
        }}

        .splash-overlay {{
            position: fixed;
            inset: 0;
            background: #080a0f;
            background-image: radial-gradient(circle at center, #1e293b 0%, #0d0f14 100%);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            z-index: 999999;
            overflow: hidden;
        }}

        .splash-content {{
            position: relative;
            z-index: 10;
            text-align: center;
            max-width: 680px;
            padding: 24px;
            animation: fadeInScale 1.2s cubic-bezier(0.4, 0, 0.2, 1);
        }}

        .splash-card {{
            background: rgba(8, 10, 16, 0.82);
            border: 1px solid rgba(255,255,255,0.12);
            border-radius: 28px;
            padding: 34px 32px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.35);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }}

        .splash-title {{
            font-size: 3rem;
            font-weight: 800;
            margin: 0 0 0.55rem 0;
            color: #ffffff;
            letter-spacing: 0.03em;
            line-height: 1.08;
        }}

        .splash-subtitle {{
            font-size: 1rem;
            color: #cbd5e1;
            margin: 0 auto 1.2rem auto;
            max-width: 560px;
            line-height: 1.7;
        }}

        .splash-features {{
            display: flex;
            justify-content: center;
            gap: 0.7rem;
            flex-wrap: wrap;
            margin-bottom: 1.2rem;
        }}

        .splash-features span {{
            padding: 0.45rem 0.8rem;
            border-radius: 999px;
            background: rgba(255,255,255,0.06);
            border: 1px solid rgba(255,255,255,0.08);
            color: #f8fafc;
            font-size: 0.82rem;
            font-weight: 600;
            letter-spacing: 0.06em;
            text-transform: uppercase;
        }}

        .splash-status {{
            font-size: 0.85rem;
            color: #38bdf8;
            font-weight: 600;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            margin-top: 0.85rem;
        }}

        @keyframes fadeInScale {{
            0% {{ opacity: 0; transform: scale(0.95); }}
            100% {{ opacity: 1; transform: scale(1); }}
        }}

        .splash-ball {{
            position: absolute;
            width: 30px;
            height: 30px;
            background: radial-gradient(circle, #f87171 0%, #dc2626 70%, #991b1b 100%);
            border: 2px solid #ffffff;
            border-radius: 50%;
            z-index: 5;
            box-shadow: 0 0 20px #ef4444, 0 0 40px rgba(239, 68, 68, 0.6);
            animation: flyBall 4s cubic-bezier(0.25, 1, 0.5, 1) infinite;
        }}

        @keyframes flyBall {{
            0% {{ transform: translate(-300px, 300px) scale(0.2); opacity: 0; }}
            10% {{ opacity: 1; }}
            50% {{ transform: translate(150px, -150px) scale(1.5); box-shadow: 0 0 30px #ef4444, 0 0 60px rgba(239, 68, 68, 0.8); }}
            90% {{ opacity: 1; }}
            100% {{ transform: translate(400px, -400px) scale(0.1); opacity: 0; }}
        }}

        .splash-batsman {{
            font-size: 120px;
            position: absolute;
            bottom: 40px;
            left: 20px;
            opacity: 0.15;
            animation: batSwing 3s ease-in-out infinite alternate;
            pointer-events: none;
            user-select: none;
        }}

        @keyframes batSwing {{
            0% {{ transform: rotate(-20deg); }}
            100% {{ transform: rotate(30deg); }}
        }}

        .loader-bar-container {{
            width: 280px;
            background-color: rgba(255, 255, 255, 0.05);
            border-radius: 9999px;
            height: 6px;
            overflow: hidden;
            margin: 22px auto 0 auto;
            border: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .loader-bar-fill {{
            height: 100%;
            width: 0%;
            background: linear-gradient(90deg, #38bdf8 0%, #6366f1 100%);
            border-radius: 9999px;
            animation: fillLoader 9.5s linear forwards;
        }}

        @keyframes fillLoader {{
            0% {{ width: 0%; }}
            100% {{ width: 100%; }}
        }}

        .prob-bar-container {{
            width: 100%;
            background-color: rgba(255,255,255,0.05);
            border-radius: 12px;
            height: 25px;
            overflow: hidden;
            margin: 10px 0;
            border: 1px solid rgba(255,255,255,0.08);
        }}

        .prob-bar {{
            height: 100%;
            transition: width 1s ease-in-out;
            display: flex;
            align-items: center;
            justify-content: flex-end;
            padding-right: 10px;
            font-weight: 700;
            color: white;
            font-size: 13px;
            text-shadow: 1px 1px 2px rgba(0,0,0,0.8);
        }}

        .page-hero {{
            padding: 1.1rem 1.2rem;
            border-radius: 20px;
            background: linear-gradient(135deg, rgba(233,69,96,0.16), rgba(56,189,248,0.12));
            border: 1px solid rgba(255,255,255,0.1);
            box-shadow: 0 12px 34px rgba(0,0,0,0.2);
            margin-bottom: 1rem;
        }}

        .page-subtitle {{
            margin: 0;
            color: var(--text-secondary);
            line-height: 1.6;
        }}

        .card-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 1rem;
            margin-top: 1rem;
        }}

        .dreamxi-shell {{
            margin-bottom: 1rem;
        }}

        .dreamxi-hero {{
            padding: 1.1rem 1.2rem;
            border-radius: 22px;
            background: linear-gradient(135deg, rgba(233,69,96,0.16), rgba(56,189,248,0.12));
            border: 1px solid rgba(255,255,255,0.1);
            box-shadow: 0 12px 34px rgba(0,0,0,0.22);
        }}

        .dreamxi-pill {{
            display: inline-flex;
            align-items: center;
            padding: 0.35rem 0.65rem;
            border-radius: 999px;
            background: rgba(255,255,255,0.08);
            color: #f8fafc;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.16em;
            text-transform: uppercase;
        }}

        .dreamxi-summary {{
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 20px;
            padding: 1rem 1.1rem;
            margin-bottom: 1rem;
            box-shadow: 0 10px 30px rgba(0,0,0,0.18);
        }}

        .dreamxi-card {{
            background: rgba(255,255,255,0.045);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 18px;
            padding: 1rem;
            box-shadow: 0 10px 28px rgba(0,0,0,0.18);
        }}

        .dreamxi-card h5 {{
            margin: 0.25rem 0 0.32rem 0;
            color: var(--text-primary);
            font-size: 1rem;
            font-weight: 700;
            line-height: 1.3;
        }}

        .dreamxi-card p {{
            margin: 0;
            color: var(--text-secondary);
            font-size: 0.86rem;
            font-weight: 500;
            line-height: 1.45;
        }}

        .dreamxi-role-chip {{
            display: inline-flex;
            align-items: center;
            padding: 0.25rem 0.55rem;
            border-radius: 999px;
            background: rgba(251,191,36,0.12);
            color: #fde68a;
            font-weight: 600;
            font-size: 0.78rem;
        }}

        .feature-card {{
            background: rgba(255,255,255,0.045);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 18px;
            padding: 1rem;
            box-shadow: 0 10px 28px rgba(0,0,0,0.18);
        }}

        .about-shell {{
            max-width: 980px;
            margin: 0 auto;
            text-align: center;
        }}

        .about-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 1rem;
            margin-top: 1rem;
        }}

        .about-card {{
            background: rgba(255,255,255,0.045);
            border: 1px solid rgba(255,255,255,0.08);
            border-radius: 18px;
            padding: 1.1rem;
            box-shadow: 0 10px 28px rgba(0,0,0,0.16);
            text-align: center;
        }}
    
        /* Mobile viewport styling overrides to support left-drawer mode */
        @media (max-width: 768px) {{
            [data-testid="stSidebar"] {{
                width: 300px !important;
                min-width: 300px !important;
                max-width: 300px !important;
            }}
            [data-testid="stMain"] {{
                margin-left: 0 !important;
                width: 100% !important;
            }}
            .ipl-topbar-wrap, .topbar-shell {{
                left: 0 !important;
            }}
            /* Adjust topbar padding slightly on mobile for hamburger spacing */
            .ipl-topbar-wrap {{
                padding: 18px 24px 18px 76px !important;
            }}
        }}
    </style>
    """, unsafe_allow_html=True)
