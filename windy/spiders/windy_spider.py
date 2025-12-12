import scrapy
from scrapy_playwright.page import PageMethod

class WindySpider(scrapy.Spider):
    name = "windy"

    async def start(self):
        lat = getattr(self, 'lat')
        lon = getattr(self, 'lon')

        yield scrapy.Request(
            url=f"https://www.windy.com/multimodel/{lat}/{lon}",
            meta={
                "playwright": True, # This tells Scrapy to use the browser,
		"playwright_include_page": True,
                "playwright_page_methods": [
		PageMethod("wait_for_timeout", 10000)
		]
            },
            callback=self.parse
        )

    async def parse(self, response):
        # Now extracting the data should work
        models = response.css('.models__model-box')

        if not models:
            print("!!! STILL NO DATA - Check the screenshot !!!")
            # Debugging: Save what the bot sees
            page = response.meta["playwright_page"]
            await page.screenshot(path="debug_linux.png")
            await page.close()
            return
        
	# Loop through the model boxes
        for model in response.css('.models__model-box'):
    
    		# 1. Extract the name to use as the KEY (e.g., "GFS 22km")
            model_name = model.css('.legend__days::text').get("").strip()
    
    		# 2. Extract the data safely
    		# For Rain: We must handle empty cells or the list will be too short
            rain_row = model.css('.tr--rain td')
            rain_data = [td.xpath('string()').get().strip() or "0" for td in rain_row]

    		# For Wind: use string() to get text inside nested tags and clean it
            wind_row = model.css('.tr--windCombined td')
            wind_data = [td.xpath('string()').get().strip().replace('#', '') for td in wind_row]

    		# 3. Yield the dictionary using the variable as the key
            yield {
                    model_name: {
                          "days": model.css('.tr--days .sticky-title::text').getall(),
            
            			# Note: Hardcoding these keys is safer than extracting 'legend-left' 
            			# because 'legend-left' appears multiple times and might grab the wrong text.
                          "hours_label": "Hours",
                          "hours": model.css('.tr--hour td::text').getall(),
            
                          "temp_label": "Temperature",
                          "temps": model.css('.tr--temp td::text').getall(),
            
                          "rain_label": "Rain",
                          "rain": rain_data, # Use the fixed list
            
                          "wind_label": "Wind",
                          "wind": wind_data  # Use the fixed list
                          }
             }
        page = response.meta["playwright_page"]
        await page.close()

