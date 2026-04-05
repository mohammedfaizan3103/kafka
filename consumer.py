from kafka import KafkaConsumer

KAFKA_TOPIC="multi_paritions"
KAFKA_BROKER="localhost:9092"
def consume_email():
  grp = input("enter group id: ")
  consumer = KafkaConsumer(KAFKA_TOPIC, bootstrap_servers=KAFKA_BROKER, auto_offset_reset='earliest', enable_auto_commit=True, group_id=grp)
  for message in consumer:
    print(f"Received email: {message.value.decode('UTF-8')}")
  consumer.close()

if __name__ == "__main__":
  consume_email()