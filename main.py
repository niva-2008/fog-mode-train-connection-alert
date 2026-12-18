
from datetime import datetime, timedelta

def time_to_minutes(time_text):
    hours, minutes = map(int, time_text.split(":"))
    return hours * 60 + minutes

print("=" * 40)
print("       FOG MODE - TRAIN ALERT")
print("=" * 40)

train_a = input("Enter first train arrival time (HH:MM): ")
train_b = input("Enter connecting train departure time (HH:MM): ")

transfer_time = int(input("Enter platform transfer time (minutes): "))
delay = int(input("Enter estimated delay of first train (minutes): "))

arrival = time_to_minutes(train_a) + delay
departure = time_to_minutes(train_b)

# Handle journeys crossing midnight
available_time = (departure - arrival) % 1440
remaining_time = available_time - transfer_time

print("\n========== CONNECTION REPORT ==========")
print("Available connection time:", available_time, "minutes")
print("Platform transfer time:", transfer_time, "minutes")
print("Estimated delay:", delay, "minutes")
print("Remaining time:", remaining_time, "minutes")

if remaining_time >= 15:
    print("\nSTATUS: SAFE")
    print("You have enough time to catch your connecting train.")
elif remaining_time >= 0:
    print("\nSTATUS: RISK")
    print("Hurry! Your connection may be difficult.")
else:
    print("\nSTATUS: MISSED")
    print("You may miss your connecting train.")

print("=======================================")

