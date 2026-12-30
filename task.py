import requests
import json

# Base URL for the API
BASE_URL = "https://tracking.bosta.co/shipments/track/"

# Test Data
tracking_numbers = ["6636234", "7234258", "9442984", "1094442"]
invalid_tracking_number = "0000000"

# Headers
headers = {
    "Content-Type": "application/json",
    "X-Requested-By": "Landmark",
    "Accept": "application/json"
}

def test_tracking_numbers():
    #Test tracking API for multiple tracking numbers.
    for tracking_number in tracking_numbers:
        response = requests.get(BASE_URL + tracking_number, headers=headers)

        print(f"Testing tracking number: {tracking_number}")
        print(f"Response Status Code: {response.status_code}")
        print(f"Response Body: {response.text}\n")

        # Log failure but don't stop execution
        if response.status_code != 200:
            print(f"Tracking number {tracking_number} failed with status {response.status_code}\n")

def test_invalid_tracking_number():
    # Test response when an invalid tracking number is used, logging errors but continuing.
    response = requests.get(BASE_URL + invalid_tracking_number, headers=headers)

    print(f"Testing invalid tracking number: {invalid_tracking_number}")
    print(f"Response Status Code: {response.status_code}")
    print(f"Response Body: {response.text}\n")

    if response.status_code != 404:
        print(f"Warning: Expected 404 but got {response.status_code} for invalid tracking number.\n")
    else:
        print(f"Invalid tracking number {invalid_tracking_number} correctly returned 404.\n")

def test_response_time():
    # Test that the response time is within an acceptable range.
    tracking_number = tracking_numbers[0]
    response = requests.get(BASE_URL + tracking_number, headers=headers)

    response_time = response.elapsed.total_seconds()
    print(f"Testing response time for tracking number: {tracking_number}")
    print(f"Response Time: {response_time:.4f} seconds\n")

    if response_time >= 0.1:
        print(f"Response time exceeded 100ms ({response_time:.4f}s)\n")
    else:
        print(f"Response time for {tracking_number} is within 100ms.\n")



test_tracking_numbers()
test_invalid_tracking_number()
test_response_time()