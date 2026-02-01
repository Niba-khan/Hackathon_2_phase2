import requests

# Test if the docs endpoint is accessible
try:
    response = requests.get("http://127.0.0.1:8001/docs")
    print(f"Status Code: {response.status_code}")
    print(f"Response Length: {len(response.text)}")
    if response.status_code == 200:
        print("SUCCESS: Docs endpoint is accessible!")
        if "swagger" in response.text.lower():
            print("SUCCESS: Swagger UI detected in response!")
        else:
            print("WARNING: Response received but no Swagger UI detected")
    else:
        print(f"ERROR: Docs endpoint returned status code: {response.status_code}")
except Exception as e:
    print(f"ERROR: Error accessing docs endpoint: {e}")