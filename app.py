from flask import Flask, render_template, request
from weather_scraper import get_weather_data

app = Flask(__name__)


# -------------------------------
# Route 1: Show the form page
# -------------------------------
@app.route("/")
def form():
    return render_template("form.html")


# -------------------------------
# Route 2: Process form + show results
# -------------------------------
@app.route("/weather", methods=["POST"])
def weather():
    try:
        # Get user input from form
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        city = request.form.get("city")
        state = request.form.get("state")
        country = request.form.get("country")

        # Call weather API function
        weather_data = get_weather_data(city, state, country)

        # Send everything to results page
        return render_template(
            "results.html",
            first_name=first_name,
            last_name=last_name,
            city=city,
            state=state,
            country=country,
            weather=weather_data,
            weather_description=None,
            error=None
        )

    except Exception as e:
        # Handle errors gracefully
        return render_template(
            "results.html",
            first_name=first_name if 'first_name' in locals() else "",
            last_name=last_name if 'last_name' in locals() else "",
            city=city if 'city' in locals() else "",
            state=state if 'state' in locals() else "",
            country=country if 'country' in locals() else "",
            weather=None,
            weather_description=None,
            error=str(e)
        )


# -------------------------------
# Run the app
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)