from faker import Faker
from pathlib import Path

import pytest

fake = Faker("en_US")
# Faker.seed(19)

countries = [
    "India", "United States", "Canada", "Australia", "Israel",
    "New Zealand", "Singapore"
]


@pytest.fixture(scope="session")
def test_user():
    return {
        "firstname": "Michael",
        "lastname": "Glover",
        "email": "dixonphillip@hotmail.com",
        "title": "Mr.",
        "password": "7C7*CBU2^#SG9Id*",
        "birthday": "1994-07-06",
        "newsletter": True,
        "special_offers": True,
        "company": "Finley, Hall and Gardner",
        "address": "63227 Amy Mount",
        "country": "United States",
        "city": "Bullockville",
        "state": "North Dakota",
        "zipcode": "63440",
        "mobile_number": "675.468.2031x07671"
    }


@pytest.fixture(scope="function")
def test_data():
    return {
        "firstname": fake.first_name_male(),
        "lastname": fake.last_name_male(),
        "email": fake.free_email(),
        "title": fake.prefix_male(),
        "password": fake.password(length=16, special_chars=True, upper_case=True, lower_case=True, digits=True),
        "birthday": fake.date_of_birth(minimum_age=18, maximum_age=70).isoformat(),
        "newsletter": fake.boolean(chance_of_getting_true=100),
        "special_offers": fake.boolean(chance_of_getting_true=100),
        "company": fake.company(),
        "address": fake.street_address(),
        "country": fake.random_element(countries),
        "city": fake.city(),
        "state": fake.state(),
        "zipcode": fake.postalcode(),
        "mobile_number": fake.phone_number()
    }


@pytest.fixture(scope="function")
def test_contact():
    return {
        "fullname": fake.name(),
        "email": fake.free_email(),
        "subject": fake.text(max_nb_chars=50),
        "message": fake.sentence(nb_words=100, variable_nb_words=True),
        "file_path": file_data()
    }


def file_data():
    TEST_FILE_PATH = Path(__file__).parents[1] / "tests/test_files"
    file_name = fake.file_name(category="text")
    file_contents = fake.sentence(nb_words=400, variable_nb_words=True)

    full_file_path = TEST_FILE_PATH / file_name
    with full_file_path.open("w", encoding="utf-8") as fwrite:
        fwrite.write(file_contents)

    return full_file_path.absolute()


@pytest.fixture(scope="function")
def test_review(test_user):
    """
    Generate a review comprised of a full name, email address and review comments
    """
    return {
        "name": f"{test_user['firstname']} {test_user['lastname']}",
        "email": test_user["email"],
        "review": fake.sentence(nb_words=100, variable_nb_words=True)
    }
