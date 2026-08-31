import os
import re

folder = os.path.dirname(os.path.abspath(__file__))

# File paths
input_file = os.path.join(folder, "emails.txt")
output_file = os.path.join(folder, "extracted_emails.txt")


if not os.path.exists(input_file):
    with open(input_file, "w") as file:
        file.write("""Hello students.

Contact Rahul at rahul@gmail.com
Contact Shweta at shweta123@gmail.com
Teacher email is teacher@college.com

Thank you.
""")

    print("emails.txt was created automatically.")
with open(input_file, "r") as file:
    text = file.read()

emails = re.findall(
    r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
    text
)

with open(output_file, "w") as file:
    for email in emails:
        file.write(email + "\n")
        
print("\nEmail addresses found:")

for email in emails:
    print(email)

print("\nTask completed successfully!")
print("Total emails extracted:", len(emails))
print("Saved in extracted_emails.txt")
