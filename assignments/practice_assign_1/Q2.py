lines = [
    'asha VERMA; ASHA.V@Example.COM; +91 98765-43210 ; pune',
    'ravi kumar; ravi@@corp.in; 9123456780; Mumbai',
    'meera; meera@mail; 9123456780; Delhi',
    'john doe; john@x.org ; 312345; Goa',
    'Neha Rao; neha.rao@firm.co.in; 919876501234;nashik',
    'amit; amit@site.com; 9876543210'
]


def clean_customer(raw):
    # Split record into fields
    fields = raw.split(';')
    if len(fields) != 4:
        return None

    name = fields[0].strip()
    email = fields[1].strip().lower()
    phone = fields[2].strip()
    city = fields[3].strip()

    # Validate Name
    words = name.split()
    if len(words) == 0:
        return None
    for word in words:
        if not word.isalpha():
            return None
    name = name.title()

    # Validate City
    if city == '':
        return None
    city = city.title()

    # Validate Email
    if email.count('@') != 1:
        return None
    parts = email.split('@')
    username = parts[0]
    domain = parts[1]
    if username == '':
        return None
    if '.' not in domain:
        return None
    if domain[0] == '.' or domain[-1] == '.':
        return None

    # Validate Phone
    phone = phone.replace(' ', '')
    phone = phone.replace('-', '')
    if phone.startswith('+91'):
        phone = phone[3:]
    elif len(phone) == 12 and phone.startswith('91'):
        phone = phone[2:]

    if len(phone) != 10:
        return None
    if not phone.isdigit():
        return None
    if phone[0] not in '6789':
        return None

    # Return cleaned dictionary
    return {
        'name': name,
        'email': email,
        'phone': phone,
        'city': city
    }


# Process all customer records
rejected = 0
for record in lines:
    result = clean_customer(record)
    if result is not None:
        print(result)
    else:
        rejected += 1

print("Rejected:", rejected)