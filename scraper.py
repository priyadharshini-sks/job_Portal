import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def scrape_indeed(job_title="Data Analyst", location="Chennai", pages=1):
    jobs = []
    for page in range(pages):
        # Build URL for Indeed
        url = f"https://in.indeed.com/jobs?q={job_title}&l={location}&start={page*10}"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Find job listings
        for card in soup.find_all('div', class_='job_seen_beacon'):
            jobs.append({
                "Title": card.find('h2').text.strip() if card.find('h2') else None,
                "Company": card.find('span', class_='companyName').text.strip() if card.find('span', class_='companyName') else None,
                "Location": card.find('div', class_='companyLocation').text.strip() if card.find('div', class_='companyLocation') else None,
                "Salary": card.find('div', class_='salary-snippet').text.strip() if card.find('div', class_='salary-snippet') else 'Not mentioned',
                "Posted": card.find('span', class_='date').text.strip() if card.find('span', class_='date') else None
            })
        time.sleep(2)  # Avoid being blocked
    
    # Save to CSV
    df = pd.DataFrame(jobs)
    df.to_csv("jobs.csv", index=False)
    return df