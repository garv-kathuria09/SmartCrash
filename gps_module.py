# Define a function named get_location to simulate getting a GPS coordinate
def get_location():
   
    return {"lat": 28.6139, "lon": 77.2090, "city": "New Delhi"}

# Define a function named get_google_maps_link that takes lat and lon arguments
def get_google_maps_link(lat, lon):
   
    return f"https://www.google.com/maps/search/?api=1&query={lat},{lon}"

# Check if the script is being executed directly rather than being imported by another file
if __name__ == "__main__":
   
    location_data = get_location()
    
    latitude = location_data["lat"]
    
    longitude = location_data["lon"]
    
    print(f"Current GPS Location: Latitude = {latitude}, Longitude = {longitude}")
    
    map_link = get_google_maps_link(latitude, longitude)
    
    print(f"Google Maps Link: {map_link}")
