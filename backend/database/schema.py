"""Creates all ExamFlow database tables and their relationships."""


def create_tables(connection):
    """Creates all required database tables using the provided SQLite connection."""

    cursor = connection.cursor()

    cursor.executescript("""

    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL CHECK(role IN ('admin', 'examiner', 'student')),
        contact_number TEXT,
        status TEXT NOT NULL DEFAULT 'active'
            CHECK(status IN ('active', 'inactive')),
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS examiner_profiles (
        examiner_id INTEGER PRIMARY KEY,
        department TEXT NOT NULL,
        FOREIGN KEY (examiner_id)
            REFERENCES users(user_id) ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS courses (
        course_id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_code TEXT NOT NULL UNIQUE,
        course_name TEXT NOT NULL,
        description TEXT,
        status TEXT NOT NULL DEFAULT 'active'
            CHECK(status IN ('active', 'inactive')),
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS examinations (
        exam_id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_id INTEGER NOT NULL,
        exam_name TEXT NOT NULL,
        exam_type TEXT NOT NULL
            CHECK(exam_type IN ('Viva', 'Practical', 'Project Demo', 'Assessment')),
        duration INTEGER NOT NULL CHECK(duration > 0),
        maximum_marks REAL NOT NULL CHECK(maximum_marks > 0),
        instructions TEXT,
        slot_creation_start TEXT NOT NULL,
        slot_creation_end TEXT NOT NULL,
        slot_booking_start TEXT NOT NULL,
        slot_booking_end TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'Draft'
            CHECK(status IN ('Draft', 'Slot Creation', 'Booking Open', 'Closed', 'Completed')),
        results_published INTEGER NOT NULL DEFAULT 0
            CHECK(results_published IN (0, 1)),
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (course_id) REFERENCES courses(course_id)
    );

    CREATE TABLE IF NOT EXISTS examination_rubrics (
        rubric_id INTEGER PRIMARY KEY AUTOINCREMENT,
        exam_id INTEGER NOT NULL,
        criterion_name TEXT NOT NULL,
        maximum_marks REAL NOT NULL CHECK(maximum_marks > 0),
        weightage REAL NOT NULL CHECK(weightage > 0),
        description TEXT,
        FOREIGN KEY (exam_id)
            REFERENCES examinations(exam_id) ON DELETE CASCADE
    );

    CREATE TABLE IF NOT EXISTS examination_slots (
        slot_id INTEGER PRIMARY KEY AUTOINCREMENT,
        exam_id INTEGER NOT NULL,
        examiner_id INTEGER NOT NULL,
        exam_date TEXT NOT NULL,
        start_time TEXT NOT NULL,
        end_time TEXT NOT NULL,
        maximum_capacity INTEGER NOT NULL CHECK(maximum_capacity > 0),
        available_seats INTEGER NOT NULL,
        status TEXT NOT NULL DEFAULT 'Available'
            CHECK(status IN ('Available', 'Full', 'Cancelled', 'Completed')),
        meeting_link TEXT,
        CHECK(available_seats >= 0 AND available_seats <= maximum_capacity),
        CHECK(start_time < end_time),
        FOREIGN KEY (exam_id) REFERENCES examinations(exam_id),
        FOREIGN KEY (examiner_id) REFERENCES users(user_id)
    );

    CREATE TABLE IF NOT EXISTS bookings (
        booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        slot_id INTEGER NOT NULL,
        booking_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        status TEXT NOT NULL DEFAULT 'Booked'
            CHECK(status IN ('Booked', 'Cancelled', 'Completed')),
        FOREIGN KEY (student_id) REFERENCES users(user_id),
        FOREIGN KEY (slot_id) REFERENCES examination_slots(slot_id)
    );

    CREATE TABLE IF NOT EXISTS evaluations (
        evaluation_id INTEGER PRIMARY KEY AUTOINCREMENT,
        booking_id INTEGER NOT NULL UNIQUE,
        student_id INTEGER NOT NULL,
        examiner_id INTEGER NOT NULL,
        total_marks REAL NOT NULL CHECK(total_marks >= 0),
        remarks TEXT,
        evaluation_date TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        status TEXT NOT NULL DEFAULT 'Pending'
            CHECK(status IN ('Pending', 'Submitted')),
        FOREIGN KEY (booking_id) REFERENCES bookings(booking_id),
        FOREIGN KEY (student_id) REFERENCES users(user_id),
        FOREIGN KEY (examiner_id) REFERENCES users(user_id)
    );

    CREATE TABLE IF NOT EXISTS evaluation_criteria (
        criterion_score_id INTEGER PRIMARY KEY AUTOINCREMENT,
        evaluation_id INTEGER NOT NULL,
        rubric_id INTEGER NOT NULL,
        marks_obtained REAL NOT NULL CHECK(marks_obtained >= 0),
        FOREIGN KEY (evaluation_id)
            REFERENCES evaluations(evaluation_id) ON DELETE CASCADE,
        FOREIGN KEY (rubric_id)
            REFERENCES examination_rubrics(rubric_id),
        UNIQUE(evaluation_id, rubric_id)
    );

    CREATE UNIQUE INDEX IF NOT EXISTS unique_active_student_exam_booking
    ON bookings(student_id, slot_id)
    WHERE status = 'Booked';

    """)

    cursor.close()
    connection.commit()
