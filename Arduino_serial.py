import requests

# Replace with the IP address of your ESP32


def MCU_on(state="on"):
    esp32_ip = "192.168.11.193"
    url = f"http://{esp32_ip}/{state}"
    try:
        response = requests.get(url, timeout=5)
        print(f"Request to {url} sent. Response: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Error connecting to ESP32: {e}")

temp_var = []
if __name__ == "__main__":
    print("Toggling LED...")
    
    while True:
        
        try:
            print(temp_var)
            temp_var = input()
            print(temp_var)
        except:
            pass

        if temp_var == "p":
            MCU_on()
            temp_var = []
        
    # You can call toggle_led("off") to turn it off
