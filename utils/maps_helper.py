import webbrowser
import urllib.parse

def open_hospitals_nearby(location: str = "your location"):
    """
    Opens Google Maps in a web browser showing nearby hospitals.

    Args:
        location (str): A location name or place (e.g., city, zip code, landmark).
                        Default is "your location".
    """
    if not location.strip():
        location = "your location"
    
    query = f"hospitals near {location}"
    url = "https://www.google.com/maps/search/" + urllib.parse.quote(query)
    webbrowser.open(url)
