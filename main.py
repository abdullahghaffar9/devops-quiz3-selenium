from fastapi import FastAPI, HTTPException
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

app = FastAPI()

def get_summary(text):
    if not text:
        return "No content available."
    # Basic summarization: First 300 characters
    return (text[:300] + '...') if len(text) > 300 else text

@app.get("/get")
def get_news(keyword: str):
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
    
    service = Service("/usr/bin/chromedriver")
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    try:
        # 1. Search Such TV
        search_url = f"https://www.suchtv.pk/search.html?searchword={keyword}&searchphrase=all"
        driver.get(search_url)
        
        # 2. Extract first result
        # Such TV results are usually in a table or list within the 'search-results' class
        wait = WebDriverWait(driver, 15)
        first_result = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".search-results a, td a, .result-title a")))
        
        article_url = first_result.get_attribute("href")
        # Ensure it's an absolute URL
        if not article_url.startswith("http"):
            article_url = "https://www.suchtv.pk" + article_url

        # 3. Fetch content for summary
        driver.get(article_url)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "p")))
        
        paragraphs = driver.find_elements(By.TAG_NAME, "p")
        # Filter out very short lines (menus/ads)
        content_parts = [p.text for p in paragraphs if len(p.text) > 40]
        full_text = " ".join(content_parts[:3])
        
        return {
            "registration": "FA23-BAI-059",
            "newssource": "Such TV Pakistan",
            "keyword": keyword,
            "url": article_url,
            "summary": get_summary(full_text)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        driver.quit()
