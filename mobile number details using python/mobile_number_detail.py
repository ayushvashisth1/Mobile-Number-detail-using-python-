import phonenumbers
from phonenumbers import geocoder, carrier, timezone
number = input("Enter the mobile number with country code (e.g., +917494xxxxxx): ")
phone = phonenumbers.parse(number)
time = timezone.time_zones_for_number(phone)
service_provider = carrier.name_for_number(phone, "en")
region = geocoder.description_for_number(phone, "en")
print(f"Time Zone: {time}")
print(f"Service Provider: {service_provider}")
print(f"Region: {region}")
print("End")
