import requests

from bs4 import BeautifulSoup
from datetime import datetime


URL = "https://www.cyberforum.de/mitglieder"

def many_number_companies_records(number_of_companies):
    mitglieder = {}
    mitglieder_page_url = URL

    # iterate over pages (with 10 companies each)
    while True:
        # collect data from all 10 companies on current page. Maximum number_of_companies in dict mitglieder
        mitglieder = process_mitglieder_page(mitglieder_page_url, mitglieder, number_of_companies)
        if len(mitglieder) >= number_of_companies:
            return mitglieder

        next_url = mehr_inhalt_laden(mitglieder_page_url)
        if next_url == 1:
            break
        mitglieder_page_url = "https://www.cyberforum.de/" + next_url

    return mitglieder

def process_mitglieder_page(mitglieder_page_url, mitglieder, number_of_companies):
    name, branche, gruendsjahr, mitarbeitern = None, None, None, None
    mitglieder_links = []
    page = requests.get(mitglieder_page_url)
    soup = BeautifulSoup(page.content, "html.parser")
    for link in soup.find_all('a'):
        if URL in str(link.get('href')):
            mitglieder_links.append(str(link.get('href')))

    mitglieder_links = set(mitglieder_links)
    print(mitglieder_page_url)
    print(mitglieder_links)
    
    for link in mitglieder_links:
        page = requests.get(link)
        soup = BeautifulSoup(page.content, "html.parser")
        name = soup.find("title").text.strip().split("|")[0]
        for i in range(len(soup.find_all(class_="pull-right"))):
            if "Branche:" in soup.find_all(class_="pull-right")[i].parent.text:
                branche = soup.find_all(class_="pull-right")[i].text
            if "Gründungsjahr:" in soup.find_all(class_="pull-right")[i].parent.text:
                gruendsjahr = int(soup.find_all(class_="pull-right")[i].text)
            if "Feste Mitarbeiter:" in soup.find_all(class_="pull-right")[i].parent.text:
                mitarbeitern = int(soup.find_all(class_="pull-right")[i].text)

        mitglieder[name] = (branche, gruendsjahr, mitarbeitern, str(datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        print(len(mitglieder))
        if len(mitglieder) >= number_of_companies:
            return mitglieder
    return mitglieder

def mehr_inhalt_laden(url):
    page = requests.get(url)
    soup = BeautifulSoup(page.content, "html.parser")
    if soup.find(id="tx-solr-pagination") is not None:
        return soup.find(id="tx-solr-pagination").contents[1].get('href')
    else: 
        return 1
