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


def inject_custom_css(page_name="Dashboard"):
    """
    Injects premium dark glassmorphism styling, refined motion, and a
    sidebar navigation experience that feels polished and modern.
    """
    if page_name == "Venue Analytics":
        bg_path = "assets/backgrounds/stadium.png"
    else:
        bg_path = "assets/backgrounds/cricket_ground.png"

    bg_b64 = get_base64_image(bg_path)
    bg_style = ""
    if bg_b64:
        bg_style = f"url('data:image/png;base64,{bg_b64}')"
    else:
        if page_name == "Venue Analytics":
            bg_style = "url('https://images.unsplash.com/photo-1540747737956-378724044282?q=80&w=1600&auto=format&fit=crop')"
        else:
            bg_style = "url('https://images.unsplash.com/photo-1508098682722-e99c43a406b2?q=80&w=1600&auto=format&fit=crop')"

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
        }}

        html, body {{
            font-family: 'Outfit', sans-serif;
            background: var(--bg-dark);
            color: var(--text-primary);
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

        [data-testid="stSidebar"] {{
            
            position: sticky !important;
            top: 0 !important;
            height: 100vh !important;
            max-height: 100vh !important;
            background: linear-gradient(180deg, rgba(7, 10, 17, 0.98) 0%, rgba(14, 19, 28, 0.97) 100%) !important;
            backdrop-filter: blur(24px);
            border-right: 1px solid var(--border-glass);
            box-shadow: 24px 0 60px rgba(0, 0, 0, 0.35);
            z-index: 1000;
            overflow-y: auto;
        }}

        .topbar-shell {{
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            z-index: 2200;
            padding: 0.6rem 1rem 0.7rem 1rem;
            margin-bottom: 0;
            background: rgba(6, 7, 12, 0.94);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border-bottom: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0 10px 30px rgba(0,0,0,0.28);
            transition: background 0.25s ease;
        }}

        .topbar-shell::before {{
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 2px;
            background: #000000;
            z-index: 2300;
            pointer-events: none;
        }}

        .topbar-shell [data-testid="stHorizontalBlock"] {{
            align-items: center;
            width: 100%;
            
        }}

        .topbar-toggle-wrap {{
            display: flex;
            align-items: center;
            justify-content: center;
            min-height: 54px;
        }}

        .page-header-pill {{
            width: 100%;
            display: inline-flex;
            justify-content: center;
            align-items: center;
            gap: 0.65rem;
            padding: 0.9rem 1.15rem;
            border-radius: 999px;
            background: linear-gradient(90deg, rgba(233,69,96,0.22), rgba(56,189,248,0.16));
            border: 1px solid rgba(255,255,255,0.12);
            box-shadow: 0 10px 28px rgba(0,0,0,0.22);
            color: var(--text-primary);
            font-weight: 800;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            font-size: 0.95rem;
            backdrop-filter: blur(16px);
            min-height: 54px;
            white-space: nowrap;
            overflow: hidden;
        }}

        .page-header-pill-inline {{
            width: 100%;
            max-width: 100%;
            justify-content: center;
            margin-left: 0;
        }}

        .topbar-shell .stButton > button {{
            width: 52px !important;
            min-width: 52px !important;
            height: 52px !important;
            padding: 0 !important;
            border-radius: 50% !important;
            display: grid !important;
            place-items: center !important;
            background: rgba(255,255,255,0.08) !important;
            border: 1px solid rgba(255,255,255,0.13) !important;
            box-shadow: 0 8px 20px rgba(0,0,0,0.22) !important;
            font-size: 1.15rem !important;
            line-height: 1 !important;
            color: var(--text-primary) !important;
            position: relative !important;
            top: 0 !important;
            z-index: 1700 !important;
        }}

        .topbar-shell .stButton > button:hover {{
            transform: none !important;
            box-shadow: 0 8px 18px rgba(233,69,96,0.16) !important;
        }}

        [data-testid="stMainBlockContainer"] {{
            padding-top: 0.5rem !important;
        }}

        .sidebar-brand {{
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.75rem 0.5rem 1rem;
            border-bottom: 1px solid rgba(255,255,255,0.08);
            margin-bottom: 1rem;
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
        }}

        .sidebar-subtitle {{
            font-size: 0.7rem;
            color: var(--text-muted);
            letter-spacing: 0.24em;
            text-transform: uppercase;
        }}

        .sidebar-close-btn {{
            width: 100%;
            border: 1px solid rgba(255,255,255,0.08);
            background: rgba(255,255,255,0.03);
            color: var(--text-secondary);
            border-radius: 12px;
            padding: 0.6rem 0.8rem;
            margin-bottom: 0.8rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.25s ease;
        }}

        .sidebar-close-btn:hover {{
            background: rgba(233,69,96,0.16);
            color: var(--text-primary);
            border-color: rgba(233,69,96,0.28);
        }}

        .sidebar-nav-label {{
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.24em;
            color: var(--text-muted);
            margin: 0.2rem 0 0.5rem 0.35rem;
        }}

        .stSidebar .stButton > button {{
            width: 100% !important;
            min-height: 50px !important;
            display: flex !important;
            align-items: center !important;
            justify-content: flex-start !important;
            gap: 0.7rem !important;
            background: rgba(255,255,255,0.03) !important;
            border: 1px solid rgba(255,255,255,0.06) !important;
            color: var(--text-secondary) !important;
            text-align: left !important;
            padding: 0.8rem 0.95rem !important;
            border-radius: 14px !important;
            font-size: 0.92rem !important;
            font-weight: 600 !important;
            margin: 0.18rem 0 !important;
            transition: all 0.25s ease !important;
            box-shadow: none !important;
            white-space: nowrap !important;
        }}

        .stSidebar .stButton > button:hover {{
            background: linear-gradient(90deg, rgba(233,69,96,0.16), rgba(56,189,248,0.08)) !important;
            border-color: rgba(233,69,96,0.28) !important;
            color: var(--text-primary) !important;
            transform: translateX(2px);
            box-shadow: 0 10px 24px rgba(233,69,96,0.12) !important;
        }}

        .stSidebar .stButton > button[kind="primary"] {{
            background: linear-gradient(90deg, rgba(233,69,96,0.18), rgba(56,189,248,0.10)) !important;
            border-color: rgba(233,69,96,0.26) !important;
            color: var(--text-primary) !important;
            box-shadow: inset 0 0 0 1px rgba(255,255,255,0.05), 0 10px 24px rgba(233,69,96,0.12) !important;
            position: relative;
        }}

        .stSidebar .stButton > button[kind="primary"]::before {{
            content: "";
            position: absolute;
            left: 0;
            top: 0;
            bottom: 0;
            width: 100%;
            background: linear-gradient(90deg, rgba(244,63,94,0.22), rgba(56,189,248,0.14));
            border-radius: 14px;
            z-index: -1;
        }}

        .stSidebar .stButton > button[kind="secondary"] {{
            background: rgba(255,255,255,0.03) !important;
            color: var(--text-secondary) !important;
            border-color: rgba(255,255,255,0.06) !important;
        }}

        .stSidebar .stButton > button:focus {{
            outline: none !important;
            box-shadow: 0 0 0 2px rgba(233,69,96,0.24) !important;
        }}

        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}

        .fade-in {{
            animation: fadeIn 0.75s cubic-bezier(0.4, 0, 0.2, 1) forwards;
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
    </style>
    """, unsafe_allow_html=True)



