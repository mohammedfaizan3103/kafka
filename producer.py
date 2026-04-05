from kafka import KafkaProducer
import time
import os

KAFKA_TOPIC="multi_paritions"
KAFKA_BROKER="localhost:9092"

def send_email():
  producer = KafkaProducer(bootstrap_servers=KAFKA_BROKER)
  seen = []
  while True:
    if os.path.exists("emails.txt"):
      with open("emails.txt", "r", encoding="UTF-8") as file:
        for email in file:
          email = email.strip()
          if email and email not in seen:
            seen.append(email)
            producer.send(KAFKA_TOPIC, key=f"user{len(seen)%2}".encode(), value=email.encode("UTF-8"))
            print("sent email: ", email)
    time.sleep(2)
  producer.flush()
  producer.close()

if __name__ == "__main__":
  send_email()