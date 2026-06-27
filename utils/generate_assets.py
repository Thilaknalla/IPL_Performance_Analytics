import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def create_dirs():
    os.makedirs("assets/logo", exist_ok=True)
    os.makedirs("assets/backgrounds", exist_ok=True)
    os.makedirs("assets/players", exist_ok=True)

# Team colors mapping for gradients
TEAM_COLORS = {
    "Chennai Super Kings": ("#FFD800", "#005CA5"),
    "Mumbai Indians": ("#004BA0", "#D1AB3E"),
    "Royal Challengers Bengaluru": ("#E03535", "#C3A050"),
    "Kolkata Knight Riders": ("#3A225D", "#F5E134"),
    "Sunrisers Hyderabad": ("#FF5B0A", "#1A1A1A"),
    "Rajasthan Royals": ("#EA2D79", "#004B92"),
    "Delhi Capitals": ("#0A50A1", "#DE2129"),
    "Punjab Kings": ("#D71920", "#D9D9D9"),
    "Gujarat Titans": ("#0B1B3D", "#B3985C"),
    "Lucknow Super Giants": ("#0C8C80", "#0B1B3D"),
    "Neutral": ("#1E293B", "#64748B")
}

def hex_to_rgb(hex_str):
    hex_str = hex_str.lstrip('#')
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def draw_gradient(draw, width, height, color1, color2):
    c1 = hex_to_rgb(color1)
    c2 = hex_to_rgb(color2)
    for y in range(height):
        # Linear interpolation
        ratio = y / height
        r = int(c1[0] * (1 - ratio) + c2[0] * ratio)
        g = int(c1[1] * (1 - ratio) + c2[1] * ratio)
        b = int(c1[2] * (1 - ratio) + c2[2] * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b, 255))

def generate_logo():
    print("Generating IPL Logo...")
    img = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Shield shape
    draw.polygon([(200, 20), (350, 80), (320, 320), (200, 380), (80, 320), (50, 80)], fill=(13, 17, 23, 230), outline="#eab308", width=8)
    
    # Draw simple gold lines representing cricket bats crossing
    draw.line([(100, 100), (300, 300)], fill="#eab308", width=12)
    draw.line([(300, 100), (100, 300)], fill="#eab308", width=12)
    
    # Inner gold shield border
    draw.polygon([(200, 40), (330, 90), (300, 300), (200, 350), (100, 300), (70, 90)], outline="#6366f1", width=4)
    
    # Draw cricket ball
    draw.ellipse([(170, 170), (230, 230)], fill="#de2129", outline="#ffffff", width=4)
    # Seam of ball
    draw.arc([(170, 170), (230, 230)], 45, 225, fill="#ffffff", width=2)
    
    img.save("assets/logo/ipl_logo.png")

def generate_stadium():
    print("Generating Stadium Background...")
    # Create a nice semi-transparent dark stadium background
    img = Image.new("RGBA", (1920, 1080), (13, 15, 20, 240))
    draw = ImageDraw.Draw(img)
    
    # Draw light beams from top corners
    for i in range(15):
        # Top-left floodlights
        opacity = int(40 - i * 2.5)
        draw.polygon([(0, 0), (300 + i * 100, 1080), (450 + i * 100, 1080)], fill=(99, 102, 241, opacity))
        
        # Top-right floodlights
        draw.polygon([(1920, 0), (1620 - i * 100, 1080), (1470 - i * 100, 1080)], fill=(99, 102, 241, opacity))
        
    # Draw circles at top-left and top-right representing floodlight arrays (glowing pods)
    for x_center in [100, 1820]:
        for glow_radius in range(40, 5, -5):
            draw.ellipse([(x_center - glow_radius, 50 - glow_radius), (x_center + glow_radius, 50 + glow_radius)], fill=(255, 255, 255, int(10 + glow_radius * 2)))
            
    # Green pitch outline at bottom
    draw.ellipse([(360, 800), (1560, 1400)], fill=(12, 60, 30, 80), outline=(56, 189, 248, 50), width=4)
    img.save("assets/backgrounds/stadium.png")

