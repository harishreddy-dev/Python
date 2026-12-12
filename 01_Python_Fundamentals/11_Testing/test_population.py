from population import get_city_country


# Fail version of test_city_country
def test_city_country():
    """Test's that get_city_country returns expected format of city and country."""

    assert get_city_country("santiago", "chile") == "santiago, chile"


def test_city_country_population():
    """Test's that get_city_country returns expected format of city and 
    country population."""

    assert get_city_country("santiago", "chile", "5000000") == "santiago, chile - population 5000000"
