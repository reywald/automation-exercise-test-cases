from faker import Faker

fake = Faker("en_US")
# Faker.seed(19)

countries = [
    "India", "United States", "Canada", "Australia", "Israel",
    "New Zealand", "Singapore"
]


def registered_user_details():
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


def create_user_details():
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