def generate_trophy():
    print("Generating Trophy Asset...")
    img = Image.new("RGBA", (500, 500), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Base
    draw.rectangle([(150, 420), (350, 460)], fill="#334155", outline="#eab308", width=4)
    draw.polygon([(180, 420), (220, 360), (280, 360), (320, 420)], fill="#1e293b", outline="#eab308", width=4)
    
    # Stem / Pillar
    draw.rectangle([(230, 200), (270, 360)], fill="#eab308", outline="#ffffff", width=2)
    
    # Main Cup
    draw.ellipse([(160, 100), (340, 260)], fill="#eab308", outline="#ffffff", width=4)
    # Cut top off cup
    draw.rectangle([(160, 50), (340, 140)], fill=(0, 0, 0, 0))
    draw.line([(165, 140), (335, 140)], fill="#ffffff", width=6)
    
    # Handles
    draw.arc([(120, 120), (200, 240)], 90, 270, fill="#eab308", width=12)
    draw.arc([(300, 120), (380, 240)], 270, 90, fill="#eab308", width=12)
    
    # Crown/Top dome
    draw.ellipse([(210, 120), (290, 160)], fill="#eab308", outline="#ffffff", width=2)
    draw.polygon([(240, 120), (250, 90), (260, 120)], fill="#eab308")
    
    img.save("assets/backgrounds/trophy.png")

def generate_cricket_ground():
    print("Generating Cricket Ground Asset...")
    img = Image.new("RGBA", (600, 600), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Outfield
    draw.ellipse([(30, 30), (570, 570)], fill=(21, 128, 61, 80), outline=(22, 163, 74, 180), width=6)
    
    # 30-Yard Circle
    draw.ellipse([(150, 150), (450, 450)], outline=(255, 255, 255, 100), width=3)
    
    # Pitch in center
    draw.rectangle([(280, 240), (320, 360)], fill="#ca8a04", outline="#ffffff", width=2)
    
    # Creases
    draw.line([(280, 260), (320, 260)], fill="#ffffff", width=2)
    draw.line([(280, 340), (320, 340)], fill="#ffffff", width=2)
    
    # Wickets
    draw.line([(292, 255), (308, 255)], fill="#ef4444", width=3)
    draw.line([(292, 345), (308, 345)], fill="#ef4444", width=3)
    
    img.save("assets/backgrounds/cricket_ground.png")

def generate_player_card(player_name, team_name, role):
    # Determine colors
    colors = TEAM_COLORS.get(team_name, TEAM_COLORS["Neutral"])
    
    # Create card base (300 x 300)
    card = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    draw = ImageDraw.Draw(card)
    
    # Draw rounded gradient card
    # Pillow doesn't do rounded gradient directly, so we draw a normal gradient on a mask
    mask = Image.new("L", (300, 300), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([(10, 10), (290, 290)], radius=20, fill=255)
    
    # Draw linear gradient
    gradient_img = Image.new("RGBA", (300, 300))
    grad_draw = ImageDraw.Draw(gradient_img)
    draw_gradient(grad_draw, 300, 300, colors[0], colors[1])
    
    # Paste gradient with mask
    card.paste(gradient_img, (0, 0), mask=mask)
    
    # Add shiny overlay diagonal line
    overlay = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    ol_draw = ImageDraw.Draw(overlay)
    ol_draw.polygon([(0, 0), (120, 0), (0, 120)], fill=(255, 255, 255, 25))
    ol_draw.polygon([(180, 300), (300, 300), (300, 180)], fill=(255, 255, 255, 25))
    card.alpha_composite(overlay)
    
    # Outer gold card border
    draw.rounded_rectangle([(10, 10), (290, 290)], radius=20, outline="#eab308", width=4)
    
    # Inner thin border
    draw.rounded_rectangle([(16, 16), (284, 284)], radius=16, outline="#ffffff", width=1)
    
    # Render player details
    # Draw initials as big avatar in center
    parts = player_name.split()
    initials = "".join([p[0] for p in parts if p[0].isupper()])[:3]
    if not initials:
        initials = player_name[:2].upper()
        
    # Draw a stylized glowing sphere behind initials
    draw.ellipse([(100, 80), (200, 180)], fill=(255, 255, 255, 30), outline=(255, 255, 255, 70), width=2)
    
    # Draw initials text (Using default font scaled up by drawing curves, or text with default font)
    # Since default PIL font is tiny, we can draw initials using shapes or use text. To make it legible,
    # we draw the text. But to make initials look big without a custom font, we can draw them with lines/polygons
    # or just try loading the default font. To ensure it looks amazing, we will write initials in the center.
    try:
        # Load a default system font if possible, else fallback
        font = ImageFont.load_default()
    except IOError:
        font = None
        
    # Draw initials inside avatar circle (we will draw a big clean graphic text)
    # To make initials big without font file, let's draw them using lines or simple font
    # Actually, we can load a true type font. Streamlit usually runs on systems with Arial or similar.
    # Let's try loading common fonts:
    font_loaded = False
    for font_path in ["arial.ttf", "calibri.ttf", "Helvetica.ttf", "times.ttf", "LiberationSans-Regular.ttf"]:
        try:
            # Try to load font size 48
            font = ImageFont.truetype(font_path, 48)
            font_loaded = True
            break
        except Exception:
            continue
            
    if not font_loaded:
        font = ImageFont.load_default()
        
    # Draw Initials
    # We will center the initials inside the circle
    # With pillow 10+, getlength or textbbox is preferred
    draw.text((150, 130), initials, fill="#ffffff", font=font, anchor="mm")
    
    # Draw Player Name and Details at bottom
    name_font = None
    for font_path in ["arial.ttf", "Helvetica.ttf", "calibri.ttf"]:
        try:
            name_font = ImageFont.truetype(font_path, 20)
            role_font = ImageFont.truetype(font_path, 12)
            break
        except Exception:
            continue
            
    if not name_font:
        name_font = ImageFont.load_default()
        role_font = ImageFont.load_default()
        
    # Player Name
    draw.text((150, 220), player_name, fill="#ffffff", font=name_font, anchor="mm")
    
    # Team & Role (e.g. "RCB | Batter")
    team_abbrev = "".join([word[0] for word in team_name.split() if word[0].isupper()]) if team_name != "Neutral" else "ALL"
    details_str = f"{team_abbrev} • {role}"
    draw.text((150, 250), details_str, fill="#f1f5f9", font=role_font, anchor="mm")
    
    # Save the card
    file_name = player_name.lower().replace(" ", "_").replace(".", "") + ".png"
    card.save(f"assets/players/{file_name}")

def generate_all_players():
    print("Generating custom player cards...")
    # List of players from generate_data.py
    players = [
        {"name": "Virat Kohli", "role": "Batter", "team": "Royal Challengers Bengaluru"},
        {"name": "MS Dhoni", "role": "Wicketkeeper-Batter", "team": "Chennai Super Kings"},
        {"name": "Rohit Sharma", "role": "Batter", "team": "Mumbai Indians"},
        {"name": "Jasprit Bumrah", "role": "Bowler", "team": "Mumbai Indians"},
        {"name": "Hardik Pandya", "role": "All-rounder", "team": "Mumbai Indians"},
        {"name": "AB de Villiers", "role": "Batter", "team": "Royal Challengers Bengaluru"},
        {"name": "Suresh Raina", "role": "Batter", "team": "Chennai Super Kings"},
        {"name": "KL Rahul", "role": "Wicketkeeper-Batter", "team": "Lucknow Super Giants"},
        {"name": "David Warner", "role": "Batter", "team": "Delhi Capitals"},
        {"name": "Andre Russell", "role": "All-rounder", "team": "Kolkata Knight Riders"},
        {"name": "Shubman Gill", "role": "Batter", "team": "Gujarat Titans"},
        {"name": "Rashid Khan", "role": "Bowler", "team": "Gujarat Titans"},
        {"name": "Yuzvendra Chahal", "role": "Bowler", "team": "Rajasthan Royals"},
        {"name": "Jos Buttler", "role": "Wicketkeeper-Batter", "team": "Rajasthan Royals"},
        {"name": "Sunil Narine", "role": "All-rounder", "team": "Kolkata Knight Riders"},
        {"name": "Rishabh Pant", "role": "Wicketkeeper-Batter", "team": "Delhi Capitals"},
        {"name": "Suryakumar Yadav", "role": "Batter", "team": "Mumbai Indians"},
        {"name": "Ruturaj Gaikwad", "role": "Batter", "team": "Chennai Super Kings"},
        {"name": "Ravindra Jadeja", "role": "All-rounder", "team": "Chennai Super Kings"},
        {"name": "Nicholas Pooran", "role": "Wicketkeeper-Batter", "team": "Lucknow Super Giants"},
        {"name": "Heinrich Klaasen", "role": "Wicketkeeper-Batter", "team": "Sunrisers Hyderabad"},
        {"name": "Travis Head", "role": "Batter", "team": "Sunrisers Hyderabad"},
        {"name": "Pat Cummins", "role": "Bowler", "team": "Sunrisers Hyderabad"},
        {"name": "Sanju Samson", "role": "Wicketkeeper-Batter", "team": "Rajasthan Royals"},
        {"name": "Shreyas Iyer", "role": "Batter", "team": "Kolkata Knight Riders"}
    ]
    
    # Generic lists
    generic_batters = ["G. Gambhir", "S. Dhawan", "RV Uthappa", "KD Karthik", "AM Rahane", "AT Rayudu", "YK Pathan", "MK Pandey", "V Sehwag"]
    generic_bowlers = ["SL Malinga", "SP Narine", "A Mishra", "PP Chawla", "DJ Bravo", "B Kumar", "R Ashwin", "UT Yadav", "Sandeep Sharma"]
    
    # Add generic players with randomized teams
    import random
    random.seed(42)
    teams_list = list(TEAM_COLORS.keys())
    if "Neutral" in teams_list: teams_list.remove("Neutral")
    
    for gb in generic_batters:
        players.append({"name": gb, "role": "Batter", "team": random.choice(teams_list)})
        
    for gb in generic_bowlers:
        players.append({"name": gb, "role": "Bowler", "team": random.choice(teams_list)})
        
    for p in players:
        generate_player_card(p["name"], p["team"], p["role"])
    
    print(f"Successfully generated {len(players)} player cards.")

if __name__ == "__main__":
    create_dirs()
    generate_logo()
    generate_stadium()
    generate_trophy()
    generate_cricket_ground()
    generate_all_players()
    print("Asset generation complete!")
