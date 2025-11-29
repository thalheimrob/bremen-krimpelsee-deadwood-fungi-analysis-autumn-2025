import requests
import pandas as pd
from datetime import datetime, timedelta

def fetch_weather_data():
    # Bremen Krimpelsee Coordinates
    latitude = 53.0438 
    longitude = 8.8386
    
    # Date range: Oct 1, 2025 to Nov 30, 2025
    start_date_str = "2025-10-01"
    requested_end_date_str = "2025-11-30"
    
    # Archive API usually has a delay of ~5 days.
    today = datetime.now().date()
    max_archive_date = today - timedelta(days=0)
    
    start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
    requested_end_date = datetime.strptime(requested_end_date_str, "%Y-%m-%d").date()
    
    # Determine the effective end date
    end_date = min(requested_end_date, max_archive_date)
    
    print(f"Fetching historical data (Archive) from {start_date} to {end_date}...")
    
    url = "https://archive-api.open-meteo.com/v1/archive"
    
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date.strftime("%Y-%m-%d"),
        "end_date": end_date.strftime("%Y-%m-%d"),
        "daily": ["temperature_2m_max", "temperature_2m_min", "precipitation_sum"],
        "timezone": "Europe/Berlin"
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        daily_data = data['daily']
        
        df = pd.DataFrame({
            'Date': daily_data['time'],
            'Max Temp (°C)': daily_data['temperature_2m_max'],
            'Min Temp (°C)': daily_data['temperature_2m_min'],
            'Precipitation (mm)': daily_data['precipitation_sum']
        })
        
        # Add empty 'Fieldwork' column for user input
        df['Fieldwork'] = ""
        
        output_file = "weather_bremen_oct_nov_2025.csv"
        df.to_csv(output_file, index=False)
        print(f"Successfully saved weather data to {output_file}")
        print(df.tail())
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
    except KeyError as e:
        print(f"Error parsing data: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_weather_data()
