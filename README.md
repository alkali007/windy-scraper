# Windy Scraper

This project is a Scrapy + Playwright-based scraper for retrieving data from Windy.  
Follow the instructions below to clone the repository, set up the environment, and run the crawler.

---

## Clone the Repository
```bash
git clone https://github.com/alkali007/windy-scraper.git
cd windy-scraper
```

## Installation

### 1. Create Conda Environment
```bash
conda create -n windy-scraper -f requirement.txt
```

### 2. Activate the Environment
```bash
conda activate windy-scraper
```

### 3. Install Required Packages
```bash
conda install scrapy
conda install microsoft::playwright -y
pip install scrapy-playwright
playwright install chromium
```

---

## Running the Scraper

### 1. Navigate to the Root Directory
Make sure you are in the top-level directory that contains `scrapy.cfg`, e.g.:
```bash
cd windy-scraper
```

### 2. Run the Spider
Pass latitude and longitude as arguments:

```bash
scrapy crawl windy -a lat=YOUR_LAT -a lon=YOUR_LON -O OUTPUT_FILE.json
```

### Example:
```bash
scrapy crawl windy -a lat=-6.117 -a lon=106.152 -O output.json
```

---

## Output
The scraper will output a JSON file (or any Scrapy-supported format) based on the filename provided in the `-O` parameter.

---

## Notes
- Ensure Playwright installs Chromium correctly before running the spider.

