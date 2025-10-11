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

                if not PollutionData.objects.filter(timestamp=timestamp, location=location_name, parameter=main_pollutant).exists():
                    PollutionData.objects.create(
                        timestamp=timestamp,
                        location=location_name,
                        city=city,
                        parameter=main_pollutant,
                        value=aqius,
                        unit='aqius'
                    )
                    print(f"Pollution data for {city} saved.")
                else:
                    print(f"Skipping duplicate record for {city}.")
            else:
                print(f"API returned an error for {city}: {data.get('data', 'Unknown error')}")
                
    except Exception as e:
        print(f"Error fetching data: {e}")

# --- Final, Dynamic Traffic Data Function ---
def fetch_and_save_traffic_data():
    try:
        locations = [
            "Koramangala", "Marathahalli", "Whitefield", "Electronic City", "Indiranagar"
        ]
        
        # Define the time threshold for dynamic data
        time_threshold = datetime.now(pytz.timezone('Asia/Kolkata')) - timedelta(minutes=5)

        for loc in locations:
            # Generate a random jam factor between 0 and 10
            jam_factor = round(random.uniform(0, 10), 1)
            
            # Simulate speeds based on jam factor
            if jam_factor < 4:
                current_speed = random.randint(30, 60)
            elif jam_factor >= 4 and jam_factor < 8:
                current_speed = random.randint(15, 30)
            else:
                current_speed = random.randint(5, 15)

            free_flow_speed = 60
            congestion_level = int(round(jam_factor))
            
            timestamp = datetime.now(pytz.timezone('Asia/Kolkata'))
            
            # Check for recent records
            if not TrafficData.objects.filter(location_name=loc, timestamp__gt=time_threshold).exists():
                TrafficData.objects.create(
                    location_name=loc,
                    current_speed=float(current_speed),
                    free_flow_speed=float(free_flow_speed),
                    jam_factor=jam_factor,
                    congestion_level=congestion_level,
                    timestamp=timestamp
                )
                print(f"Simulated traffic data for {loc} saved successfully.")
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