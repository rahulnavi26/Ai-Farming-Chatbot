import requests

# Replace with the actual image path you placed
image_path = r"C:\job\test_dataset\tomato_leaf.jpg"  

url = "http://127.0.0.1:5000/predict"
files = {"file": open(image_path, "rb")}
data = {"language": "en"}

response = requests.post(url, files=files, data=data)
print(response.json())
