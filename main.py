
import random

import time

# Import the location and map link functions from the gps_module
from gps_module import get_location, get_google_maps_link
# Import the emergency alert function from the alert_system module
from alert_system import alert_all_services
# Import the safety check functions from the safety_features module
from safety_features import check_speed, check_seatbelt, sos_triggered

# Define the main function that runs the entire simulation
def main():
   
    print("=== CAR COLLISION DETECTION SYSTEM ===")
    
    # Ask the user to input the driver's name and store it
    driver_name = input("Enter Driver Name: ")
    # Ask the user to input the current speed and convert it to an integer
    current_speed = int(input("Enter Current Speed (kmph): "))
    # Ask the user if the seatbelt is worn (yes/no) and store it as a lowercase string
    seatbelt_input = input("Is seatbelt worn? (yes/no): ").lower()
    
    # Determine if the seatbelt is worn based on the user's string input
    is_seatbelt_worn = True if seatbelt_input == 'yes' else False
    
    
    print("\n--- Performing Initial Safety Checks ---")
  
    check_seatbelt(is_seatbelt_worn)
    
    check_speed(current_speed)
    
    print("")
    
    # Print a header indicating that the live monitoring simulation is starting
    print("--- Starting Live Monitoring Simulation ---")
    # Iterate through a loop 10 times to simulate 10 seconds of driving
    for i in range(10):
       
        time.sleep(1)
        
        # Generate a random G-force reading between 1.0 and 7.0
        g_force = random.uniform(1.0, 7.0)
        # Print the current simulated time and G-force reading
        print(f"Second {i+1}: G-Force reading = {g_force:.2f} G")
        
        # Check if the G-force exceeds the collision threshold of 4.0
        if g_force > 4.0:
            print("\n*** COLLISION DETECTED! ***")
            # Retrieve the current location using the GPS module
            location = get_location()
            
            # Check if the G-force is greater than 6.0, classifying it as FATAL
            if g_force > 6.0:
                # Set the severity variable to FATAL
                severity = "FATAL"
            # Otherwise, if the G-force is between 4.0 and 6.0, it is MODERATE
            else:
                # Set the severity variable to MODERATE
                severity = "MODERATE"
            
            # Print the determined severity of the collision
            print(f"Severity: {severity}")
            
            # Trigger the emergency alert system with the location and severity
            alert_all_services(location, severity)
            
            # Retrieve the Google Maps link for the crash coordinates
            map_link = get_google_maps_link(location["lat"], location["lon"])
            # Print the clickable Google Maps link for emergency responders
            print(f"Google Maps Location: {map_link}")
            
            # Break out of the simulation loop since a crash occurred
            break
    # If the loop finishes without breaking (no collision detected in 10 seconds)
    else:
        # Print a positive message indicating a safe journey
        print("\nSafe Journey! No collisions detected.")

# Check if the script is executed directly
if __name__ == "__main__":
    # Call the main function to start the program
    main()
