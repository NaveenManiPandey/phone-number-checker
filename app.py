from flask import Flask, render_template, request
import phonenumbers
from phonenumbers import geocoder, carrier, PhoneNumberFormat

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        number = request.form["number"]

        try:
            num = phonenumbers.parse(number, None)

            result = {
                "valid": phonenumbers.is_valid_number(num),
                "possible": phonenumbers.is_possible_number(num),
                "e164": phonenumbers.format_number(num, PhoneNumberFormat.E164),
                "national": phonenumbers.format_number(num, PhoneNumberFormat.NATIONAL),
                "international": phonenumbers.format_number(num, PhoneNumberFormat.INTERNATIONAL),
                "region": geocoder.description_for_number(num, "en"),
                "carrier": carrier.name_for_number(num, "en")
            }
        except:
            result = {"error": "Invalid phone number"}

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
