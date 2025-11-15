import re

# Expression régulière pour vérifier les emails
EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')

def is_valid_email(email):
    """Retourne True si l'email est valide."""
    return EMAIL_REGEX.match(email) is not None


def extract_username(email):
    """Retourne la partie avant le @."""
    return email.split("@")[0]


def extract_domain(email):
    """Retourne le domaine après le @."""
    return email.split("@")[1]


def find_emails_in_file(path):
    """Lit un fichier et retourne la liste des emails qu’il contient."""
    emails = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                emails.append(line)
    return emails
