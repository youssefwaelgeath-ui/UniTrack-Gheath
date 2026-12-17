
from database import get_connection

def save_grade(enrollment_id, assessment_id, score):

    con = get_connection()

    assessment = con.execute(
        "SELECT course_id, max_score FROM assessments WHERE assessment_id = ?",
        (assessment_id,)
    ).fetchone()

    enrollment = con.execute(
        "SELECT course_id FROM enrollments WHERE enrollment_id = ?",
        (enrollment_id,)
    ).fetchone()

    if assessment is None or enrollment is None:
        con.close()
        return False

    course_id, max_score = assessment
    enrollment_course_id = enrollment[0]

    if course_id != enrollment_course_id or score < 0 or score > max_score:
        con.close()
        return False

    grade = con.execute(
        "SELECT grade_id FROM grades WHERE enrollment_id = ? AND assessment_id = ?",
        (enrollment_id, assessment_id)
    ).fetchone()

    if grade is not None:

        con.execute(
            "UPDATE grades SET score = ? WHERE grade_id = ?",
            (score, grade[0])
        )

    else:

        con.execute(
            "INSERT INTO grades (enrollment_id, assessment_id, course_id, score) VALUES (?, ?, ?, ?)",
            (enrollment_id, assessment_id, course_id, score)
        )

    con.commit()
    con.close()

    return True


def get_grade(enrollment_id, assessment_id):

    con = get_connection()

    grade = con.execute(
        "SELECT score FROM grades WHERE enrollment_id = ? AND assessment_id = ?",
        (enrollment_id, assessment_id)
    ).fetchone()

    con.close()

    if grade is None:
        return None

    return grade[0]


def get_enrollment_grades(enrollment_id):

    con = get_connection()

    grades = con.execute(
        "SELECT * FROM grades WHERE enrollment_id = ?",
        (enrollment_id,)
    ).fetchall()

    con.close()

    return grades


def get_course_grades(course_id):

    con = get_connection()

    grades = con.execute(
        "SELECT * FROM grades WHERE course_id = ?",
        (course_id,)
    ).fetchall()

    con.close()

    return grades


def calculate_course_total(enrollment_id):

    con = get_connection()

    result = con.execute(
        "SELECT SUM(score) FROM grades WHERE enrollment_id = ?",
        (enrollment_id,)
    ).fetchone()

    con.close()

    if result[0] is None:
        return 0

    return result[0]


def calculate_average(student_id):

    con = get_connection()

    result = con.execute(
        """SELECT AVG(grades.score)
           FROM grades
           JOIN enrollments
           ON grades.enrollment_id = enrollments.enrollment_id
           WHERE enrollments.student_id = ?""",
        (student_id,)
    ).fetchone()

    con.close()

    if result[0] is None:
        return 0

    return result[0]


def delete_grade(grade_id):

    con = get_connection()

    result = con.execute(
        "DELETE FROM grades WHERE grade_id = ?",
        (grade_id,)
    )

    con.commit()
    con.close()

    if result.rowcount == 0:
        return False

    return True
