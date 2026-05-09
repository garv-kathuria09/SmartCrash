# Define a function to check the current speed of the car in km/h
def check_speed(speed_kmph):
    # Check if the vehicle's speed is dangerously high (over 120 km/h)
    if speed_kmph > 120:
        
        print(f"DANGER: Speed is {speed_kmph} km/h! Slow down immediately!")
       
        return "DANGER"
    # Check if the speed is in a moderate warning zone (between 80 and 120 km/h)
    elif speed_kmph > 80:
       
        print(f"WARNING: Speed is {speed_kmph} km/h. Drive carefully.")
        
        return "WARNING"
    # Execute this block if the speed is 80 km/h or below
    else:

        print(f"SAFE: Speed is {speed_kmph} km/h. Within normal limits.")
        
        return "SAFE"

# Define a function to check if the driver's seatbelt is fastened
def check_seatbelt(is_worn):
    
    if is_worn == True:
       
        print("Seatbelt Indicator: Fastened securely. Good to go!")
    
    else:
       
        print("WARNING: Seatbelt is NOT fastened! Please wear your seatbelt.")

# Define a function to simulate the activation of a manual SOS emergency button
def sos_triggered(driver_name, location):
    # Print a decorative top border to make the emergency alert visually distinct
    print("========================================")
    # Print the main urgent emergency alert message containing the driver's name
    print(f"URGENT SOS TRIGGERED BY DRIVER: {driver_name}")
    # Print the coordinates or location string to help rescue services
    print(f"Incident Location: {location}")
    # Print an assurance message that help has been dispatched to the location
    print("Dispatching help to the location immediately...")
    # Print a decorative bottom border to close the alert box
    print("========================================")

# Check if the Python interpreter is running this file as the main program
if __name__ == "__main__":
    
    print("--- Starting Safety Features Demonstration ---\n")
    
    # Declare a variable with an excessive test speed to trigger a danger alert
    test_speed = 135
   
    speed_status_flag = check_speed(test_speed)
    
    print("")
    
    # Declare a boolean variable representing a scenario where the seatbelt is off
    test_seatbelt = False
    # Call the check_seatbelt function passing in the False boolean variable
    check_seatbelt(test_seatbelt)
    # Print another blank line to the console for output readability
    print("")
    
    # Declare a string variable containing the simulated driver's name
    sample_driver = "Rahul"
    # Declare a dummy location dictionary representing the vehicle's GPS coordinates
    sample_location = {"lat": 28.6139, "lon": 77.2090, "city": "New Delhi"}
    # Call the sos_triggered function to simulate the manual emergency button press
    sos_triggered(sample_driver, sample_location)
    # Print a blank line after the SOS output
    print("")
