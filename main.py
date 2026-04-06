import json
from os.path import dirname, abspath, join
from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles


current_dir = dirname(abspath(__file__))
wellknown_path = join(current_dir, ".well-known")
historical_data = join(current_dir, "weather.json")

app = FastAPI()
app.mount("/.well-known", StaticFiles(directory=wellknown_path), name="static")


# load historical json data and serialize it:
with open(historical_data, "r") as f:
    data = json.load(f)

@app.get('/')
def root():
    """
    Allows to open the API documentation in the browser directly instead of
    requiring to open the /docs path.
    """
    return RedirectResponse(url='/docs', status_code=301)


@app.get('/countries')
def countries():
    """
    Retrieve a list of all available countries/regions.
    
    Returns:
    list: A list of country/region names.
    """
    return list(data.keys())


@app.get('/countries/{country}/cities')
def cities(country: str):
    """
    Retrieve a list of all cities in a given country/region.
    
    Parameters:
    country (str): The name of the country/region.
    
    Returns:
    list: A list of city names in the country/region.
    """
    if country not in data:
        return {"error": f"Country '{country}' not found"}
    return list(data[country].keys())


@app.get('/countries/{country}/{city}/{month}')
def monthly_average(country: str, city: str, month: str):
    """
    Retrieve the monthly average temperatures for a city in a country/region.
    
    Parameters:
    country (str): The name of the country/region.
    city (str): The name of the city.
    month (str): The name of the month.
    
    Returns:
    dict: Temperature data containing high and low values.
    """
    return data[country][city][month]

# Generate the OpenAPI schema:
openapi_schema = app.openapi()
with open(join(wellknown_path, "openapi.json"), "w") as f:
    json.dump(openapi_schema, f)