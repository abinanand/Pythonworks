emails = ["a@gmail.com", "b@yahoo.com", "c@gmail.com", "d@outlook.com", "b@yahoo.com"]

unique_emails = []
duplicates = []

for email in emails:
    if email not in unique_emails:
        unique_emails.append(email)

print("Unique Emails:", unique_emails)

for email in emails:
    if emails.count(email) > 1 and email not in duplicates:
        duplicates.append(email)

print("Duplicate Emails:", duplicates)

