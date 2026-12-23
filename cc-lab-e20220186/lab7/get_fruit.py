import json
import requests

url = 'https://wolz5c1og9.execute-api.us-east-1.amazonaws.com/v1'
fruit = 'Apple'
color = 'Red'

response = requests.get(
    f'{url}/fruit/{fruit}',
    params={'color': color}
)

print('Status:', response.status_code)
print(json.dumps(response.json(), indent=4))