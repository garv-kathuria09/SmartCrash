# Import the time module to simulate network latency for sending alerts
import time

# Define a function to send a generic alert message
def send_alert(message):
    
    print(f"ALERT: {message}")
    
    time.sleep(1)

# Define a function to alert all emergency services based on location and severity
def alert_all_services(location, severity):
    
    print("\n--- INITIATING EMERGENCY PROTOCOLS ---")
    
    
    city = location['city']
    
    # Check if the situation is classified as a FATAL crash
    if severity == "FATAL":
        
        print(f"[MEDICAL EMERGENCY] High-speed crash detected in {city}! Dispatching ambulance.")
        
        time.sleep(1)
        
        print(f"[POLICE DISPATCH] Severe collision reported at {location['lat']}, {location['lon']}. Sending officers.")
        
        time.sleep(1)
        
        print(f"[FIRE DEPT] Standby unit dispatched to {city} crash site.")
        
        time.sleep(1)
    
    # Check if the situation is classified as a MODERATE crash
    elif severity == "MODERATE":
        
        print(f"[MEDICAL DISPATCH] Moderate collision detected in {city}. Ambulance on standby.")
        
        time.sleep(1)
        
        print(f"[POLICE ALERT] Minor accident reported in {city}. Officers en route for assessment.")
        
        time.sleep(1)
    
    # Execute this block if the severity is unknown or undefined
    else:
       
        print(f"[SYSTEM ALERT] Incident reported at {location['lat']}, {location['lon']}. Status unconfirmed.")
        
        time.sleep(1)
    
   
    print("--- EMERGENCY PROTOCOLS COMPLETED ---\n")

# Check if the script is being executed directly
if __name__ == "__main__":
   
    dummy_location = {"lat": 28.6139, "lon": 77.2090, "city": "New Delhi"}
   
    alert_all_services(dummy_location, "MODERATE")

    alert_all_services(dummy_location, "FATAL")
