from city_functions import get_city_country


def test_city_country():
    """Test that get_city_country returns expected format of city and country."""

    assert get_city_country("Santiago", "Chile") == "Hyderabad, India."