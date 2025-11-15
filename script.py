from emailutils import (
    is_valid_email,
    extract_domain,
    extract_username,
    find_emails_in_file
)

# 1. Lire tous les emails depuis emails.txt
emails = find_emails_in_file("emails.text")

# 2. Filtrer les emails valides
valid_emails = [email for email in emails if is_valid_email(email)]

# 3. Classer les emails par domaine
domain_dict = {}

for email in valid_emails:
    domain = extract_domain(email)

    if domain not in domain_dict:
        domain_dict[domain] = []

    domain_dict[domain].append(email)

# 4. Créer un fichier par domaine
for domain, emails_list in domain_dict.items():
    filename = f"{domain}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        for email in emails_list:
            f.write(email + "\n")
    print(f"Fichier généré : {filename}")



