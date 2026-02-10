# UWaterloo Course Outline Scraper

This is a simple script to scrape all your course outlines from [https://outline.uwaterloo.ca/](https://outline.uwaterloo.ca/)

Setup process is similar to my [LEARN scraper](https://github.com/amolvenkataraman/singularity). Open the [outline page](https://outline.uwaterloo.ca/) in your browser and use [this extension](https://chromewebstore.google.com/detail/export-cookie-json-file-f/nmckokihipjgplolmcmjakknndddifde) to download a JSON file of all your cookies (DO NOT share this file anywhere and delete it when done), save it as `cookies.json`, run `pip install -r requirements.txt`, and finally `python3 main.py`. The course outlines for all the courses you have ever been enrolled in will be saved inside the `saves` folder.
