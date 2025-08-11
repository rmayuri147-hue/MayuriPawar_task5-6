#Name :- Mayuri Dnyaneshwar Pawar
#Branch :- CO (23110229325)
#weather descriptions

import requests
import pandas as pd

cities = ["Mumbai", "Pune", "Nagpur", "Nashik", "Aurangabad"]

weather_data = []

for city in cities:
    
    url = f"https://wttr.in/{city}?format=j1"
    response = requests.get(url)
    data = response.json()
    
    
    description = data["current_condition"][0]["weatherDesc"][0]["value"]
    temperature = data["current_condition"][0]["temp_C"]
    
    weather_data.append({
        "City": city,
        "Description": description,
        "Temperature (°C)": temperature
    })


df = pd.DataFrame(weather_data)

# Display 
print(df)