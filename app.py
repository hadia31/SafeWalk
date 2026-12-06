from flask import Flask, render_template, request, jsonify
import csv, os, urllib.request
from datetime import datetime

app = Flask(__name__)

os.makedirs('static/images', exist_ok=True)
BASE_CDN = "https://cdnjs" + ".cloudflare.com"
ASSETS = {
    'leaflet.css': BASE_CDN + '/ajax/libs/leaflet/1.9.4/leaflet.css',
    'leaflet.js': BASE_CDN + '/ajax/libs/leaflet/1.9.4/leaflet.js',
    'routing.css': BASE_CDN + '/ajax/libs/leaflet-routing-machine/3.2.12/leaflet-routing-machine.css',
    'routing.js': BASE_CDN + '/ajax/libs/leaflet-routing-machine/3.2.12/leaflet-routing-machine.js',
    'images/marker-icon.png': BASE_CDN + '/ajax/libs/leaflet/1.9.4/images/marker-icon.png',
    'images/marker-icon-2x.png': BASE_CDN + '/ajax/libs/leaflet/1.9.4/images/marker-icon-2x.png',
    'images/marker-shadow.png': BASE_CDN + '/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
}

for fname, url in ASSETS.items():
    fpath = os.path.join('static', fname)
    if not os.path.exists(fpath) or os.path.getsize(fpath) < 500:
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as resp, open(fpath, 'wb') as out:
                out.write(resp.read())
        except Exception as e:
            print("Download warning:", fname, e)

RISKY_ZONES = [
    {"name": "Deserted Link Street (KICSIT Back)", "lat": 33.5912, "lng": 73.3210, "radius": 350},
    {"name": "Narrow Dark Alley near Dhoke", "lat": 33.6050, "lng": 73.0680, "radius": 400},
    {"name": "Unlit Shortcut near Chor Chowk", "lat": 33.6115, "lng": 73.0385, "radius": 300}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/risky_zones')
def get_risky_zones():
    return jsonify(RISKY_ZONES)

@app.route('/api/log_sos', methods=['POST'])
def log_sos():
    data = request.json
    file_exists = os.path.isfile('sos_log.csv')
    with open('sos_log.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(['Timestamp', 'Latitude', 'Longitude', 'Destination', 'Status'])
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                         data.get('lat'), data.get('lng'), data.get('dest'), 'SOS TRIGGERED'])
    return jsonify({"status": "SOS Sent to Ammi & Abbu!", "time": datetime.now().strftime("%H:%M:%S")})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
