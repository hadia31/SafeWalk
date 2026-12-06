import os
os.environ["VPYTHON_PORT"] = "8080"
from vpython import *
import random, math, csv, time, json, urllib.request, urllib.parse
from datetime import datetime


os.environ["VPYTHON_PORT"] = "8080"
random.seed(12)

SCALE_M = 25
WALK_SPEED_MPM = 83
STEP = 0.4
AUTO_STEP = 0.12

WEIGHTS = {"lights": 0.30, "crowd": 0.25, "road": 0.20,
           "shops": 0.15, "incidents": 0.10}

def V(x, z, y=0):
    return vector(x, y, z)

START = V(-14, 14)
DEST = V(14, -14)

ROUTES = {
    "SAFE": {
        "name": "Green Route - Well-Lit Commercial Main Road",
        "col": color.green,
        "pts": [V(-14, 14), V(-14, -14), V(14, -14)],
        "data": [
            {"lights": 9, "crowd": 8, "road": 10, "shops": 9, "incidents": 9},
            {"lights": 9, "crowd": 8, "road": 10, "shops": 9, "incidents": 9},
        ],
    },
    "RISKY": {
        "name": "Red Route - Unlit Deserted Back Alley",
        "col": color.red,
        "pts": [V(-14, 14), V(-2, 6), V(2, -6), V(14, -14)],
        "data": [
            {"lights": 6, "crowd": 5, "road": 5, "shops": 4, "incidents": 6},
            {"lights": 2, "crowd": 1, "road": 1, "shops": 1, "incidents": 3},
            {"lights": 4, "crowd": 3, "road": 4, "shops": 3, "incidents": 5},
        ],
    },
}
RISKY_ZONES = [(V(0, 0), 5.0)]

def seg_score(f):
    return sum(f[k] * w for k, w in WEIGHTS.items()) * 10

for _r in ROUTES.values():
    total, weighted = 0, 0
    for i, f in enumerate(_r["data"]):
        L = mag(_r["pts"][i + 1] - _r["pts"][i])
        total += L
        weighted += L * seg_score(f)
    _r["len"] = total
    _r["score"] = weighted / total
    _r["dist_m"] = total * SCALE_M
    _r["time_min"] = _r["dist_m"] / WALK_SPEED_MPM

custom_start_name = "Start Point"
custom_dest_name = "Destination"

def update_map_link():
    s = urllib.parse.quote(custom_start_name if custom_start_name != "Start Point" else "")
    d = urllib.parse.quote(custom_dest_name if custom_dest_name != "Destination" else "")
    local_url = "http://127.0.0.1" + f":5000/?start={s}&dest={d}"
    scene.title = ""
    scene.append_to_title(
        "<div style='background:linear-gradient(90deg, #0f172a, #1e293b); color:#f8fafc; padding:10px 22px; display:flex; align-items:center; justify-content:space-between; font-family:Segoe UI, sans-serif; border-bottom:2px solid #38bdf8; width:1310px;'>"
        "<div style='display:flex; gap:22px; align-items:center; font-size:14px;'>"
        "<b style='color:#38bdf8; font-size:18px;'>SafeWalk 3D</b>"
        "<span style='background:#0284c7; color:white; padding:4px 12px; border-radius:14px; font-weight:600;'>3D Simulation</span>"
        f"<a href='{local_url}' target='_blank' style='color:#38bdf8; text-decoration:none; font-weight:600; border:1px solid #38bdf8; padding:4px 12px; border-radius:14px;'>View This Route on Live Map</a>"
        "</div>"
        "<div style='color:#cbd5e1; font-size:12px;'>"
        "<b>Tip:</b> Move finger on touchpad for 360 view | Scroll to Zoom | Press <b>Space</b> to Walk"
        "</div>"
        "</div>"
    )

update_map_link()

