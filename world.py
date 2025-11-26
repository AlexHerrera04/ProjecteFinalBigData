import csv

def buildCountryList():
    with open('./assets/world-data-2023.csv', 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        paises = [row for row in reader if row['Country'].strip()]
    return paises

def getCountryData(country):
    paises = buildCountryList()
    for pais in paises:
        if pais['Country'] == country:
            return pais
    return None

def getCountryNames():
    paises = buildCountryList()
    return [pais["Country"] for pais in paises]

def clean_number(value):
    """Neteja valors amb $, %, comes i espais per convertir-los a float"""
    if not value:
        return None
    value = value.replace(",", "").replace("$", "").replace("%", "").strip()
    try:
        return float(value)
    except ValueError:
        return None

def filterCountries(variable, min_val, max_val):
    paises = buildCountryList()
    results = []

    for pais in paises:
        valor = clean_number(pais.get(variable, ""))
        if valor is not None and min_val <= valor <= max_val:
            results.append(pais["Country"])
    return results

