def create_awesome_students():
    students = ["Prudhvi", "Rahul", "Kiran"]

    awesome_students = [student + " is awesome!" for student in students]

    return awesome_students


print('Exercise 6:', create_awesome_students())