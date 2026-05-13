import re
file = open("input.txt", "r")
content = file.read()


emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", content)

output = open("emails.txt", "w")

for email in emails:
    output.write(email + "\n")


file.close()
output.close()

print("Email addresses extracted successfully!")
print("Saved in emails.txt")