scene.width = 1340
scene.height = 490
scene.background = vector(0.32, 0.72, 0.96)
scene.ambient = color.gray(0.55)
scene.userspin = True
scene.userzoom = True

def seg_box(a, b, width, h, y, col, opac=1):
    d = b - a
    return box(pos=(a + b) / 2 + vector(0, y, 0), axis=d, length=mag(d),
               height=h, width=width, color=col, opacity=opac)

def tag(txt, pos, h=10, bg=color.black):
    return label(pos=pos, text=txt, height=h, color=color.white,
                 background=bg, opacity=0.82, box=True, line=True)

def dist_seg(p, a, b):
    ab = b - a
    t = max(0, min(1, dot(p - a, ab) / dot(ab, ab)))
    return mag(p - (a + ab * t))

def dist_to_roads(p):
    best = 999
    for r in ROUTES.values():
        for i in range(len(r["pts"]) - 1):
            best = min(best, dist_seg(p, r["pts"][i], r["pts"][i + 1]))
    return best

box(pos=vector(0, -0.25, 0), size=vector(48, 0.5, 48), color=vector(0.13, 0.58, 0.24))

safe_pts = ROUTES["SAFE"]["pts"]
for i in range(len(safe_pts) - 1):
    seg_box(safe_pts[i], safe_pts[i + 1], 4.6, 0.08, 0.02, color.gray(0.65))
    seg_box(safe_pts[i], safe_pts[i + 1], 3.2, 0.06, 0.05, color.gray(0.22))

for p in safe_pts:
    box(pos=p + vector(0, 0.02, 0), size=vector(4.6, 0.08, 4.6), color=color.gray(0.65))
    box(pos=p + vector(0, 0.05, 0), size=vector(3.2, 0.06, 3.2), color=color.gray(0.22))

for z_off in [-1.2, -0.4, 0.4, 1.2]:
    box(pos=V(-14 + z_off, 11.5, 0.09), size=vector(0.35, 0.02, 1.6), color=color.white)
    box(pos=V(11.5, -14 + z_off, 0.09), size=vector(1.6, 0.02, 0.35), color=color.white)

risky_pts = ROUTES["RISKY"]["pts"]
for i in range(len(risky_pts) - 1):
    seg_box(risky_pts[i], risky_pts[i + 1], 1.5, 0.05, 0.04, color.gray(0.14))

