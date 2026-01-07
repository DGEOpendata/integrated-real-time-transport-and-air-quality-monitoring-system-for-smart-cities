python
import requests
import json

# Function to fetch real-time transport data
def fetch_transport_data(api_url):
    response = requests.get(api_url)
    if response.status_code == 200:
        return response.json()
    else:
        return None

# Function to fetch air quality data
def fetch_air_quality_data(api_url):
    response = requests.get(api_url)
    if response.status_code == 200:
        return response.json()
    else:
        return None

# Function to integrate transport and air quality data
def integrate_data(transport_data, air_quality_data):
    integrated_data = []
    for transport in transport_data:
        for air_quality in air_quality_data:
            if transport['location'] == air_quality['location']:
                entry = {
                    'location': transport['location'],
                    'next_arrival': transport['next_arrival'],
                    'air_quality_index': air_quality['aqi']
                }
                integrated_data.append(entry)
    return integrated_data

# Example usage
transport_api_url = "https://api.example.com/transport"
air_quality_api_url = "https://api.example.com/air_quality"

transport_data = fetch_transport_data(transport_api_url)
air_quality_data = fetch_air_quality_data(air_quality_api_url)

if transport_data and air_quality_data:
    integrated_data = integrate_data(transport_data, air_quality_data)
    print(json.dumps(integrated_data, indent=2))
else:
    print("Failed to fetch data")
