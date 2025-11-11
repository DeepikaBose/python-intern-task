import requests

def fetch_users():
    url = "https://jsonplaceholder.typicode.com/users"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            users = response.json()
            if not users:
                print("No users found.")
                return

            print("Fetched Users:\n")
            count = 1
            for user in users:
                name = user.get("name")
                username = user.get("username")
                email = user.get("email")
                city = user.get("address", {}).get("city")

                if city and city.lower().startswith('s'):
                    print(f"User {count}:")
                    print(f"  Name: {name}")
                    print(f"  Username: {username}")
                    print(f"  Email: {email}")
                    print(f"  City: {city}")
                    print("-" * 25)
                    count += 1
        else:
            print(f"Failed to fetch data. HTTP Status: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print("Error while calling API:", e)

if __name__ == "__main__":
    fetch_users()
