
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time
import csv

# Setup Chrome driver
def setup_driver():
    options = uc.ChromeOptions()
    options.add_argument("--no-sandbox")
    driver = uc.Chrome(options=options)
    return driver

# Navigate to product page
def get_product(driver, url):
    driver.get(url)
    driver.maximize_window()
    time.sleep(3)

# Extract comments from current page
def get_comments(driver):
    time.sleep(2)
    comments = []
    elements = driver.find_elements(By.CLASS_NAME, 'content')
    
    for elem in elements:
        text = elem.text.strip()
        if text and text not in ['4.7/5', '4.6/5', '4.6/5', '18 Ratings', '30 Ratings']:
            comments.append(text)
    
    return comments

# Click next page button
def next_page(driver):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(1)
    
    xpath = '//*[@id="module_product_review"]//button[contains(@class, "next-pagination-item next")]'
    button = driver.find_element(By.XPATH, xpath)
    driver.execute_script("arguments[0].click();", button)
    time.sleep(2)

# Save to CSV
def save_csv(comments, filename="daraz_comments.csv"):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['No', 'Comment'])
        for i, comment in enumerate(comments, 1):
            writer.writerow([i, comment])
    print(f"Saved {len(comments)} comments to {filename}")

# Main scraping function
def scrape(url):
    driver = setup_driver()
    all_comments = []
    page = 1
    
    get_product(driver, url)
    
    while True:
        print(f"Scraping page {page}...")
        comments = get_comments(driver)
        all_comments.extend(comments)
        print(f"Found {len(comments)} comments on page {page}")
        
        try:
            next_page(driver)
        except:
            break
        
        page += 1
    
    save_csv(all_comments)
    print(f"\nTotal comments: {len(all_comments)}")
    driver.quit()

# Run
if __name__ == "__main__":
    url = "https://www.daraz.com.bd/products/mercusys-ac12-ac1200-i373299504.html"
    scrape(url)
