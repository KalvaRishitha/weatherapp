import requests
API_KEY = '86f0d34fa61759477be06d8139be0595'
city = input("Enter city:")
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
response = requests.get(url).json()
if response.get("cod")!=200:
    print("City not found.")
else:
    print(f"Weather in {city}")
    print("Temperature:",response["main"]["temp"],"°C")
    print("Condition:",response["weather"][0]["description"].title())
