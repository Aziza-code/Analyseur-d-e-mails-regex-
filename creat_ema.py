
emails=["test@gmail.com",
"hello@yahoo.com",
"invalid-email",
"foo@outlook.com"]
with open("emails.text","w", encoding="utf-8") as f:
    for em in emails:
        f.write(em +"\n")