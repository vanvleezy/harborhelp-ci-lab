from utils import normalize_priority, zone_matches


def create_request(request_id, service_type, priority, zone):
    return {
        "id": request_id,
        "service_type": service_type,
        "priority": normalize_priority(priority),
        "zone": zone,
        "status": "open",
    }


def assign_volunteer(request_record, volunteers):
    for volunteer in volunteers:
        if volunteer.get("active") and zone_matches(request_record["zone"], volunteer.get("zones", [])):
            return {"request_id": request_record["id"], "volunteer_id": volunteer["id"]}
    return {"request_id": request_record["id"], "volunteer_id": None}


def build_daily_schedule(requests):
    high = []
    medium = []
    low = []
    for req in requests:
        if req["status"] != "open":
            continue
        if req["priority"] == "high":
            high.append(req)
        elif req["priority"] == "medium":
            medium.append(req)
        else:
            low.append(req)
    return high + medium + low


def summarize_open_requests(requests):
    summary = {"high": 0, "medium": 0, "low": 0}
    for req in requests:
        if req["status"] == "open":
            summary[req["priority"]] += 1
    return summary
