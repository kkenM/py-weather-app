# Weather Web Application

A Python web application that retrieves real-time weather data for a user-specified location and displays the results on a dynamic webpage. The application uses a **Flask backend**, **HTML forms**, and a **weather API** to provide accurate and reliable weather information.

---

# Project Overview

This application allows a user to enter personal information and a location through a web form. After submission, the application retrieves real-time weather data for the specified location and displays it on a results page.

Originally, web scraping techniques were explored; however, due to dynamic HTML structures and reliability concerns, the project utilizes a weather API for improved accuracy and stability.

The project demonstrates the integration of:

- Python web frameworks
- HTML form handling
- REST API usage
- Environment variable management
- (Planned) LLM integration

---

# Features

- User form input for:
  - First Name  
  - Last Name  
  - City  
  - State / Governorate  
  - Country  

- Flask routing to process form data  
- Dynamic webpage generation using templates  
- Real-time weather data retrieval using WeatherAPI  
- Weather data display including:
  - Temperature (°F / °C)
  - Humidity
  - Wind speed
  - Precipitation
  - Weather condition
  - "Feels like" temperature  

- Improved location accuracy using API-based location resolution (latitude/longitude)

- Planned integration with an LLM API to generate:
  - Geographic explanations of weather patterns

---

# Project Structure
```
WeatherApp/
│
├── app.py
├── weather_scraper.py
│
├── templates/
│   ├── form.html
│   └── results.html
│
├── static/
│   └── fonts/
│
├── .env
└── README.md
```


---

# How It Works

1. The user accesses the web form.
2. The user enters their name and location.
3. Flask receives the form data via POST request.
4. The application sends a request to WeatherAPI.
5. The API returns structured JSON weather data.
6. The application parses the JSON response.
7. Weather data is passed to a results template.
8. The results page dynamically displays the weather information.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/weather-app.git
cd weather-app
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / Mac:**
```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install flask requests python-dotenv
```

# Environment Variables Setup

Create a `.env` file in the project root:

```text
WEATHER_API_KEY=your_api_key_here
```

Do NOT upload this file to GitHub.

Add this to `.gitignore`:

```text
.env
```

---

# Running the Application

Start the Flask server:

```bash
python app.py
```

Open a browser and go to:

```text
http://127.0.0.1:5000
```

---

# Technologies Used

- Python  
- Flask  
- HTML / CSS  
- Requests  
- python-dotenv  
- WeatherAPI  

---

# Challenges & Design Decisions

- Initial attempts were made to scrape weather data directly from Google search results.
- This approach proved unreliable due to:
  - Dynamic HTML structure
  - Anti-scraping protections
  - Inconsistent element identifiers
- The project was redesigned to use a REST API, resulting in:
  - More stable data retrieval
  - Cleaner implementation
  - Improved accuracy

---

# Future Improvements

- Integration of an LLM API to generate weather/geography explanations  
- Improved UI/UX styling  
- Input validation and error handling enhancements  
- Support for additional weather metrics  
- Deployment to a live web server  

---

# Author

Brekken Moore  
University of Colorado Colorado Springs  
Computer Science  