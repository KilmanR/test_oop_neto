class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if 1 <= grade <= 10:
                if course in lecturer.grades:
                    lecturer.grades[course].append(grade)
                else:
                    lecturer.grades[course] = [grade]
                return None
            return 'Ошибка'
        return 'Ошибка'

    def _calc_avg(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0.0

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {self._calc_avg():.1f}\n"
                f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
                f"Завершенные курсы: {', '.join(self.finished_courses)}")

    def __eq__(self, other):
        if not isinstance(other, Student): return NotImplemented
        return self._calc_avg() == other._calc_avg()
    def __lt__(self, other):
        if not isinstance(other, Student): return NotImplemented
        return self._calc_avg() < other._calc_avg()
    def __le__(self, other): return self.__eq__(other) or self.__lt__(other)
    def __gt__(self, other): return not self.__le__(other)
    def __ge__(self, other): return not self.__lt__(other)
    def __ne__(self, other): return not self.__eq__(other)

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _calc_avg(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0.0

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {self._calc_avg():.1f}"

    def __eq__(self, other):
        if not isinstance(other, Lecturer): return NotImplemented
        return self._calc_avg() == other._calc_avg()
    def __lt__(self, other):
        if not isinstance(other, Lecturer): return NotImplemented
        return self._calc_avg() < other._calc_avg()
    def __le__(self, other): return self.__eq__(other) or self.__lt__(other)
    def __gt__(self, other): return not self.__le__(other)
    def __ge__(self, other): return not self.__lt__(other)
    def __ne__(self, other): return not self.__eq__(other)

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

# === Тесты для Задания №3 ===
if __name__ == "__main__":
    some_reviewer = Reviewer('Some', 'Buddy')

    some_lecturer = Lecturer('Some', 'Buddy')
    some_lecturer.grades = {'Python': [10, 10, 10, 10, 10, 10, 10, 10, 10, 9]}

    some_student = Student('Ruoy', 'Eman', 'your_gender')
    some_student.courses_in_progress = ['Python', 'Git']
    some_student.finished_courses = ['Введение в программирование']
    some_student.grades = {'Python': [10, 10, 10, 10, 10, 10, 10, 10, 10, 9]}

    print(some_reviewer)
    print(some_lecturer)
    print(some_student)