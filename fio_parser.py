def split_fio(row):
    """
    row: список, где первые три элемента — это возможно нечетко заполненные ФИО.
    Возвращает lastname, firstname, surname.
    """
    fio = ' '.join(row[:3]).split()
    lastname = fio[0] if len(fio) > 0 else ''
    firstname = fio[1] if len(fio) > 1 else ''
    surname = fio[2] if len(fio) > 2 else ''
    return lastname, firstname, surname