for i in range(len(safe_pts) - 1):
    a, b = safe_pts[i], safe_pts[i + 1]
    n = int(mag(b - a) // 3)
    d = norm(b - a)
    for k in range(n):
        s = a + d * (k * 3 + 1)
        seg_box(s, s + d * 1.3, 0.14, 0.03, 0.09, color.white)

for r in ROUTES.values():
    r["objs"] = [seg_box(r["pts"][i], r["pts"][i + 1], 0.5, 0.06, 0.14, r["col"])
                 for i in range(len(r["pts"]) - 1)]

cylinder(pos=V(0, 0.06, 0), axis=vector(0, 0.04, 0), radius=5.0, color=color.red, opacity=0.22)
risky_pulse_ring = ring(pos=V(0, 0.12, 0), axis=vector(0, 1, 0), radius=3.5, thickness=0.15, color=color.red)
bulbs = []
for i in range(len(safe_pts) - 1):
    a, b = safe_pts[i], safe_pts[i + 1]
    d = norm(b - a)
    perp = vector(-d.z, 0, d.x)
    if dot(perp, a) < 0:
        perp = -perp
    for k in range(1, int(mag(b - a)), 4):
        p = a + d * k + perp * 2.1
        cylinder(pos=p, axis=vector(0, 3.4, 0), radius=0.07, color=color.gray(0.15))
        box(pos=p + vector(0, 3.4, 0) - perp * 0.35, size=vector(0.8 if perp.x != 0 else 0.1, 0.08, 0.8 if perp.z != 0 else 0.1), color=color.gray(0.15))
        bulbs.append(sphere(pos=p + vector(0, 3.3, 0) - perp * 0.65, radius=0.22, color=color.gray(0.7)))

windows_list = []

def make_realistic_building(pos_xz, w, depth, h, wall_col, is_commercial=True):
    box(pos=pos_xz + vector(0, h / 2, 0), size=vector(w, h, depth), color=wall_col)
    box(pos=pos_xz + vector(0, h + 0.15, 0), size=vector(w + 0.25, 0.3, depth + 0.25), color=wall_col * 0.7)
    box(pos=pos_xz + vector(0, 0.6, depth / 2 + 0.03), size=vector(0.8, 1.2, 0.08), color=vector(0.2, 0.12, 0.05))
    if is_commercial:
        box(pos=pos_xz + vector(0, 1.45, depth / 2 + 0.35), size=vector(w * 0.85, 0.15, 0.7), color=random.choice([color.red, color.orange, color.blue]))
    floors = int(h // 1.3)
    for fl in range(1, floors):
        wy = fl * 1.25 + 0.5
        for wx in [-w * 0.26, w * 0.26]:
            w_col = vector(0.85, 0.95, 1.0) if is_commercial else vector(0.25, 0.3, 0.35)
            w1 = box(pos=pos_xz + vector(wx, wy, depth / 2 + 0.03), size=vector(0.65, 0.65, 0.06), color=w_col)
            w2 = box(pos=pos_xz + vector(wx, wy, -depth / 2 - 0.03), size=vector(0.65, 0.65, 0.06), color=w_col)
            if is_commercial:
                windows_list.extend([w1, w2])

commercial_colors = [
    vector(0.95, 0.76, 0.55),
    vector(0.68, 0.85, 0.95),
    vector(0.94, 0.62, 0.52),
    vector(0.85, 0.90, 0.78),
]
for i in range(len(safe_pts) - 1):
    a, b = safe_pts[i], safe_pts[i + 1]
    d = norm(b - a)
    perp = vector(-d.z, 0, d.x)
    if dot(perp, a) < 0:
        perp = -perp
    for k in range(1, int(mag(b - a)) - 1, 5):
        h = random.uniform(4.2, 7.5)
        make_realistic_building(a + d * k + perp * 5.2, 3.6, 3.6, h, random.choice(commercial_colors), is_commercial=True)

for i in range(len(risky_pts) - 1):
    a, b = risky_pts[i], risky_pts[i + 1]
    d = norm(b - a)
    perp = vector(-d.z, 0, d.x)
    for k in range(3, int(mag(b - a)) - 2, 5):
        for side in (-1, 1):
            h = random.uniform(3.5, 5.8)
            make_realistic_building(a + d * k + perp * side * 2.8, 2.3, 2.3, h, color.gray(random.uniform(0.28, 0.38)), is_commercial=False)

for _ in range(34):
    p = V(random.uniform(-21, 21), random.uniform(-21, 21))
    if dist_to_roads(p) < 6.5 or mag(p) < 8:
        continue
    cylinder(pos=p, axis=vector(0, 2.1, 0), radius=0.22, color=vector(0.38, 0.22, 0.1))
    sphere(pos=p + vector(0, 2.5, 0), radius=1.1, color=vector(0.14, 0.45, 0.15))
    sphere(pos=p + vector(0.4, 3.1, 0.3), radius=0.8, color=vector(0.20, 0.55, 0.2))

cctv_leds = []
for cx, cz in [(-12, -3), (-3, -12)]:
    cylinder(pos=V(cx, cz), axis=vector(0, 3.6, 0), radius=0.1, color=color.black)
    box(pos=V(cx, cz, 3.7), size=vector(0.9, 0.4, 0.4), color=color.white)
    cctv_leds.append(sphere(pos=V(cx + 0.5, cz, 3.7), radius=0.16, color=color.cyan))

box(pos=V(-11.2, 6, 1.3), size=vector(1.6, 2.6, 1.6), color=color.white)
box(pos=V(-11.2, 6, 2.7), size=vector(1.9, 0.45, 1.9), color=color.red)

start_tag = tag("START POINT", START + vector(-1.5, 5.2, 1.5), 11, color.blue)
dest_tag = tag("DESTINATION", DEST + vector(1.5, 5.5, -1.5), 11, color.green * 0.7)

tag("COMMERCIAL MAIN ROAD", V(-15, -4, 6.8), 10)
tag("UNLIT ALLEY", V(2, 4, 4.8), 10)
tag("RISKY ZONE", V(0, -1, 7.2), 10, color.red * 0.8)
tag("SOS BOOTH", V(-10.2, 6, 3.6), 9)
tag("CCTV", V(-12, -3, 4.8), 9)

car1 = box(pos=V(-14.7, 10, 0.45), size=vector(1.1, 0.55, 2.1), color=color.yellow)
car1_roof = box(pos=V(-14.7, 10, 0.88), size=vector(0.9, 0.38, 1.1), color=color.white)
car2 = box(pos=V(8, -14.7, 0.45), size=vector(2.1, 0.55, 1.1), color=color.cyan)
car2_roof = box(pos=V(8, -14.7, 0.88), size=vector(1.1, 0.38, 0.9), color=color.white)

walker = cylinder(pos=START, axis=vector(0, 1.5, 0), radius=0.42, color=color.red)
head = sphere(pos=START + vector(0, 1.85, 0), radius=0.36, color=color.white)
sos_ring = ring(pos=START + vector(0, 0.2, 0), axis=vector(0, 1, 0), radius=1.2,
                thickness=0.14, color=color.red, visible=False)

selected = "SAFE"
travel_mode = "WALK"
auto_walk = False
night_mode = False
rain_mode = False
sos_active = False
top_view = False
follow_cam = False
wp_idx = 0

real_dist_km = None
real_drive_min = None

cam_yaw = 0.65
cam_pitch = 0.78
cam_dist = 35.0
free_look = True
last_mouse = None

def apply_orbit_camera():
    if top_view:
        return
    target = (walker.pos + vector(0, 1.5, 0)) if follow_cam else vector(-1, 0.5, 1)
    r = 14.0 if follow_cam else cam_dist
    cx = target.x + r * math.cos(cam_pitch) * math.sin(cam_yaw)
    cy = target.y + r * math.sin(cam_pitch)
    cz = target.z + r * math.cos(cam_pitch) * math.cos(cam_yaw)
    scene.camera.pos = vector(cx, cy, cz)
    scene.camera.axis = target - scene.camera.pos

apply_orbit_camera()
def format_duration(total_mins):
    total_mins = max(1, round(total_mins))
    hrs = total_mins // 60
    mins = total_mins % 60
    if hrs >= 24:
        return f"{hrs // 24} day {hrs % 24} hr"
    elif hrs > 0:
        return f"{hrs} hr {mins} min"
    return f"{mins} min"

def fetch_real_distance():
    global real_dist_km, real_drive_min
    if custom_start_name == "Start Point" or custom_dest_name == "Destination":
        return
    try:
        def get_coords(place):
            host = "photon.komoot" + ".io"
            url = "https://" + host + "/api/?q=" + urllib.parse.quote(place + " Pakistan") + "&limit=1"
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=5) as r:
                data = json.loads(r.read().decode())
                if data.get("features"):
                    c = data["features"][0]["geometry"]["coordinates"]
                    return c[0], c[1]
            return None

        c1 = get_coords(custom_start_name)
        c2 = get_coords(custom_dest_name)
        if c1 and c2:
            osrm_host = "router.project-osrm" + ".org"
            osrm_url = f"https://{osrm_host}/route/v1/driving/{c1[0]},{c1[1]};{c2[0]},{c2[1]}?overview=false"
            req = urllib.request.Request(osrm_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=5) as r:
                rdata = json.loads(r.read().decode())
                if rdata.get("routes"):
                    dist_m = rdata["routes"][0]["distance"]
                    dur_s = rdata["routes"][0]["duration"]
                    real_dist_km = round(dist_m / 1000, 1)
                    real_drive_min = round(dur_s / 60)
    except Exception as e:
        print("Route fetch error:", e)

drops = [cylinder(pos=V(random.uniform(-20, 20), random.uniform(-20, 20), random.uniform(1, 14)),
                  axis=vector(0, -0.6, 0), radius=0.03, color=color.cyan, visible=False)
         for _ in range(100)]

scene.append_to_caption("\n<div style='background:#f8fafc; color:#0f172a; padding:12px 16px; border-radius:10px; border:1px solid #cbd5e1; font-family:Segoe UI, sans-serif; width:1310px;'>")
scene.append_to_caption("<b>1. Custom Locations (Type & Press Enter):</b> &nbsp; Start: ")
def on_start_input(inp):
    global custom_start_name
    if inp.text.strip():
        custom_start_name = inp.text.strip()
        start_tag.text = "START: " + custom_start_name.upper()
        fetch_real_distance()
        update_map_link()
        update_hud()
winput(bind=on_start_input, prompt="e.g. Rawalpindi")

scene.append_to_caption(" &nbsp;&nbsp; Destination: ")
def on_dest_input(inp):
    global custom_dest_name
    if inp.text.strip():
        custom_dest_name = inp.text.strip()
        dest_tag.text = "DEST: " + custom_dest_name.upper()
        fetch_real_distance()
        update_map_link()
        update_hud()
winput(bind=on_dest_input, prompt="e.g. Kahuta")

scene.append_to_caption(" &nbsp;&nbsp;&nbsp; <b>2. Travel Mode:</b> ")
def set_travel_mode(m):
    global travel_mode, AUTO_STEP
    travel_mode = m
    if m == "WALK":
        AUTO_STEP = 0.12
        walker.color = color.red
    elif m == "BIKE":
        AUTO_STEP = 0.28
        walker.color = color.orange
    elif m == "CAR":
        AUTO_STEP = 0.45
        walker.color = color.cyan
    update_hud()

button(text="Walk", bind=lambda: set_travel_mode("WALK"))
scene.append_to_caption(" ")
button(text="Bike", bind=lambda: set_travel_mode("BIKE"))
scene.append_to_caption(" ")
button(text="Car", bind=lambda: set_travel_mode("CAR"))

scene.append_to_caption("<br><br><b>3. Controls:</b> ")

def select_route(mode):
    global selected, wp_idx
    selected = mode
    wp_idx = 0
    for k, r in ROUTES.items():
        for obj in r["objs"]:
            obj.opacity = 1.0 if k == mode else 0.25
    update_hud()

button(text="1: Safe Route", bind=lambda: select_route("SAFE"))
scene.append_to_caption(" ")
button(text="2: Risky Route", bind=lambda: select_route("RISKY"))
scene.append_to_caption(" ")

def toggle_walk():
    global auto_walk
    auto_walk = not auto_walk
button(text="Space: Auto-Move", bind=toggle_walk)
scene.append_to_caption(" ")

def toggle_freelook():
    global free_look, last_mouse
    free_look = not free_look
    last_mouse = None
button(text="F: 360 Finger Orbit", bind=toggle_freelook)
scene.append_to_caption(" ")

def toggle_follow():
    global follow_cam, top_view
    follow_cam = not follow_cam
    top_view = False
    apply_orbit_camera()
button(text="C: Follow Cam", bind=toggle_follow)
scene.append_to_caption(" ")

def toggle_view():
    global top_view, follow_cam
    top_view = not top_view
    follow_cam = False
    if top_view:
        scene.camera.pos = vector(0, 42, 0.1)
        scene.camera.axis = vector(0, -42, -0.1)
    else:
        apply_orbit_camera()
button(text="M: 2D/3D", bind=toggle_view)
scene.append_to_caption(" ")

def toggle_night():
    global night_mode
    night_mode = not night_mode
    scene.background = vector(0.03, 0.05, 0.12) if night_mode else vector(0.32, 0.72, 0.96)
    scene.ambient = color.gray(0.20 if night_mode else 0.55)
    for b in bulbs:
        b.color = color.yellow if night_mode else color.gray(0.7)
    for w in windows_list:
        w.color = vector(1.0, 0.9, 0.45) if night_mode else vector(0.85, 0.95, 1.0)
button(text="N: Night Mode", bind=toggle_night)
scene.append_to_caption(" ")

def toggle_rain():
    global rain_mode
    rain_mode = not rain_mode
    for d in drops:
        d.visible = rain_mode
button(text="R: Rain", bind=toggle_rain)
scene.append_to_caption(" ")

def reset_trip():
    global wp_idx, auto_walk, sos_active, follow_cam, cam_yaw, cam_pitch, real_dist_km, real_drive_min, custom_start_name, custom_dest_name
    wp_idx = 0
    auto_walk = False
    sos_active = False
    follow_cam = False
    sos_ring.visible = False
    real_dist_km = None
    real_drive_min = None
    custom_start_name = "Start Point"
    custom_dest_name = "Destination"
    start_tag.text = "START POINT"
    dest_tag.text = "DESTINATION"
    walker.pos = START
    head.pos = START + vector(0, 1.85, 0)
    cam_yaw = 0.65
    cam_pitch = 0.78
    apply_orbit_camera()
    update_map_link()
    update_hud()
button(text="X: Reset", bind=reset_trip)
scene.append_to_caption(" ")

def trigger_sos():
    global sos_active
    sos_active = not sos_active
    sos_ring.visible = sos_active
    if sos_active:
        with open("sos_log.csv", "a", newline="") as f:
            csv.writer(f).writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                                    round(walker.pos.x, 2), round(walker.pos.z, 2), "SOS TRIGGERED"])
    update_hud()
