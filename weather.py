import requests

while True:

    city = input("Enter City Name(or exit): ")

    if city.lower() == "exit":
            print("Program Closed")
            break

    if city == "":
          print("Please enter a city name")
          continue
    
    
    url = f"https://wttr.in/{city}?format=j1"

    response = requests.get(url)

    if "location not found" in response.text.lower():
          print("City not found")
          continue
    
    
    data = response.json()

    print("\n ========== Weather Report ========== ")

    print("City: ", city.title())

    print("Weather: ", data["current_condition"][0]["weatherDesc"][0]["value"])
    print("Temperature: ", data["current_condition"][0]["temp_C"], "C")
    print("Humidity: ", data["current_condition"][0]["humidity"], "%")
    print("Feels Like: ", data["current_condition"][0]["FeelsLikeC"], "C")
    print("Wind Speed: ", data["current_condition"][0]["windspeedKmph"], "km/h")
    print("Wind Direction: ", data["current_condition"][0]["winddir16Point"])

print("=================================\n")