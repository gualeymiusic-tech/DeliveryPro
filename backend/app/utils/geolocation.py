def get_nearby_businesses(latitude, longitude, businesses, radius_km=5):
    from app.utils.helpers import distance_km
    nearby = []
    for business in businesses:
        dist = distance_km(latitude, longitude, float(business.latitude), float(business.longitude))
        if dist <= radius_km:
            nearby.append(business)
    return nearby
