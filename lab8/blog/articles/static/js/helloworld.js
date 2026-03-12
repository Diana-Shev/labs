var groupmates = [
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
];

var rpad = function(str, length) {
    str = str.toString();
    while (str.length < length)
        str = str + ' ';
    return str;
};

var printStudents = function(students) {
    console.log(
        rpad("Имя студента", 15),
        rpad("Группа", 8),
        rpad("Возраст", 8),
        rpad("Оценки", 20)
    );
    for (var i = 0; i <= students.length - 1; i++) {
        console.log(
            rpad(students[i]['name'], 15),
            rpad(students[i]['group'], 8),
            rpad(students[i]['age'], 8),
            rpad(students[i]['marks'], 20)
        );
    }
    console.log('\n');
};

printStudents(groupmates);

var filterByGroup = function(students, group) {
    var result = [];
    for (var i = 0; i <= students.length - 1; i++) {
        if (students[i]['group'] === group) {
            result.push(students[i]);
        }
    }
    return result;
};

var filtered = filterByGroup(groupmates, "2253");
console.log("Студенты группы 2253:");
printStudents(filtered);
