class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        self.average_grade = 0

    def rate_lecture(self, lector, course, grade):
        if isinstance(lector, Lecturer) and course in lector.courses_attached and course in self.courses_in_progress:
            if course in lector.grades:
                lector.grades[course] += [grade]
                lector.average_grades()
            else:
                lector.grades[course] = [grade]
                lector.average_grades()
        else:
            return 'Ошибка'

    def average_grades(self):
        grade=0
        course_lenght = 0
        for courses, grades in self.grades.items():
            grade += sum(grades)
            course_lenght += len(self.grades[courses])
        self.average_grade = grade/course_lenght
        return self.average_grade

    def __str__(self):

        return (f' Имя: {self.name} \n Фамилия: {self.surname} \n '
                f'Средняя оценка за домашние задания: {round(self.average_grade, 1)} \n '
                f'Курсы в процессе обучения: {", ".join(self.courses_in_progress)} \n '
                f'Завершенные курсы: {", ".join(self.finished_courses)}')

    def __eq__(self, other):
        return self.average_grade == other.average_grade

    def __gt__(self, other):
        return self.average_grade > other.average_grade

    def __le__(self, other):
        return self.average_grade < other.average_grade

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []
        self.grades = {}
        self.average_grade = 0

    def average_grades(self):
        grade = 0
        course_lenght = 0
        for courses, grades in self.grades.items():
            grade += sum(grades)
            course_lenght += len(self.grades[courses])
        self.average_grade = grade/course_lenght
        return self.average_grade

    def __str__(self):
        return (f' Имя: {self.name} \n Фамилия: {self.surname} \n '
                f'Средняя оценка за лекции: {self.average_grade}')

    def __eq__(self, other):
        return self.average_grade == other.average_grade

    def __gt__(self, other):
        return self.average_grade > other.average_grade

    def __le__(self, other):
        return self.average_grade < other.average_grade

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.courses_attached = []

    def __str__(self):
        return f' Имя: {self.name} \n Фамилия: {self.surname}'

    def rate_students(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
                student.average_grades()
            else:
                student.grades[course] = [grade]
                student.average_grades()
        else:
            return 'Ошибка'

def average_grade_on_course (student_list, course_name):
    sum_grade = 0
    sum_students = 0
    for student in student_list:
        if course_name in student.courses_in_progress or course_name in student.finished_courses:
            average_grade = sum(student.grades[course_name])/len(student.grades[course_name])
            sum_grade += average_grade
            sum_students += 1
    print(f'Средний бал у студентов на курсе: {course_name} - {round((sum_grade/sum_students),1)}')

def average_grade_on_lecturer (lecturer_list, course_name):
    sum_grade = 0
    sum_lectors = 0
    for lector in lecturer_list:
        if course_name in lector.courses_attached:
            average_grade = sum(lector.grades[course_name])/len(lector.grades[course_name])
            sum_grade += average_grade
            sum_lectors +=1
    print(f'Средний балл среди преподавателей на курсе: {course_name} - {round((sum_grade/sum_lectors), 1)}')

# Задание № 1.

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []

#Задание № 2.

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
student.finished_courses += ['Введение в программирование']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer.grades)  # {'Python': [7]}

#Задание № 3.

print(lecturer)
print(reviewer)
print(student)

#Задание № 4.

student_1 = Student('Андрей', 'Петров', 'Male')
student_1.courses_in_progress += ['Python', 'Git', 'Java', 'Sql']
#student_1.courses_in_progress += ['Git']
student_1.finished_courses += ['C++']

student_2 = Student('Сергей ', 'Сергеев', 'Male')
student_2.courses_in_progress += ['Python', 'Git', 'Java', 'Sql']
#student_2.courses_in_progress += ['Git']
student_2.finished_courses += ['C++']

student_3 = Student('Федор ', 'Федоров', 'Male')
student_3.courses_in_progress += ['C++', 'Python', 'Java', 'Sql']
#student_3.courses_in_progress += ['Git']
student_3.finished_courses += ['Git']

lector_1 = Lecturer('Иван', 'Дмитриев')
lector_1.courses_attached += ['Python', 'Java', 'SQL']
lector_2 = Lecturer('Елена', 'Тартуева')
lector_2.courses_attached += ['Python', 'Java', 'GIT']
lector_3 = Lecturer('Борис', 'Бритвин')
lector_3.courses_attached += ['Python', 'Java', 'SQL']

reviewer_1 = Reviewer('Алексей', 'Забугорный')
reviewer_2 = Reviewer('Илья', 'Муромский')
reviewer_3 = Reviewer('Алексей', 'Попов')

reviewer_1.courses_attached += ['Python', 'Java', 'SQL']
reviewer_2.courses_attached += ['Python', 'Java', 'SQL']
reviewer_3.courses_attached += ['Python', 'Java', 'SQL']

reviewer_1.rate_students(student_1, 'Python', 9)
reviewer_2.rate_students(student_1, 'Python', 8)
reviewer_3.rate_students(student_2, 'Python', 10)
reviewer_1.rate_students(student_2, 'Python', 9)
reviewer_2.rate_students(student_3, 'Python', 8)
reviewer_3.rate_students(student_3, 'Python', 10)

student_1.rate_lecture(lector_1, 'Python', 10)
student_2.rate_lecture(lector_1, 'Python', 7)
student_3.rate_lecture(lector_2, 'Python', 9)
student_1.rate_lecture(lector_2, 'Python', 10)
student_2.rate_lecture(lector_3, 'Python', 8)
student_3.rate_lecture(lector_3, 'Python', 9)
print(student_1)
print(student_2)
print(lector_1)
print(lector_2)
print(reviewer_1)
print(reviewer_2)
average_grade_on_course([student_1, student_2, student_3], 'Python')
average_grade_on_lecturer([lector_1, lector_2, lector_3], 'Python')

