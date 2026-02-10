import os
import json
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://outline.uwaterloo.ca/"
COOKIES = None

os.makedirs("saves", exist_ok=True)
with open("cookies.json", "r") as f:
    COOKIES = { i['name']: i['value'] for i in json.load(f) }

r = requests.get(f"{BASE_URL}viewer/api/search/?q=", cookies=COOKIES)
courses = r.json()
with open("courses.json", "w", encoding="utf-8") as f:
    json.dump(courses, f, indent=4)

for course in courses:
    print(f"{course['courses']}: {course['title']}")
    os.makedirs(f"saves/{course['term']}", exist_ok=True)

    r1 = requests.get(f"{BASE_URL}{course['url']}", cookies=COOKIES)
    with open(f"saves/{course['term']}/{course['courses'].replace(' ', '_').replace('/', '').replace('__', '_')}.html", "w", encoding="utf-8") as f:

        # Insert all the CSS code from the original page
        soup = BeautifulSoup(r1.text, 'html.parser')
        css_links = soup.find_all('link', rel='stylesheet')
        for css_link in css_links:
            r = requests.get(f"{BASE_URL}{css_link['href']}", cookies=COOKIES)
            style_tag = soup.new_tag('style')
            style_tag.string = r.text
            css_link.replace_with(style_tag)

        f.write(soup.prettify())
