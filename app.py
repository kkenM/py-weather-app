from flask import Flask, render_template, request

app = Flask(__name__)

# Show the form page
@app.route("/")
def userForm():
    return render_template("form.html")

# Handle submitted form data
@app.route("/weather", methods=["POST"])
def weather():

    first_name = request.form.get("first_name")
    last_name = request.form.get("last_name")
    city = request.form.get("city")
    state = request.form.get("state")
    country = request.form.get("country")

    return render_template(
        "results.html",
        first_name=first_name,
        last_name=last_name,
        city=city,
        state=state,
        country=country
    )

if __name__ == "__main__":
    app.run(debug=True)