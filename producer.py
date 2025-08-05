import pulsar
import requests
import time
import json

PULSAR_SERVICE_URL = 'pulsar://pulsar:6650'
TOPIC = 'web-data-topic'

def fetch_web_data(i):
    # Example: Fetch sample JSON data from a public API
    try:
        response = requests.get(f'https://jsonplaceholder.typicode.com/posts/{i}')
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Failed to fetch data, status code: {response.status_code}")
    except Exception as e:
        print(f"Error fetching web data: {e}")
    return None

def produce_messages():
    client = pulsar.Client(PULSAR_SERVICE_URL)
    producer = client.create_producer(TOPIC)
    i=0
    while True:
        i+=1
        data = fetch_web_data(i)
        if data:
            msg = json.dumps(data)
            producer.send(msg.encode('utf-8'))
            print(f"Produced message: {msg}")
        time.sleep(10)

if __name__ == '__main__':
    produce_messages()
