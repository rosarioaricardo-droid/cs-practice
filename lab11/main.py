
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)


# Задание 1. Посещения библиотеки

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.plot(days, visitors, marker="o")

plt.title("Посещения библиотеки за неделю")
plt.xlabel("День недели")
plt.ylabel("Посетители, чел.")

plt.grid()

plt.savefig(charts / "01_library.png")
plt.show()

# Задание 2. Выбор факультативов

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

bars = plt.bar(courses, students)

plt.title("Запись на факультативы")
plt.xlabel("Факультатив")
plt.ylabel("Студенты, чел.")

plt.ylim(0, 40)
plt.bar_label(bars)

plt.savefig(charts / "02_courses.png")
plt.show()


# Задание 3. Время на дорогу

travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52
])

plt.hist(travel_minutes, bins=6)

plt.title("Время на дорогу до университета")
plt.xlabel("Время, мин")
plt.ylabel("Число студентов")

plt.grid(axis="y")

plt.savefig(charts / "03_travel_time.png")
plt.show()


# Задание 4. Подготовка и тест

study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

plt.scatter(study_hours, test_score, s=70, alpha=0.7)

plt.title("Подготовка и результат теста")
plt.xlabel("Подготовка, часы")
plt.ylabel("Баллы")

plt.savefig(charts / "04_study_score.png")
plt.show()


# Задание 5. Две панели

fig, axes = plt.subplots(1, 2, figsize=(12, 4))

# Левый график: посещения библиотеки
axes[0].plot(days, visitors, marker="o")
axes[0].set_title("Посещения библиотеки")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел.")
axes[0].grid()

# Правый график: факультативы
axes[1].bar(courses, students)
axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел.")
axes[1].set_ylim(0, 40)

# Общий заголовок
fig.suptitle("Данные студенческого кампуса")

plt.savefig(charts / "05_two_panels.png")
plt.show()

