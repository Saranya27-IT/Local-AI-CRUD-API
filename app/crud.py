
from app.database import get_connection

def create_record(question, answer):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO qa_history (question, answer) VALUES (?, ?)",
        (question, answer)
    )

    connection.commit()
    record_id = cursor.lastrowid
    connection.close()

    return record_id


def get_all_records():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM qa_history ORDER BY id DESC")
    records = cursor.fetchall()

    connection.close()
    return [dict(record) for record in records]


def get_record(record_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM qa_history WHERE id = ?",
        (record_id,)
    )

    record = cursor.fetchone()
    connection.close()

    return dict(record) if record else None


def update_record(record_id, question, answer):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE qa_history SET question = ?, answer = ? WHERE id = ?",
        (question, answer, record_id)
    )

    connection.commit()
    updated = cursor.rowcount > 0
    connection.close()

    return updated


def delete_record(record_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM qa_history WHERE id = ?",
        (record_id,)
    )

    connection.commit()
    deleted = cursor.rowcount > 0
    connection.close()

    return deleted
