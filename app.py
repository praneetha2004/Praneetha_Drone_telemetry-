from flask import Flask, render_template, jsonify
import time
import random
import math
from threading import Thread
import json

app = Flask(__name__)

class DroneTelemetry:
    def __init__(self):
        self.altitude = 100.0
        self.speed = 0.0
        self.battery = 100.0
        self.latitude = 37.7749
        self.longitude = -122.4194
        self.heading = 0.0
        self.vertical_speed = 0.0
        self.start_time = time.time()
        self.duration = 30
        self.is_armed = False
        self.flight_mode = "STABILIZE"
        
    def update_telemetry(self, elapsed_time):
        self.altitude = 100 + 50 * math.sin(elapsed_time * 0.3) + random.uniform(-5, 5)
        self.altitude = max(50, min(200, self.altitude))
        
        self.speed = 15 + 10 * math.cos(elapsed_time * 0.2) + random.uniform(-2, 2)
        self.speed = max(5, min(35, self.speed))
        
        self.battery = 100 - (elapsed_time * 3) + random.uniform(-0.5, 0.5)
        self.battery = max(0, min(100, self.battery))
        
        self.latitude += random.uniform(-0.0001, 0.0001)
        self.longitude += random.uniform(-0.0001, 0.0001)
        
        self.heading = (self.heading + random.uniform(-5, 5)) % 360
        
        self.vertical_speed = 2 * math.sin(elapsed_time * 0.4) + random.uniform(-0.5, 0.5)
        
        if elapsed_time > 3:
            self.is_armed = True
            
        if self.speed > 25:
            self.flight_mode = "AUTO"
        elif self.speed > 15:
            self.flight_mode = "GUIDED"
        else:
            self.flight_mode = "STABILIZE"

telemetry = DroneTelemetry()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/telemetry')
def get_telemetry():
    current_time = time.time()
    elapsed_time = current_time - telemetry.start_time
    
    if elapsed_time < telemetry.duration:
        telemetry.update_telemetry(elapsed_time)
        
        data = {
            'altitude': round(telemetry.altitude, 1),
            'speed': round(telemetry.speed, 1),
            'battery': round(telemetry.battery, 1),
            'latitude': round(telemetry.latitude, 6),
            'longitude': round(telemetry.longitude, 6),
            'heading': round(telemetry.heading, 1),
            'vertical_speed': round(telemetry.vertical_speed, 1),
            'is_armed': telemetry.is_armed,
            'flight_mode': telemetry.flight_mode,
            'elapsed_time': round(elapsed_time, 1),
            'remaining_time': round(max(0, telemetry.duration - elapsed_time), 1)
        }
        return jsonify(data)
    else:
        return jsonify({'status': 'completed'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
