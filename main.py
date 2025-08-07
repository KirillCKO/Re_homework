from fio_parser import split_fio
from phone_formatter import format_phone
from deduplicator import deduplicate_contacts
from test_data import contacts_list

# Шаг 1: Преобразуем ФИО в явные поля
contacts_prepared = []
for row in contacts_list:
    lastname, firstname, surname = split_fio(row)
    organization = row[3]
    position = row[4]
    phone = row[5]
    email = row[6]
    contacts_prepared.append([lastname, firstname, surname,
                              organization, position, phone, email])

# Шаг 2: Форматируем телефоны
for row in contacts_prepared:
    row[5] = format_phone(row[5])

# Шаг 3: Удаляем дубли
final_contacts = deduplicate_contacts(contacts_prepared)

# Вывод результата
for contact in final_contacts:
    print(contact)