button(text="E: EMERGENCY SOS", bind=trigger_sos)

hud = wtext(text="")
scene.append_to_caption("</div>")

def update_hud():
    r = ROUTES[selected]
    in_risky = mag(walker.pos - RISKY_ZONES[0][0]) < RISKY_ZONES[0][1]
    alert_txt = "<b style='color:#f87171;'>WARNING: INSIDE RISKY ZONE!</b>" if in_risky else "<b style='color:#4ade80;'>Status: Safe Zone</b>"
    sos_txt = " &nbsp;|&nbsp; <b style='color:#f87171;'>SOS SENT TO AMMI & ABBU!</b>" if sos_active else ""
    mode_icons = {"WALK": "Walking (~5 km/h)", "BIKE": "Motorbike (~45 km/h)", "CAR": "Car (~75 km/h)"}

    if real_dist_km is not None:
        dist_val = real_dist_km if selected == "SAFE" else round(real_dist_km * 0.92, 1)
        if travel_mode == "WALK":
            est_mins = (dist_val / 5.0) * 60
        elif travel_mode == "BIKE":
            est_mins = (dist_val / 45.0) * 60
        else:
            est_mins = real_drive_min if selected == "SAFE" else real_drive_min * 0.92

        loc_info = (f"<b>Route:</b> {custom_start_name.title()} -> {custom_dest_name.title()} &nbsp;|&nbsp; "
                    f"<b>Mode:</b> {mode_icons[travel_mode]} &nbsp;|&nbsp; "
                    f"<b>Distance:</b> {dist_val} km &nbsp;|&nbsp; <b>Est. Time:</b> {format_duration(est_mins)}")
    else:
        loc_info = f"<b>Mode:</b> {mode_icons[travel_mode]} &nbsp;|&nbsp; <b>Distance:</b> -- km &nbsp;|&nbsp; <b>Est. Time:</b> -- min <i>(Type Start & Destination above and press Enter)</i>"

    hud.text = (
        f"<div style='background:#0f172a; border:1px solid #334155; padding:12px; border-radius:8px; margin-top:10px; font-family:Segoe UI, sans-serif; color:#e2e8f0;'>"
        f"<b>Selected:</b> <span style='color:#38bdf8;'>{r['name']}</span> &nbsp;|&nbsp; <b>Safety Score:</b> {round(r['score'])}/100<br>"
        f"{loc_info}<br>"
        f"{alert_txt}{sos_txt}<br>"
        f"<small style='color:#94a3b8;'><i>Disclaimer: Safety scores are estimates based on lights, crowd, road type, shops, and incident data—not guarantees.</i></small>"
        f"</div>"
    )

