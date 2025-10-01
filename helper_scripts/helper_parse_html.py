import requests
import json

from bs4 import BeautifulSoup
from datetime import datetime

from parse_html import mehr_inhalt_laden


URL = "https://www.cyberforum.de/mitglieder"
file = "cyberforum_text.txt"
file_mitglieder = "cyberforum_mitglieder.json"


def save_home_page_text(url, file):
    page = requests.get(url)
    with open(file, "w") as f:
        f.write(page.text)

def get_links_for_mitglieder(url):
    links = []
    page = requests.get(url)
    soup = BeautifulSoup(page.content, "html.parser")
    for link in soup.find_all('a'):
        if URL in str(link.get('href')):
            links.append(str(link.get('href')))
    return links

def find_company_name(url):
    page = requests.get(url)
    soup = BeautifulSoup(page.content, "html.parser")
    return soup.find("title").text.strip().split("|")[0]

def find_branche_gruendsjahr_mitarbeiter(url):
    page = requests.get(url)
    soup = BeautifulSoup(page.content, "html.parser")
    branche, gruendsjahr, mitarbeite = None, None, None
    # [soup.find_all(class_="pull-right")[i].text for i in range(0,3)]
    for i in range(len(soup.find_all(class_="pull-right"))):
        if "Branche:" in soup.find_all(class_="pull-right")[i].parent.text:
            branche = soup.find_all(class_="pull-right")[i].text
        if "Gründungsjahr:" in soup.find_all(class_="pull-right")[i].parent.text:
            gruendsjahr = int(soup.find_all(class_="pull-right")[i].text)
        if "Feste Mitarbeiter:" in soup.find_all(class_="pull-right")[i].parent.text:
            mitarbeite = int(soup.find_all(class_="pull-right")[i].text)
        
    return branche, gruendsjahr, mitarbeite, str(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


def companies_records(url):
    mitglieder_links = set(get_links_for_mitglieder(url))
    mitglieder = {}
    for link in mitglieder_links:
        mitglieder[find_company_name(link)] = find_branche_gruendsjahr_mitarbeiter(link)

    with open(file_mitglieder, 'a', encoding="utf-8") as f:
        json.dump(mitglieder, f, indent=4, ensure_ascii=False)

def find_name_branche_gruendsjahr_mitarbeiter(url):
    page = requests.get(url)
    soup = BeautifulSoup(page.content, "html.parser")
    name, branche, gruendsjahr, mitarbeite = None, None, None, None
    name = soup.find("title").text.strip().split("|")[0]
    for i in range(len(soup.find_all(class_="pull-right"))):
        if "Branche:" in soup.find_all(class_="pull-right")[i].parent.text:
            branche = soup.find_all(class_="pull-right")[i].text
        if "Gründungsjahr:" in soup.find_all(class_="pull-right")[i].parent.text:
            gruendsjahr = int(soup.find_all(class_="pull-right")[i].text)
        if "Feste Mitarbeiter:" in soup.find_all(class_="pull-right")[i].parent.text:
            mitarbeite = int(soup.find_all(class_="pull-right")[i].text)
        
    return name, branche, gruendsjahr, mitarbeite, str(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

def links_all_mehr_inhalt_laden(url):
    list_urls = []
    print(url)
    while True:
        next_url = mehr_inhalt_laden(url)
        if next_url == 1:
            break
        url = "https://www.cyberforum.de/" + next_url # e.g. https://www.cyberforum.de//mitglieder?tx_solr%5Bpage%5D=52
        list_urls.append(url)
        print(url)    
    return list_urls
