groupmates = [
    {
        "name": "Диана",
        "group": "2253",
        "age": 28,
        "marks": [5, 3, 4, 5, 4]
    },
    {
        "name": "Сергей",
        "group": "2253",
        "age": 45,
        "marks": [4, 3, 3, 4, 3]
    },
    {
        "name": "Дмитрий",
        "group": "2257",
        "age": 23,
        "marks": [3, 3, 4, 5, 4]
    },
    {
        "name": "Максим",
        "group": "2254",
        "age": 25,
        "marks": [5, 5, 4, 3, 4]
    },
    {
        "name": "Анна",
        "group": "2251",
        "age": 24, 
        "marks": [3, 5, 5, 3, 5]
    } 
]
def print_students(students):
    print(
        "Имя студента".ljust(20),
        "Группа".ljust(10),
        "Возраст".ljust(10),
        "Оценки".ljust(25)
    )
    print("-" * 65)
    for student in students:
        print(
            student["name"].ljust(20),
            student["group"].ljust(10),
            str(student["age"]).ljust(10),
            str(student["marks"]).ljust(25)
        )
    print()

print_students(groupmates)

def filter_by_average_mark(students, min_average):
    result = []
    for student in students:
        average = sum(student["marks"]) / len(student["marks"])
        if average > min_average:
            result.append(student)
    return result

filtered = filter_by_average_mark(groupmates, 4.1)
print("Студенты со средним баллом выше 4.1:")
print_students(filtered)