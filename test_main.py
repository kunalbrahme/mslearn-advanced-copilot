from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_cities():
    """Test retrieving cities for a valid country."""
    response = client.get("/countries/England/cities")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert "London" in response.json()


def test_cities_invalid_country():
    """Test retrieving cities for an invalid country."""
    response = client.get("/countries/InvalidCountry/cities")
    assert response.status_code == 200
    assert "error" in response.json()


def test_cities_spain():
    """Test retrieving cities for Spain."""
    response = client.get("/countries/Spain/cities")
    assert response.status_code == 200
    cities = response.json()
    assert isinstance(cities, list)
    assert "Seville" in cities
    assert len(cities) == 1