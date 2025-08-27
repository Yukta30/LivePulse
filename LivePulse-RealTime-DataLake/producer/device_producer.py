import os, time, random, json, datetime
from kafka import KafkaProducer

BOOTSTRAP = os.getenv('KAFKA_BOOTSTRAP_SERVERS','kafka:9092')
TOPIC = os.getenv('KAFKA_TOPIC','device-events')

producer = KafkaProducer(bootstrap_servers=BOOTSTRAP, value_serializer=lambda v: json.dumps(v).encode('utf-8'))

devices = [f'device-{i}' for i in range(1,11)]
statuses = ['online', 'offline']

def make_event(i):
    return {
        'device_id': random.choice(devices),
        'ts': datetime.datetime.utcnow().isoformat() + 'Z',
        'status': random.choice(statuses),
        'battery': round(random.uniform(5,100),2)
    }

if __name__=='__main__':
    i=0
    try:
        while True:
            ev = make_event(i)
            producer.send(TOPIC, ev)
            if i % 20 == 0:
                print('sent:', ev)
            i+=1
            time.sleep(0.15)
    except KeyboardInterrupt:
        print('Stopping producer...')
