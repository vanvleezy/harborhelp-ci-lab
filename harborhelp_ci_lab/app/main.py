from services import create_request, assign_volunteer, build_daily_schedule


def demo():
    requests = [
        create_request("R1", "food", "high", "east"),
        create_request("R2", "delivery", "medium", "west"),
    ]
    volunteers = [
        {"id": "V1", "name": "Ava", "zones": ["east", "north"], "active": True},
        {"id": "V2", "name": "Leo", "zones": ["west"], "active": True},
    ]
    assignments = [assign_volunteer(r, volunteers) for r in requests]
    schedule = build_daily_schedule(requests)
    return assignments, schedule


if __name__ == "__main__":
    print(demo())