select_route("SAFE")

def on_key(evt):
    global cam_yaw
    k = evt.key.lower()
    if k == '1': select_route("SAFE")
    elif k == '2': select_route("RISKY")
    elif k == ' ': toggle_walk()
    elif k == 'f': toggle_freelook()
    elif k == 'c': toggle_follow()
    elif k == 'm': toggle_view()
    elif k == 'n': toggle_night()
    elif k == 'r': toggle_rain()
    elif k == 'x': reset_trip()
    elif k == 'e': trigger_sos()
    elif k == 'q':
        cam_yaw -= 0.15
        apply_orbit_camera()
    elif k in ('w', 'up'): move_walker(vector(0, 0, -STEP))
    elif k in ('s', 'down'): move_walker(vector(0, 0, STEP))
    elif k in ('a', 'left'): move_walker(vector(-STEP, 0, 0))
    elif k in ('d', 'right'): move_walker(vector(STEP, 0, 0))

def on_mouse_move(evt):
    global last_mouse, cam_yaw, cam_pitch
    if not free_look or top_view:
        return
    if last_mouse is None:
        last_mouse = evt.pos
        return
    dx = evt.pos.x - last_mouse.x
    dy = evt.pos.y - last_mouse.y
    last_mouse = evt.pos

    cam_yaw -= dx * 0.14
    cam_pitch = max(0.22, min(1.35, cam_pitch + dy * 0.10))
    apply_orbit_camera()

