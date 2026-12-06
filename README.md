# 🚶‍♀️ SafeWalk – Smart Personal Safety & Navigation System

<p align="center">

  **Walk Smart. Stay Safe. Reach Securely.**

  A smart personal safety and navigation system designed to help users explore routes, visualize safer journeys, and access emergency assistance.

</p>

---

## 🌟 About SafeWalk

**SafeWalk** is a smart personal safety application developed to make everyday travel safer and more convenient, especially for women, students, and pedestrians.

The system combines real-time GPS location, interactive live maps, route visualization, emergency SOS support, and an interactive 3D city simulation.

SafeWalk allows users to explore routes, visualize safe and risky paths, and experience different environmental conditions through its 2D map and 3D simulation features.

Our goal is to combine modern web technologies and interactive visualization to promote safer and smarter journeys.

## ✨ Key Features

### 🗺️ 1. Live Map & GPS Navigation
- Interactive map using Leaflet.
- Access to the user's current GPS location.
- Search for destinations.
- Visualize walking routes.
- Explore routes through an interactive map interface.

### 🛡️ 2. Safe & Risky Route Visualization
- Visual representation of safe and risky routes.
- Compare different route options.
- Help users understand route choices.
- Interactive route exploration.

### 🚨 3. Emergency SOS System
- Emergency SOS functionality.
- SOS activity logging.
- Designed to support quick access to emergency assistance.

### 🏙️ 4. Interactive 3D City Simulation
- 3D environment using VPython.
- Interactive walking simulation.
- Safe and risky route scenarios.
- Day and night modes.
- Rain simulation.
- Walking movement controls.
- Emergency SOS simulation.

### 📊 5. Activity & History
- Store activity information using CSV files.
- Maintain SOS activity logs.
- Support tracking of previous application activities.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application backend |
| HTML5 | Web page structure |
| CSS3 | User interface styling |
| JavaScript | Interactive functionality |
| Leaflet.js | Interactive live maps |
| GPS | Current location detection |
| VPython | 3D city simulation |
| Jupyter Notebook | Interactive development |
| CSV | Activity and SOS data storage |

## 📂 Project Structure

```text
SafeWalk/
│
├── app.py
│
├── safewalk.py
├── main.py
│
├── SafeWalk_3D.ipynb
│
├── static/
│   ├── images/
│   ├── leaflet.css
│   ├── leaflet.js
│   ├── routing.css
│   └── routing.js
│
├── templates/
│   └── index.html
│
├── history.csv
├── sos_log.csv
│
├── SafeWalk_HCI_Presentation.pptx
│
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

Follow these steps to run SafeWalk on your computer.

### 1. Clone the Repository

```bash
git clone https://github.com/hadia31/SafeWalk.git
```

### 2. Navigate to the Project Folder

```bash
cd SafeWalk
```

### 3. Install Required Libraries

```bash
pip install flask vpython
```

### 4. Run the Web Application

```bash
python app.py
```

### 5. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

**Note:** Internet access may be required for live map tiles and GPS functionality. Allow location access in your browser when prompted.

### 6. Run the 3D Simulation

Open another terminal inside the project folder and run:

```bash
python safewalk.py
```

Make sure VPython is installed before running the simulation.

## 🎮 3D Simulation Controls

| Key | Function |
|---|---|
| W / A / S / D | Movement controls |
| Space | Auto-walk |
| M | Switch 2D / 3D view |
| N | Night / Day mode |
| R | Rain mode |
| X | Reset simulation |
| E | Emergency SOS |

*Controls may depend on the active simulation version.*

## 🎯 Project Objectives

- Promote personal safety during everyday travel.
- Provide interactive GPS-based location features.
- Visualize safe and risky route scenarios.
- Demonstrate 3D navigation and environmental simulation.
- Provide an emergency SOS interface.
- Explore the practical use of modern web technologies.

## 🚀 Future Enhancements

- AI-based risk assessment for walking routes.
- Real-time crime and safety data integration.
- Firebase-based live location sharing.
- Trusted emergency contact integration.
- Voice-based emergency assistance.
- Advanced route recommendations.
- Mobile application integration.

## ⚠️ Disclaimer

SafeWalk is an academic project and a personal safety support prototype. Route visualizations do not guarantee that a route is safe. GPS accuracy and emergency features depend on device permissions, connectivity, and configured services.

SafeWalk should not replace official emergency services or personal safety precautions.

## 👩‍💻 Developer

**Hadia Javed**

GitHub: [@hadia31](https://github.com/hadia31)

## ⭐ Support

If you find this project interesting, consider giving this repository a ⭐ on GitHub!

---

<p align="center">

  **SafeWalk – Walk Smart. Stay Safe. Reach Securely.** ❤️

  *Developed with Python, Flask, JavaScript and VPython.*

</p>
