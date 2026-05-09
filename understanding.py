import random  
import time 

def detect_collision(g_force): 
    if g_force > 4.0:  
        return True  
    else:  
        return False 

def get_sensor_reading():  
    crash_event = random.randint(1, 4)  
    if crash_event == 1:  
        return random.uniform(4.1, 8.0)  
    else:  
        return random.uniform(-2.0, 2.0)  

print("Starting Collision Simulator...") 

for second in range(1, 11):  
    current_g = get_sensor_reading()  
    clean_g = round(current_g, 2) 
    
    is_crashed = detect_collision(current_g)  
    
    if is_crashed == True:  
        print(f"[{second}s] G-Force = {clean_g}G --> DANGER: Collision detected!")  
    else:  
        print(f"[{second}s] G-Force = {clean_g}G --> Safe: Normal driving.")  
        
    time.sleep(1)  

print("Simulation complete.")  
