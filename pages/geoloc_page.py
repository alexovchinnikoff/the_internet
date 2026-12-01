# pages/geoloc_page.py
class GeolocPageElms:
    PAGE_HEADER = "//h3[contains(text(), 'Geolocation')]"
    PAGE_TEXT = "//p[contains(text(), 'Click the button to get your current latitude and longitude')]"
    BUTTON = "//div[@id='content']/button[@onlick='getLocation()']"