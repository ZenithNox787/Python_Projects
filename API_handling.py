import requests
url ="https://api.freeapi.app/api/v1/public/randomusers/13"
def fetch_user(url):
    response = requests.get(url)
    data = response.json()
    if data["success"] and "data" in data:
        user_data = data["data"]
        user_name = user_data["login"]["username"]
        user_location = user_data["location"]["country"]
        return user_name, user_location

def main(*args):
    try:
        name , location = fetch_user(*args)
        print(f"Name:{name}\nCountry:{location}")
    except Exception as err:
        print(err)

if __name__ == "__main__":
    main(url)