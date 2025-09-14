import pandas as pd

def calculate_eta(distance_nm, speed_knots):
    if speed_knots <= 0:
        return None
    hours = distance_nm / speed_knots
    return hours

if __name__ == "__main__":
    distance = 1200
    speed = 12
    print(f"ETA for {distance}nm at {speed} knots: {calculate_eta(distance, speed):.2f} hours")
