
import json

def lambda_handler(event, context):
    try:
        body = event

        if "body" in event:
            body = event["body"]
            if isinstance(body, str):
                body = json.loads(body)

        arrival = body["arrival"]
        departure = body["departure"]
        transfer_time = int(body["transfer_time"])
        delay = int(body["delay"])

        def to_minutes(value):
            hours, minutes = map(int, value.split(":"))
            if not (0 <= hours <= 23 and 0 <= minutes <= 59):
                raise ValueError("Invalid time")
            return hours * 60 + minutes

        if transfer_time < 0 or delay < 0:
            raise ValueError("Invalid minutes")

        arrival_minutes = to_minutes(arrival) + delay
        departure_minutes = to_minutes(departure)

        available = (departure_minutes - arrival_minutes) % 1440
        remaining = available - transfer_time

        if remaining >= 15:
            status = "SAFE"
        elif remaining >= 0:
            status = "RISK"
        else:
            status = "MISSED"

        result = {
            "available_time": available,
            "remaining_time": remaining,
            "status": status,
            "message": "Calculated using Fog Mode Lambda"
        }

        return {
            "statusCode": 200,
            "body": json.dumps(result)
        }

    except (KeyError, ValueError, TypeError, json.JSONDecodeError):
        return {
            "statusCode": 400,
            "body": json.dumps({"error": "Invalid journey details"})
        }
