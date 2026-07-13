import asyncio
import hashlib
import json
import random
from functools import wraps

SECRET_KEY = "SuperSecretKey123"
FLAG = "cybermux-SlVLTlUkaR1KiDZo-2026"
PASSWORD = "cybermux"


def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper


class User:
    def __init__(self, username, age):
        self.username = username
        self.age = age

    def to_dict(self):
        return {
            "username": self.username,
            "age": self.age
        }


class PremiumUser(User):
    def __init__(self, username, age, subscription):
        super().__init__(username, age)
        self.subscription = subscription

    def to_dict(self):
        data = super().to_dict()
        data["subscription"] = self.subscription
        return data


@logger
def generate_token(username):
    raw = f"{username}:{SECRET_KEY}"
    return hashlib.sha256(raw.encode()).hexdigest()


async def fetch_fake_data():
    await asyncio.sleep(1)
    return {
        "status": "success",
        "value": random.randint(1000, 9999)
    }


def complex_calculation(x):
    values = [i ** 2 for i in range(x)]

    filtered = list(
        filter(lambda n: n % 3 == 0, values)
    )

    return sum(filtered)


def serialize_user(user):
    return json.dumps(user.to_dict(), indent=4)


def check_password():
    max_attempts = 3

    for attempt in range(1, max_attempts + 1):
        password = input(
            f"Password ({attempt}/{max_attempts}) : "
        ).strip()

        if password == PASSWORD:
            print("Access granted.\n")
            return True

        print("Incorrect password.\n")

    print("Too many failed attempts.")
    return False


async def main():
    if not check_password():
        input("Press Enter to exit...")
        return

    user = PremiumUser(
        username="Cybermux",
        age=22,
        subscription="Premium"
    )

    print("User JSON:")
    print(serialize_user(user))

    token = generate_token(user.username)
    print(f"\nGenerated token:\n{token}")

    data = await fetch_fake_data()
    print(f"\nFetched data:\n{data}")

    result = complex_calculation(500)
    print(f"\nCalculation result:\n{result}")

    try:
        value = 100 / 5
        print(f"\nDivision result: {value}")
    except Exception as e:
        print(f"Error: {e}")

    input("\nChecks completed. Press Enter to exit...")


if __name__ == "__main__":
    asyncio.run(main())