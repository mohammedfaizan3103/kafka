def main():
  while True:
    email = input("Enter your email: ")
    if(email == "exit"):
      break
    with open("emails.txt", "a") as f:
      f.write(email + "\n")

if __name__ == "__main__":
  main()