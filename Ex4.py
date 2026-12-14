class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def _average_grade(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def rate_lecture(self, lecturer, course, grade):
        if (
            isinstance(lecturer, Lecturer)
            and course in self.courses_in_progress
            and course in lecturer.courses_attached
            and 1 <= grade <= 10
        ):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
            return None
        else:
            return 'Ошибка'

    def __str__(self):
        avg = round(self._average_grade(), 1)
        in_progress = ", ".join(self.courses_in_progress)
        finished = ", ".join(self.finished_courses)
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {avg}\n"
            f"Курсы в процессе изучения: {in_progress}\n"
            f"Завершенные курсы: {finished}"
        )

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() < other._average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() <= other._average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() == other._average_grade()

    def __ne__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() != other._average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() > other._average_grade()

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._average_grade() >= other._average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _average_grade(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = round(self._average_grade(), 1)
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за лекции: {avg}"
        )

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() < other._average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() <= other._average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() == other._average_grade()

    def __ne__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() != other._average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() > other._average_grade()

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._average_grade() >= other._average_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
            and 1 <= grade <= 10
        ):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
            return None
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


# --- Задание № 4. Полевые испытания ---

def average_student_grade_for_course(students, course):
    all_grades = []
    for student in students:
        if course in student.grades:
            all_grades.extend(student.grades[course])
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)


def average_lecturer_grade_for_course(lecturers, course):
    all_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)


# Создаём по 2 экземпляра каждого класса
student_1 = Student('Ruoy', 'Eman', 'M')
student_2 = Student('Алёхина', 'Ольга', 'Ж')

lecturer_1 = Lecturer('Some', 'Buddy')
lecturer_2 = Lecturer('Иван', 'Иванов')

reviewer_1 = Reviewer('Пётр', 'Петров')
reviewer_2 = Reviewer('Сергей', 'Смирнов')

# Закрепляем курсы
student_1.courses_in_progress += ['Python', 'Git']
student_1.finished_courses += ['Введение в программирование']

student_2.courses_in_progress += ['Python', 'Java']
student_2.finished_courses += ['Введение в программирование']

lecturer_1.courses_attached += ['Python']
lecturer_2.courses_attached += ['Python', 'Java']

reviewer_1.courses_attached += ['Python']
reviewer_2.courses_attached += ['Python', 'Java']

# Студенты ставят оценки лекторам
student_1.rate_lecture(lecturer_1, 'Python', 9)
student_1.rate_lecture(lecturer_2, 'Python', 10)
student_2.rate_lecture(lecturer_1, 'Python', 8)
student_2.rate_lecture(lecturer_2, 'Java', 7)

# Ревьюеры ставят оценки студентам
reviewer_1.rate_hw(student_1, 'Python', 9)
reviewer_1.rate_hw(student_1, 'Python', 10)
reviewer_2.rate_hw(student_2, 'Python', 8)
reviewer_2.rate_hw(student_2, 'Java', 7)

# Печатаем экземпляры (вызов __str__)
print(reviewer_1)
print()
print(reviewer_2)
print()
print(lecturer_1)
print()
print(lecturer_2)
print()
print(student_1)
print()
print(student_2)

# Сравнение
print("\n--- Сравнение ---")
print("student_1 > student_2:", student_1 > student_2)
print("lecturer_1 < lecturer_2:", lecturer_1 < lecturer_2)

# Подсчёт средних оценок по курсам
print("\n--- Средние оценки по курсам ---")
students = [student_1, student_2]
lecturers = [lecturer_1, lecturer_2]

print("Средняя за ДЗ по Python:", round(average_student_grade_for_course(students, 'Python'), 2))
print("Средняя за ДЗ по Java:", round(average_student_grade_for_course(students, 'Java'), 2))
print("Средняя за лекции по Python:", round(average_lecturer_grade_for_course(lecturers, 'Python'), 2))
print("Средняя за лекции по Java:", round(average_lecturer_grade_for_course(lecturers, 'Java'), 2))