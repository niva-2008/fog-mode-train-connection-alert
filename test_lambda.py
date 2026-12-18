
import json
from lambda_function import lambda_handler

event = {
    "arrival": "10:00",
    "departure": "10:20",
    "transfer_time": 15,
    "delay": 10
}

response = lambda_handler(event, None)

print("AWS LAMBDA TEST")
print("Status Code:", response["statusCode"])
print("Result:", json.loads(response["body"]))


