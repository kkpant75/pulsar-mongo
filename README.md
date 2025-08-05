# Apache Pulsar -Low Latency Pub/Sub

# What It Does
- Connect Public URL and recieves Json Data and pushes it to Pulsar topic `web-data-topic`
- Sink Application Consume this Topic and Loads this data into MongoDB

### Docker Compose File -Execute docker compose file as
```
docker compose up -d
```

### Auto Producer
Python code connects a Public Web URL vai REST Get Call and Pushes this data into `web-data-topic` every 10 seconds


### Crearte Sink Using Below Command in `pulsar-standalone` container


```
root@bda1a889f2f5:/pulsar#

bin/pulsar-admin sinks create \
  --tenant public \
  --namespace default \
  --name mongo-sink \
  --sink-type mongo \
  --sink-config-file mongo-sink-config.yaml \
  --inputs web-data-topic
```

### Download Mongo Connector Nar From URL

https://archive.apache.org/dist/pulsar/pulsar-2.8.0/connectors/pulsar-io-mongo-2.8.0.nar

### 