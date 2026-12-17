import streamlit as st  # import means you are sending request to main memory to load the module into your program so that you can use it in your program
import requests
from dotenv import load_dotenv # from does not load the module into your program but it loads the specific function from the module into your program
# load_dotenv() is used to load the environment variables from the .env file into the program so that we can use them in our program
import os  # import os is used to load the operating system module into your program so that you can use it in your program
load_dotenv()

st.set_page_config(page_title='Weather App', page_icon='🌤️')

API_KEY = os.getenv('WEATHER_API_KEY')  # Replace with your Weather API key

st.title('Weather App 🌤️')

st.write('Enter a city name to get the current weather information.')

city = st.text_input('Enter the city name').strip()  # strip() is used to remove the leading and trailing spaces from the input string
API_URL =f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric" 

if(st.button('Fetch Weather Data')):
    # we can call API in browser using requests library
    requests.get(API_URL)
    # fetches external data from the API_URL and returns a response object
    response = requests.get(API_URL)
    # response is a JSON object which is a string representation of a dictionary
    
    if(response.status_code == 200):  # 200 means success and 404 means not found # status_code is use to get status of server response
        data = response.json()
        #response.json() is used to parse() the JSON data returned by the API into a Python dictionary
        
        st.success('Weather data fetched successfully!')
        
        #print(data)
        # Output: {'coord': {'lon': 72.8479, 'lat': 19.0144}, 'weather': [{'id': 711, 'main': 'Smoke', 'description': 'smoke', 'icon': '50d'}], 'base': 'stations', 'main': {'temp': 303.64, 'feels_like': 303.69, 'temp_min': 303.09, 'temp_max': 305.34, 'pressure': 1011, 'humidity': 42, 'sea_level': 1011, 'grnd_level': 1011}, 'visibility': 3000, 'wind': {'speed': 3.6, 'deg': 300}, 'clouds': {'all': 20}, 'dt': 1797417576, 'sys': {'type': 1, 'id': 9052, 'country': 'IN', 'sunrise': 1797384863, 'sunset': 1797424429}, 'timezone': 19800, 'id': 1275339, 'name': 'Mumbai', 'cod': 200}
        # here data is in form of dictionary because python cannot understand JSON so it is in python
        # python cannot understand JSON format so it converts { into dictionary and [ into lists
        
        
        # fetch the weather details in variables
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']  # here weather is a list of dictionary so we have to access the first element of the list and then access the main key in that dictionary 
        name = data['name']
        country = data['sys']['country']
        
        # st.metric(label='Temperature', value=f"{temperature} °C") #here sc.metric() is used to display the metric in the app
        # st.metric(label='Humidity', value=f"{humidity} %")
        # st.metric(label='Wind Speed', value=f"{wind_speed} m/s")
        # st.metric(label='Weather', value=f"{weather}")
        # st.metric(label='City', value=f"{name}")
        # st.metric(label='Country', value=f"{country}")
        
        st.subheader(f"Weather Information for {name}, {country}")
        col1, col2 = st.columns(2)# this function is returning tuple of 2 columns so we can use unpacking to get the columns in variables
        col3, col4 = st.columns(2)
        col1.metric(label='Temperature', value=f"🌡️{temperature} °C") #here col1.metric() is used to display the metric in the app in the first column
        col2.metric(label='Humidity', value=f"💧{humidity} %")
        col3.metric(label='Wind Speed', value=f"🍃{wind_speed} m/s")
        col4.metric(label='Weather', value=f"🌦️{weather}")
        
    else:
        st.error('Invalid city name. Please enter a valid city name.')
    
    



