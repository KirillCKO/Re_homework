def deduplicate_contacts(contacts):
    """
    Убирает дубли по ключу (lastname, firstname, surname).
    """
    unique_contacts = {}
    for row in contacts:
        key = (row[0], row[1], row[2])
        if key not in unique_contacts:
            unique_contacts[key] = row
        else:
            existing = unique_contacts[key]
            for i in range(len(row)):
                if not existing[i] and row[i]:
                    existing[i] = row[i]
            unique_contacts[key] = existing
    return list(unique_contacts.values())
