import requests

def get_customer(customer_id):
    url = f"https://jsonplaceholder.typicode.com/users/{customer_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        customer = response.json()

        print("Customer Name:", customer["name"])
        print("Email:", customer["email"])

    except requests.exceptions.HTTPError:
        print("Customer not found!")

    except requests.exceptions.Timeout:
        print("The request timed out. Please try again.")

    except requests.exceptions.RequestException:
        print("Unable to connect to the API.")


try:
    customer_id = int(input("Enter customer ID: "))
    get_customer(customer_id)

except ValueError:
    print("Please enter a valid number.")