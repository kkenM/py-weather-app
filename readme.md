# Weather Web Scraper 🌦

A Python web application that collects weather data for a user-specified location and displays the results on a dynamic webpage. The application uses a **Flask backend**, **HTML forms**, and **web scraping techniques** to retrieve real-time weather information.

---

# Project Overview

This application allows a user to enter their personal information and a location through a web form. After submission, the application retrieves weather data for the specified city and displays it on a results page.

The project demonstrates the integration of:

- Python web frameworks
- HTML form handling
- Web scraping
- API / LLM integration

---

# Features

- User form input for:
  - First Name
  - Last Name
  - City
  - State / Governorate
  - Country
- Flask routing to process form data
- Dynamic webpage generation
- Weather data display (temperature, humidity, precipitation, wind)
- Planned integration with an **LLM API** to explain how geography influences the city's weather

---

# Current Project Structure
WeatherApp/\
│\
├── app.py\
│\
├── templates/\
│ ├── form.html\
│ └── weather.html\
│\
├── static/\
│\
└── README.md\


---

# How It Works

1. The user accesses the web form.
2. The form collects user information and location data.
3. Flask processes the submitted data.
4. Weather data is retrieved for the given city.
5. The application displays weather results on a new page.

---

# Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/weather-app.git
cd weather-app
```
\
Create a virtual environment:
```bash
python -m venv venv
```
\
Activate the environment.

Windows:
```bash
venv\Scripts\activate
```
Linux / Mac:
```bash
source venv/bin/activate
```
Install dependencies:
```bash
pip install flask requests beautifulsoup4
```

# Running the Application
Start the Flask server:
```bash
python app.py
```

Open a browser and go to the Flask IP

# Technologies Used

Python

Flask

HTML

BeautifulSoup

Requests


# Author

Brekken Moore\
University of Colorado Colorado Springs\
Computer Science\