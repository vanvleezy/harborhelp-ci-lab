
def normalize_priority(priority):
    text = priority.strip().lower()
    if text in ["urgent", "high"]:
        return "high"
    if text in ["normal", "medium"]:
        return "medium"
    return "low"


def zone_matches(request_zone, volunteer_zones):
    return request_zone in volunteer_zones
