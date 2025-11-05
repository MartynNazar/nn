import sqlite3
from datetime import datetime


class SchoolDatabase:
    def __init__(self, db_name="school.db"):
        self.db_name = db_name
        self.conn = None
        self.cursor = None

    def connect(self):
        """Підключення до бази даних"""
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()
        print("✅ Підключено до бази даних")

    def close(self):
        """Закриття з'єднання"""
        if self.conn:
            self.conn.close()
            print("🔌 З'єднання закрито")

    def create_tables(self):
        """Створення таблиць"""
        # 👥 Таблиця учнів
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name VARCHAR(50) NOT NULL,
                age INTEGER,
                class VARCHAR(10),
                created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # 🎨 Таблиця хобі
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS hobbies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name VARCHAR(50) UNIQUE NOT NULL
            )
        ''')

        # 📚 Таблиця предметів
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS subjects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name VARCHAR(50) UNIQUE NOT NULL
            )
        ''')

        # 🔗 Зв'язок учнів з хобі (багато-до-багатьох)
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS student_hobbies (
                student_id INTEGER,
                hobby_id INTEGER,
                skill_level VARCHAR(20) DEFAULT 'початківець',
                PRIMARY KEY (student_id, hobby_id),
                FOREIGN KEY (student_id) REFERENCES students (id) ON DELETE CASCADE,
                FOREIGN KEY (hobby_id) REFERENCES hobbies (id) ON DELETE CASCADE
            )
        ''')

        # 🔗 Зв'язок учнів з предметами (багато-до-багатьох)
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS student_subjects (
                student_id INTEGER,
                subject_id INTEGER,
                grade INTEGER CHECK(grade >= 1 AND grade <= 12),
                is_favorite BOOLEAN DEFAULT FALSE,
                PRIMARY KEY (student_id, subject_id),
                FOREIGN KEY (student_id) REFERENCES students (id) ON DELETE CASCADE,
                FOREIGN KEY (subject_id) REFERENCES subjects (id) ON DELETE CASCADE
            )
        ''')

        self.conn.commit()
        print("✅ Таблиці створені")

    def insert_initial_data(self):
        """Додавання початкових даних"""
        # 🎨 Додаємо хобі
        hobbies = [
            'футбол', 'баскетбол', 'програмування', 'малювання',
            'музика', 'читання', 'шахи', 'танці', 'фотографія',
            'готування', 'плавання', 'велоспорт'
        ]

        self.cursor.executemany(
            "INSERT OR IGNORE INTO hobbies (name) VALUES (?)",
            [(hobby,) for hobby in hobbies]
        )

        # 📚 Додаємо предмети
        subjects = [
            'математика', 'фізика', 'інформатика', 'історія',
            'укр. мова', 'укр. література', 'англ. мова',
            'біологія', 'хімія', 'географія', 'мистецтво'
        ]

        self.cursor.executemany(
            "INSERT OR IGNORE INTO subjects (name) VALUES (?)",
            [(subject,) for subject in subjects]
        )

        # 👥 Додаємо учнів
        students = [
            ('Максим', 15, '9-А'),
            ('Влад', 14, '8-Б'),
            ('Назар', 16, '10-А'),
            ('Олег', 15, '9-Б'),
            ('Богдан', 14, '8-А'),
            ('Ярослав', 16, '10-Б'),
            ('Юрій', 15, '9-А'),
            ('Максим', 14, '8-Б')  # Другий Максим
        ]

        self.cursor.executemany(
            "INSERT INTO students (name, age, class) VALUES (?, ?, ?)",
            students
        )

        # 🔗 Додаємо хобі для учнів
        student_hobbies = [
            (1, 1, 'професіонал'),  # Максим - футбол
            (1, 3, 'середній'),  # Максим - програмування
            (2, 2, 'професіонал'),  # Влад - баскетбол
            (2, 6, 'початківець'),  # Влад - читання
            (3, 3, 'професіонал'),  # Назар - програмування
            (3, 7, 'середній'),  # Назар - шахи
            (4, 4, 'середній'),  # Олег - малювання
            (4, 8, 'початківець'),  # Олег - танці
            (5, 5, 'професіонал'),  # Богдан - музика
            (5, 9, 'середній'),  # Богдан - фотографія
            (6, 10, 'середній'),  # Ярослав - готування
            (6, 11, 'початківець'),  # Ярослав - плавання
            (7, 1, 'середній'),  # Юрій - футбол
            (7, 12, 'професіонал'),  # Юрій - велоспорт
            (8, 3, 'початківець'),  # Максим2 - програмування
            (8, 6, 'середній')  # Максим2 - читання
        ]

        self.cursor.executemany(
            "INSERT INTO student_hobbies (student_id, hobby_id, skill_level) VALUES (?, ?, ?)",
            student_hobbies
        )

        # 🔗 Додаємо улюблені предмети та оцінки
        student_subjects = [
            # Максим
            (1, 1, 11, True), (1, 3, 12, True), (1, 7, 10, False),
            # Влад
            (2, 2, 9, True), (2, 6, 11, True), (2, 5, 8, False),
            # Назар
            (3, 3, 12, True), (3, 1, 11, True), (3, 9, 10, False),
            # Олег
            (4, 11, 12, True), (4, 4, 9, False), (4, 7, 8, True),
            # Богдан
            (5, 5, 10, True), (5, 11, 11, True), (5, 8, 9, False),
            # Ярослав
            (6, 9, 11, True), (6, 10, 10, True), (6, 3, 8, False),
            # Юрій
            (7, 1, 10, True), (7, 2, 9, False), (7, 6, 11, True),
            # Максим2
            (8, 3, 9, True), (8, 7, 10, True), (8, 1, 8, False)
        ]

        self.cursor.executemany(
            "INSERT INTO student_subjects (student_id, subject_id, grade, is_favorite) VALUES (?, ?, ?, ?)",
            student_subjects
        )

        self.conn.commit()
        print("✅ Початкові дані додані")

    def demonstrate_operations(self):
        """Демонстрація різних операцій з базою даних"""
        print("\n" + "=" * 60)
        print("🎓 ДЕМОНСТРАЦІЯ ОПЕРАЦІЙ З БАЗОЮ ДАНИХ")
        print("=" * 60)

        # 1. 📋 ВИВЕДЕННЯ ВСІХ УЧНІВ
        print("\n1. 📋 ВСІ УЧНІ:")
        self.cursor.execute("SELECT * FROM students")
        students = self.cursor.fetchall()
        for student in students:
            print(f"   {student[0]}. {student[1]} - {student[2]} років, {student[3]}")

        # 2. 🔍 ПОШУК УЧНЯ ЗА ІМ'ЯМ
        print("\n2. 🔍 ПОШУК УЧНІВ З ІМ'ЯМ 'МАКСИМ':")
        self.cursor.execute("SELECT * FROM students WHERE name = ?", ('Максим',))
        maxims = self.cursor.fetchall()
        for maxim in maxims:
            print(f"   {maxim[0]}. {maxim[1]} - клас {maxim[3]}")

        # 3. 🎨 ХОБІ КОНКРЕТНОГО УЧНЯ
        print("\n3. 🎨 ХОБІ УЧНЯ 'НАЗАР':")
        self.cursor.execute('''
            SELECT h.name, sh.skill_level 
            FROM hobbies h
            JOIN student_hobbies sh ON h.id = sh.hobby_id
            JOIN students s ON s.id = sh.student_id
            WHERE s.name = ?
        ''', ('Назар',))
        nazar_hobbies = self.cursor.fetchall()
        for hobby, level in nazar_hobbies:
            print(f"   {hobby} - рівень: {level}")

        # 4. 📚 УЛЮБЛЕНІ ПРЕДМЕТИ УЧНІВ
        print("\n4. 📚 УЛЮБЛЕНІ ПРЕДМЕТИ ВСІХ УЧНІВ:")
        self.cursor.execute('''
            SELECT s.name, sub.name, ss.grade
            FROM students s
            JOIN student_subjects ss ON s.id = ss.student_id
            JOIN subjects sub ON sub.id = ss.subject_id
            WHERE ss.is_favorite = TRUE
            ORDER BY s.name
        ''')
        favorite_subjects = self.cursor.fetchall()
        for student, subject, grade in favorite_subjects:
            print(f"   {student} - {subject} ({grade} балів)")

        # 5. 📊 СТАТИСТИКА ПО КЛАСАХ
        print("\n5. 📊 СЕРЕДНІЙ ВІК ПО КЛАСАХ:")
        self.cursor.execute('''
            SELECT class, AVG(age), COUNT(*)
            FROM students
            GROUP BY class
        ''')
        class_stats = self.cursor.fetchall()
        for class_name, avg_age, count in class_stats:
            print(f"   {class_name}: {avg_age:.1f} років, {count} учнів")

        # 6. 🏆 НАЙПОПУЛЯРНІШІ ХОБІ
        print("\n6. 🏆 НАЙПОПУЛЯРНІШІ ХОБІ:")
        self.cursor.execute('''
            SELECT h.name, COUNT(*) as popularity
            FROM student_hobbies sh
            JOIN hobbies h ON h.id = sh.hobby_id
            GROUP BY h.id
            ORDER BY popularity DESC
            LIMIT 5
        ''')
        popular_hobbies = self.cursor.fetchall()
        for hobby, count in popular_hobbies:
            print(f"   {hobby}: {count} учнів")

        # 7. 📈 УЧНІ З НАЙКРАЩИМИ ОЦІНКАМИ
        print("\n7. 📈 ТОП-5 УЧНІВ З НАЙКРАЩИМИ ОЦІНКАМИ:")
        self.cursor.execute('''
            SELECT s.name, AVG(ss.grade) as avg_grade
            FROM students s
            JOIN student_subjects ss ON s.id = ss.student_id
            GROUP BY s.id
            ORDER BY avg_grade DESC
            LIMIT 5
        ''')
        top_students = self.cursor.fetchall()
        for student, avg_grade in top_students:
            print(f"   {student}: {avg_grade:.1f} балів")

        # 8. 🔄 ОНОВЛЕННЯ ДАНИХ
        print("\n8. 🔄 ОНОВЛЕННЯ ВІКУ УЧНЯ:")
        self.cursor.execute(
            "UPDATE students SET age = ? WHERE name = ? AND class = ?",
            (16, 'Максим', '9-А')
        )
        self.conn.commit()
        print("   ✅ Вік Максима (9-А) оновлено до 16 років")

        # 9. ➕ ДОДАВАННЯ НОВОГО ХОБІ УЧНЮ
        print("\n9. ➕ ДОДАЄМО НОВЕ ХОБІ УЧНЕВІ:")
        # Спочатку знаходимо ID учня та хобі
        self.cursor.execute("SELECT id FROM students WHERE name = ?", ('Ярослав',))
        yaroslav_id = self.cursor.fetchone()[0]

        self.cursor.execute("SELECT id FROM hobbies WHERE name = ?", ('шахи',))
        chess_id = self.cursor.fetchone()[0]

        self.cursor.execute(
            "INSERT INTO student_hobbies (student_id, hobby_id, skill_level) VALUES (?, ?, ?)",
            (yaroslav_id, chess_id, 'початківець')
        )
        self.conn.commit()
        print("   ✅ Ярослав тепер захоплюється шахами!")

        # 10. ВИДАЛЕННЯ ДАНИХ
        print("\n10. # ВИДАЛЯЄМО ХОБІ УЧНЯ:")
        self.cursor.execute(
            "DELETE FROM student_hobbies WHERE student_1d = ? AND hobby_1d = ?",
            (yaroslav_id, chess_id)
        )
        self.conn.comnit()
        print("Хобі 'шахи' видалено у Ярослава")
        # 11. СКЛАДНИЙ ПОШУК З ДЕКІЛЬКОМА УМОВАМИ
        print("\n11. @ УЧНІ, ЯКІ ЗАЙМАЮТЬСЯ ПРОГРАНУВАННЯМ ТА МАЮТЬ >10 БАЛІВ З МАТЕНАТИКИ: ")
        self.conn.execute('''
            SELECT DISTINCT s.name, s.class
            FROM students s
            JOIN student_hobbies sh ON s.id = sh.student_id
            JOIN hobbies h ON h.id = sh.hobby_id
            JOIN student_subjects ss ON s.id = ss.student_id
            JOIN subjects sub ON sub.id = ss.subjects_id
            WHERE h.name = 'програмування'
            AND sub.name = 'математика'
            AND ss.grade > 10
        ''')
        programming_math_students = self.cursor.fetchall()
        for student, class_name in programming_math_students:
            print(f"     {student}  ({class_name})")

        # 12. ВИВЕДЕННЯ ПОВНОЇ ІНФОРМАЦІЇ ПРО УЧНЯ
        print("\n12. ПОВНА ІНФОРМАЦІЯ ПРО УЧНЯ БОГДАН':")
        self.cursor.execute('''
            SELECT s.name, s.age, s.class ,
                GROUP_CONCAT(DISTINCT h.name) as hobbies,
                GROUP_CONCAT(DISTINCT sub.name  || ' ('|| ss.grade || ')') as subjects
            FROM students s
            LEFT JOIN student_hobbies sh ON s.id = sh.student_id
            LEFT JOIN hobbies h ON h.id = sh.hobby_id
            LEFT JOIN student_subjects ss ON s.id = ss.student_id
            LEFT JOIN subjects sub ON sub.id = ss.subject_id
            WHERE s.name = 'Богдан"
            GROUP BY s.id
        ''')
        bogdan_info = self.cursor.fetchone()
        if bogdan_info:
            name, age, class_name, hobbies, subjects = bogdan_info
            print(f" Імʼя: {name}")
            print(f" Вік: {age}")
            print(f" Клас: {class_name}")
            print(f" Хобі: {hobbies}")
            print(f" Предмети: {subjects}")

def main():
    '''Головна функція'''
    db = SchoolDatabase()


    try:
        # Підключення та ініціалізація
        db.connect()
        db.create_tables()
        db.insert_initial_data()


        # Демонстрація операцій
        db.demonstrate_operations()


        print("\n" + " ДЕМОНСТРАЦІЯ ЗАВЕРШЕНА!")
        print("База даних містить інформацію про 8 учнів:")
        print("Максим, Влад, Назар, Олег, Богдан, Ярослав, Юрій, Максим")
        print("Різні хобі: спорт, програмування, мистецтво, музика тощо")
        print("Улюблені предмети: математика, інформатика, мистецтво, мови")



    except Exception as e:
        print(f" Помилка: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    main()