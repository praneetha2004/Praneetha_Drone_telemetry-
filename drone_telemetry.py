import time
import random
import math
import os
from datetime import datetime

class DroneTelemetry:
    def __init__(self):
        self.altitude = 100.0
        self.speed = 0.0
        self.battery = 100.0
        self.latitude = 37.7749
        self.longitude = -122.4194
        self.start_time = time.time()
        self.duration = 30
        
    def update_telemetry(self, elapsed_time):
        self.altitude = 100 + 50 * math.sin(elapsed_time * 0.3) + random.uniform(-5, 5)
        self.altitude = max(50, min(200, self.altitude))
        
        self.speed = 15 + 10 * math.cos(elapsed_time * 0.2) + random.uniform(-2, 2)
        self.speed = max(5, min(35, self.speed))
        
        self.battery = 100 - (elapsed_time * 3) + random.uniform(-0.5, 0.5)
        self.battery = max(0, min(100, self.battery))
        
        self.latitude += random.uniform(-0.0001, 0.0001)
        self.longitude += random.uniform(-0.0001, 0.0001)
    
    def get_battery_bar(self):
        filled = int(self.battery / 10)
        empty = 10 - filled
        bar = "|" * filled + "." * empty
        return f"[{bar}] {self.battery:.1f}%"
    
    def get_battery_color(self):
        if self.battery > 60:
            return "\033[92m"  # Green
        elif self.battery > 30:
            return "\033[93m"  # Yellow
        else:
            return "\033[91m"  # Red
    
    def reset_color(self):
        return "\033[0m"
    
    def get_altitude_bar(self):
        normalized = (self.altitude - 50) / 150
        filled = int(normalized * 20)
        return f"{'#' * filled}{'-' * (20 - filled)}"
    
    def get_speed_bar(self):
        normalized = self.speed / 35
        filled = int(normalized * 20)
        return f"{'#' * filled}{'-' * (20 - filled)}"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_telemetry(telemetry, elapsed_time, remaining_time):
    clear_screen()
    
    print("=" * 80)
    print("DRONE TELEMETRY SIMULATOR".center(80))
    print("=" * 80)
    print()
    
    print(f"Time Elapsed: {elapsed_time:.1f}s | Remaining: {remaining_time:.1f}s")
    print()
    
    print("+" + "-" * 78 + "+")
    print("|" + " DRONE STATUS ".center(78) + "|")
    print("+" + "-" * 78 + "+")
    
    print(f"| Altitude: {telemetry.altitude:6.1f} m")
    print(f"|   {telemetry.get_altitude_bar()} ".ljust(78) + "|")
    print("|" + " " * 78 + "|")
    
    print(f"| Speed: {telemetry.speed:6.1f} km/h")
    print(f"|   {telemetry.get_speed_bar()} ".ljust(78) + "|")
    print("|" + " " * 78 + "|")
    
    print(f"| Battery: {telemetry.get_battery_bar()}")
    print("|" + " " * 78 + "|")
    
    print(f"| GPS: {telemetry.latitude:.6f}N, {telemetry.longitude:.6f}W")
    print("|" + " " * 78 + "|")
    
    print("+" + "-" * 78 + "+")
    print()
    
    print("LIVE DATA STREAM".center(80))
    print()
    
    print("+" + "-" * 39 + "+" + "-" * 38 + "+")
    print("| System Status        | Flight Mode           |")
    print("+" + "-" * 39 + "+" + "-" * 38 + "+")
    
    status = "NOMINAL" if telemetry.battery > 20 else "LOW BATTERY"
    flight_mode = "AUTO-HOVER" if telemetry.speed < 20 else "NAVIGATION"
    
    print(f"| {status:<21} | {flight_mode:<21} |")
    print("+" + "-" * 39 + "+" + "-" * 38 + "+")
    
    if telemetry.battery < 20:
        print(f"\nWARNING: Low battery! Return to base recommended.")
    elif telemetry.battery < 10:
        print(f"\nCRITICAL: Battery critically low! Land immediately!")
    
    print("\n" + "=" * 80)

def main():
    print("Initializing Drone Telemetry System...")
    time.sleep(2)
    
    telemetry = DroneTelemetry()
    start_time = time.time()
    
    try:
        while True:
            current_time = time.time()
            elapsed_time = current_time - start_time
            remaining_time = telemetry.duration - elapsed_time
            
            if elapsed_time >= telemetry.duration:
                break
            
            telemetry.update_telemetry(elapsed_time)
            display_telemetry(telemetry, elapsed_time, remaining_time)
            
            time.sleep(1)
        
        clear_screen()
        print("=" * 80)
        print("DRONE TELEMETRY SIMULATOR - SIMULATION COMPLETE".center(80))
        print("=" * 80)
        print()
        print("Simulation completed successfully!")
        print(f"Total duration: {telemetry.duration} seconds")
        print()
        print("Final Telemetry Summary:")
        print(f"   Final Altitude: {telemetry.altitude:.1f} m")
        print(f"   Final Speed: {telemetry.speed:.1f} km/h")
        print(f"   Final Battery: {telemetry.battery:.1f}%")
        print(f"   Final GPS: {telemetry.latitude:.6f}N, {telemetry.longitude:.6f}W")
        print()
        print("=" * 80)
        
    except KeyboardInterrupt:
        clear_screen()
        print("\nSimulation interrupted by user.")
        print("Thank you for using Drone Telemetry Simulator!")

if __name__ == "__main__":
    main()
