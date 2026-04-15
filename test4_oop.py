# ================= КЛАССЫ (из заданий 1-3) =================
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
                lecturer.grades.setdefault(course, []).append(grade)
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
            student.grades.setdefault(course, []).append(grade)
        else:
            return 'Ошибка'


# ================= ЗАДАНИЕ №4: НОВЫЕ ФУНКЦИИ =================
def avg_hw_students(students_list, course_name):
    """Подсчёт средней оценки за ДЗ по всем студентам в рамках конкретного курса."""
    total_grades = []
    for student in students_list:
        if course_name in student.grades:
            total_grades.extend(student.grades[course_name])
    return sum(total_grades) / len(total_grades) if total_grades else 0.0


def avg_lectures_lecturers(lecturers_list, course_name):
    """Подсчёт средней оценки за лекции всех лекторов в рамках курса."""
    total_grades = []
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            total_grades.extend(lecturer.grades[course_name])
    return sum(total_grades) / len(total_grades) if total_grades else 0.0


# ================= БЛОК ТЕСТИРОВАНИЯ (Задание №4) =================
if __name__ == "__main__":
    # 1. Создаём по 2 экземпляра каждого класса
    s1 = Student('Алёна', 'Смирнова', 'ж')
    s2 = Student('Борис', 'Иванов', 'м')
    
    l1 = Lecturer('Виктор', 'Петров')
    l2 = Lecturer('Галина', 'Сидорова')
    
    r1 = Reviewer('Дмитрий', 'Козлов')
    r2 = Reviewer('Елена', 'Морозова')

    # 2. Привязываем курсы
    s1.courses_in_progress += ['Python', 'Git']
    s2.courses_in_progress += ['Python', 'Git']
    
    l1.courses_attached += ['Python', 'Git']
    l2.courses_attached += ['Python', 'Git']
    
    r1.courses_attached += ['Python', 'Git']
    r2.courses_attached += ['Python', 'Git']

    # 3. Вызываем все созданные методы
    # Рецензенты выставляют оценки студентам
    r1.rate_hw(s1, 'Python', 9)
    r1.rate_hw(s1, 'Python', 10)
    r1.rate_hw(s2, 'Python', 8)
    r2.rate_hw(s2, 'Python', 9)
    r2.rate_hw(s2, 'Git', 10)
    
    # Студенты выставляют оценки лекторам
    s1.rate_lecture(l1, 'Python', 10)
    s1.rate_lecture(l1, 'Python', 9)
    s1.rate_lecture(l2, 'Git', 8)
    s2.rate_lecture(l1, 'Python', 9)
    s2.rate_lecture(l2, 'Python', 7)

    # 4. Тестируем новые функции
    print("--- Средние оценки по курсу Python ---")
    print(f"Средняя оценка за ДЗ (студенты): {avg_hw_students([s1, s2], 'Python'):.1f}")
    print(f"Средняя оценка за лекции (лекторы): {avg_lectures_lecturers([l1, l2], 'Python'):.1f}")

    print("\n--- Средние оценки по курсу Git ---")
    print(f"Средняя оценка за ДЗ (студенты): {avg_hw_students([s1, s2], 'Git'):.1f}")
    print(f"Средняя оценка за лекции (лекторы): {avg_lectures_lecturers([l1, l2], 'Git'):.1f}")
    
    # Проверка магических методов (полиморфизм)
    print("\n--- Сравнение ---")
    print(s1 > s2)   # True/False в зависимости от оценок
    print(l1 < l2)   # True/False