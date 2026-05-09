import os
import time
import random

def main():
    
    names = ["Aarav", "Vihaan", "Aditya", "Arjun", "Sai", "Ishaan", "Rohan", "Krishna", "Dhruv", "Rishabh"]
   
    for i in range(10):
        
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Determine if the seatbelt indicator is physically ON or OFF based on random chance
        seatbelt_status = "ON" if random.choice([True, False]) else "OFF"
        
        current_speed = random.randint(60, 130)
       
        driver_name = random.choice(names)
        
        # Check if the loop has reached the 5-second mark (collision event)
        if i >= 5:
         
            g_force = 6.5
           
            system_status = "COLLISION DETECTED"
        # If the loop is before the 5-second mark (normal driving)
        else:
            
            g_force = random.uniform(1.0, 2.5)
            
            system_status = "MONITORING"
            
        
        print("========================================")
     
        print("      CAR STATUS DASHBOARD      ")
        
        print("========================================")
        
        print(f"Driver Name      : {driver_name}")
        
        print(f"Current Speed    : {current_speed} kmph")
        
        print(f"G-Force         : {g_force:.2f} G")
       
        print(f"Seatbelt Status  : {seatbelt_status}")
       
        print("----------------------------------------")
       
        print(f"System Status    : {system_status}")
        
        print("========================================")
        
        # Check if the system status indicates a collision
        if system_status == "COLLISION DETECTED":
           
            break
        time.sleep(1)

if __name__ == "__main__":
    
    main()
