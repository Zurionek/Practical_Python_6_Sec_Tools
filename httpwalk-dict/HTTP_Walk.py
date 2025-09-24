import requests

with open("httpwalk-dict.txt", "r") as f:
    list_of_items = [line.strip() for line in f]

URL = "https://py10-day6-577570284557.europe-west1.run.app/ex2"


def find_flag(URL, list_of_items):
    for name in list_of_items:
        url_to_check = f"{URL}/{name}"

        response = requests.get(url_to_check)

        if response.ok:
            html_content = response.text
            if "HexA" in html_content:
                print(url_to_check)
                return html_content
        elif response.status_code == 403:
            print(f"{url_to_check}")
            print(f"Status code: {response.status_code}")
            found_flag = find_flag(url_to_check,list_of_items)
            if found_flag:
                return found_flag


final_flag = find_flag(URL,list_of_items)

if final_flag:
    print(final_flag)