def move_walker(delta):
    walker.pos += delta
    head.pos = walker.pos + vector(0, 1.85, 0)
    sos_ring.pos = walker.pos + vector(0, 0.2, 0)
    if follow_cam:
        apply_orbit_camera()
    update_hud()

scene.bind('keydown', on_key)
scene.bind('mousemove', on_mouse_move)

while True:
    rate(30)
    t = time.time()

    car1.pos.z -= 0.14
    if car1.pos.z < -13:
        car1.pos.z = 13
    car1_roof.pos = car1.pos + vector(0, 0.45, 0)

    car2.pos.x += 0.14
    if car2.pos.x > 13:
        car2.pos.x = -13
    car2_roof.pos = car2.pos + vector(0, 0.45, 0)

    for led in cctv_leds:
        led.color = color.cyan if int(t * 3) % 2 == 0 else color.blue
    risky_pulse_ring.radius = 2.0 + (t * 2.2) % 3.0

    if rain_mode:
        for d in drops:
            d.pos.y -= 0.45
            if d.pos.y < 0:
                d.pos.y = 14
    if sos_active:
        sos_ring.radius = 1.0 + 0.5 * abs(math.sin(t * 6))

    if auto_walk:
        pts = ROUTES[selected]["pts"]
        if wp_idx < len(pts) - 1:
            target = pts[wp_idx + 1]
            diff = target - walker.pos
            if mag(diff) < 0.25:
                wp_idx += 1
            else:
                move_walker(norm(diff) * AUTO_STEP)
        else:
            auto_walk = False
