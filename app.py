from flask import Flask, render_template, request
from world import getCountryNames, getCountryData, filterCountries

app = Flask(__name__)

# Pàgina 1
@app.route('/', methods=["GET", "POST"])
def pagina1():
    countries = getCountryNames()
    country_info = None

    if request.method == "POST":
        selected_country = request.form.get("country")
        country_info = getCountryData(selected_country)

    return render_template("pagina1.html", countries=countries, country_info=country_info)


# Pàgina 2
@app.route('/filter', methods=["GET", "POST"])
def pagina2():
    variables = ["GDP", "Population", "Life expectancy", "Land Area(Km2)"]
    results = None
    error = None

    if request.method == "POST":
        variable = request.form.get("variable")
        try:
            min_val = float(request.form.get("min"))
            max_val = float(request.form.get("max"))

            if min_val > max_val:
                error = "El valor mínim no pot ser més gran que el màxim."
            else:
                results = filterCountries(variable, min_val, max_val)
        except ValueError:
            error = "Has d’introduir valors numèrics correctes."

    return render_template("pagina2.html", variables=variables, results=results, error=error)


if __name__ == "__main__":
    app.run(debug=True)



