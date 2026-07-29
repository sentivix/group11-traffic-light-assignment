def run_traffic_light():
    print("Traffic Light System Initialized.")
    
    time_of_day = input("Is it 'day' or 'night'? ").strip().lower()
    vehicle_count = int(input("Enter approximate car count: "))
    
    lights = ["RED", "GREEN", "YELLOW"]
    cycle_log = []
    
    if time_of_day == "day":
        print("Running Day Mode")
        if vehicle_count > 20:
            green_time = 60
        else:
            green_time = 30
            
    elif time_of_day == "night":
        print("Running Night Mode")
        green_time = 20
        
    else:
        print("Invalid time mode entered. Defaulting to safe mode.")
        return

    for light in lights:
        if light == "GREEN":
            duration = green_time
        elif light == "YELLOW":
            duration = 5    # Explicit duration for yellow
        else:
            duration = 45   # Explicit duration for red (or matching your requirement)
            
        print(f"Light is {light} for {duration} seconds.")
        cycle_log.append(duration)
        
    print("Session Logs")
    print(f"Recorded Durations: {cycle_log}")
    print(f"Longest Phase: {max(cycle_log)} seconds")
    print(f"Shortest Phase: {min(cycle_log)} seconds")

run_traffic_light()