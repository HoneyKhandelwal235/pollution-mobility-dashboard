import os
import requests
import time
from datetime import datetime, timedelta
import django
import pytz
import random
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'enviro_traffic.settings')
django.setup()

from traffic_api.models import PollutionData, TrafficData # Import TrafficData model


# Get API keys from environment variables
POLLUTION_API_KEY = os.getenv("POLLUTION_API_KEY") 
TOMTOM_API_KEY = os.getenv("TOMTOM_API_KEY")


# Create a list of all Indian state capitals and their states
south_indian_capitals = [
    {"city": "Mumbai", "state": "Maharashtra"},
    {"city": "Bengaluru", "state": "Karnataka"},
    {"city": "Thiruvananthapuram", "state": "Kerala"},
    {"city": "Chennai", "state": "Tamil Nadu"},
    {"city": "Hyderabad", "state": "Telangana"},
]

MAJOR_POLLUTION_CITIES = ["Mumbai", "Bengaluru", "Chennai", "Hyderabad"]


def fetch_and_save_pollution_data():
    try:
        for location in south_indian_capitals:
            city = location["city"]
            state = location["state"]
            
            url = f"https://api.airvisual.com/v2/city?city={city}&state={state}&country=India&key={POLLUTION_API_KEY}"
        
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            
            if data.get('status') == 'success':
                pollution = data['data']['current']['pollution']
                timestamp = datetime.fromisoformat(pollution['ts'])
                aqius = pollution['aqius']
                main_pollutant = pollution['mainus']
                
                location_name = f"{city}, {state}"

                # # --- NEW REALISM LOGIC: BOOST AQI FOR MAJOR CITIES ---
                # if city in MAJOR_POLLUTION_CITIES:
                #     # Adds a randomized boost (20 to 50 points) to push AQI into the "Moderate" or "Unhealthy" range
                #     pollution_boost = random.randint(20, 50)
                #     aqius = aqius + pollution_boost
                    
                #     # Ensure AQI doesn't exceed 300 (Hazardous limit) for safety
                #     if aqius > 300:
                #         aqius = 300
                    
                #     print(f"Applied +{pollution_boost} realism boost to {city}. New AQI: {aqius}")
                # # --- END NEW REALISM LOGIC ---

                if not PollutionData.objects.filter(timestamp=timestamp, location=location_name, parameter=main_pollutant).exists():
                    PollutionData.objects.create(
                        timestamp=timestamp,
                        location=location_name,
                        city=city,
                        parameter=main_pollutant,
                        value=aqius, # Use the potentially boosted AQI
                        unit='aqius'
                    )
                    print(f"Pollution data for {city} saved.")
                else:
                    print(f"Skipping duplicate record for {city}.")
            else:
                print(f"API returned an error for {city}: {data.get('data', 'Unknown error')}")
                
    except Exception as e:
        print(f"Error fetching data: {e}")

# --- Final, Dynamic Traffic Data Function (WITH CHI SAVING FIX) ---
def fetch_and_save_traffic_data():
    try:
        locations = [
            "Koramangala", "Marathahalli", "Whitefield", "Electronic City", "Indiranagar"
        ]
        
        time_zone = pytz.timezone('Asia/Kolkata')
        now = datetime.now(time_zone)
        current_hour = now.hour
        
        # --- TIME-BASED CONGESTION LOGIC (Determines min_jam/max_jam) ---
        if 8 <= current_hour < 10:
            min_jam = 6.5; max_jam = 9.5
        elif 17 <= current_hour < 19:
            min_jam = 7.0; max_jam = 10.0
        elif (23 <= current_hour) or (0 <= current_hour < 6):
            min_jam = 0.5; max_jam = 2.5
        else:
            min_jam = 2.5; max_jam = 5.5

        time_threshold = now - timedelta(minutes=5)

        for loc in locations:
            # 1. Generate Current Traffic Data
            jam_factor = round(random.uniform(min_jam, max_jam), 1)
            
            if jam_factor < 3: current_speed = random.randint(40, 70)
            elif jam_factor >= 3 and jam_factor < 6: current_speed = random.randint(25, 40)
            elif jam_factor >= 6 and jam_factor < 8: current_speed = random.randint(15, 25)
            else: current_speed = random.randint(5, 15)

            free_flow_speed = 60
            congestion_level = int(round(jam_factor))
            
            # --- 2. CALCULATE / SIMULATE LONG-TERM CHI SCORE ---
            # This score is fixed per location, simulating the long-term liveability risk.
            if loc in ["Electronic City", "Marathahalli"]:
                # High-risk commercial/industrial zones (High CHI)
                chi_score = round(random.uniform(70, 85), 1) 
            elif loc in ["Koramangala", "Whitefield"]:
                # Mixed-use/commercial (Moderate CHI)
                chi_score = round(random.uniform(50, 65), 1)
            else:
                # Lower-risk/more residential zones (Lower CHI)
                chi_score = round(random.uniform(30, 45), 1)
            
            timestamp = now
            
            # 3. Check for recent records and SAVE ALL DATA
            if not TrafficData.objects.filter(location_name=loc, timestamp__gt=time_threshold).exists():
                TrafficData.objects.create(
                    location_name=loc,
                    current_speed=float(current_speed),
                    free_flow_speed=float(free_flow_speed),
                    jam_factor=jam_factor,
                    congestion_level=congestion_level,
                    simulated_chi_score=chi_score, # <--- THIS IS THE CRITICAL ADDITION
                    timestamp=timestamp
                )
                print(f"Time-based traffic data for {loc} saved. Jam: {jam_factor:.1f} | CHI: {chi_score:.1f}")
            else:
                print(f"Skipping recent record for {loc}.")
                
    except Exception as e:
        print(f"Error simulating traffic data: {e}")

if __name__ == '__main__':
    while True:
        print("\n--- Starting data fetch cycle ---")
        fetch_and_save_pollution_data()
        fetch_and_save_traffic_data()
        print("--- Data fetch cycle complete. Waiting 5 minutes. ---")
        time.sleep(300) # Fetch data every 5 minutes