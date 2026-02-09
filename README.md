# Drone Telemetry Simulator - Web Version

A professional web-based drone telemetry simulation system with real-time flight data visualization, inspired by modern drone control interfaces.

## Features

### Real-time Telemetry Display
- **Altitude**: Visual gauge with 50-200m range simulation
- **Speed**: Dynamic speed indicator with 5-35 km/h range
- **Battery**: Color-coded battery gauge with percentage display
- **GPS Coordinates**: Live latitude/longitude tracking
- **Heading**: Animated compass showing drone direction
- **Vertical Speed**: Real-time ascent/descent rate

### Professional Interface
- **Modern Dashboard**: Clean, dark theme with glassmorphism effects
- **Live Gauges**: Circular SVG gauges with smooth animations
- **Radar Display**: Animated GPS tracking visualization
- **Status Indicators**: Armed/Disarmed status with flight modes
- **Responsive Design**: Works on desktop and mobile devices

### Flight Modes
- **STABILIZE**: Basic flight mode for low speeds
- **GUIDED**: Navigation mode for moderate speeds
- **AUTO**: Autonomous flight mode for high speeds

### Visual Features
- Animated radar sweep effect
- Pulsing status indicators
- Smooth gauge transitions
- Color-coded battery warnings
- Professional typography (Orbitron font)

## Requirements

- Python 3.6 or higher
- Flask web framework
- Modern web browser with JavaScript support

## Installation

1. Clone or download the project files
2. Navigate to the project directory
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Start the web server:
   ```bash
   python app.py
   ```

2. Open your web browser and navigate to:
   ```
   http://127.0.0.1:5000
   ```

3. The simulation will run for 30 seconds, updating telemetry data every second

## Technical Details

### Backend (Flask)
- Real-time telemetry data generation
- RESTful API endpoint (`/telemetry`)
- Mathematical simulations for realistic movement
- State management for flight modes

### Frontend (HTML/CSS/JavaScript)
- Tailwind CSS for modern styling
- Chart.js for advanced visualizations
- Real-time data fetching with AJAX
- Smooth animations and transitions

### Simulation Logic
- Uses sine/cosine functions for realistic movement patterns
- Random variations simulate real-world conditions
- Progressive battery drain over time
- Dynamic flight mode switching

## File Structure

```
drone_telemetry/
├── app.py              # Flask web application
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html     # Main web interface
├── drone_telemetry.py  # Console version (bonus)
└── README.md          # This file
```

## Web Interface Features

### Main Dashboard Layout
- **Left Column**: Altitude and Speed gauges
- **Center Column**: GPS radar and compass
- **Right Column**: Battery gauge and vertical speed
- **Bottom Bar**: Timer and status information

### Visual Elements
- Circular SVG gauges with dynamic fills
- Animated radar with sweeping effect
- Real-time compass needle
- Battery level bar with color transitions
- Status lights with pulse animations

### Data Updates
- Automatic updates every second
- Smooth transitions between values
- Realistic flight parameter changes
- 30-second simulation duration

## Screenshots

### Drone Telemetry System - Web Interface

![Drone Telemetry Dashboard](screenshot.png)

The web interface provides a professional, modern dashboard similar to commercial drone control systems, featuring:
- Real-time telemetry gauges
- GPS tracking visualization
- Professional dark theme
- Responsive layout
- Live data updates every second

## Browser Compatibility

- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge

## Author

Created as a demonstration of modern web development and real-time data visualization, inspired by professional drone telemetry systems.
