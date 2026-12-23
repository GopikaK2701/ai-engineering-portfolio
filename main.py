import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts",
        timeout=10
    )

    response.raise_for_status()

    posts = response.json()

    print("Total Posts:", len(posts))

except requests.exceptions.Timeout:
    print("The request timed out.")

except requests.exceptions.HTTPError:
    print("The server returned an HTTP error.")

except requests.exceptions.RequestException:
    print("Something went wrong with the API request.")