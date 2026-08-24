import pyodbc

SERVER = r"(local)\SQLEXPRESS"
DATABASE = "rag_rag"
DRIVER = "{ODBC Driver 17 for SQL Server}"

CONNECTION_STRING = (
    f"DRIVER={DRIVER};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    "Trusted_Connection=yes;"
)


def get_db_connection():
    return pyodbc.connect(CONNECTION_STRING)


def create_application_logs():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        IF NOT EXISTS (
            SELECT * FROM sys.tables
            WHERE name = 'application_logs'
        )
        CREATE TABLE application_logs (
            id INT IDENTITY(1,1) PRIMARY KEY,
            session_id NVARCHAR(255),
            user_query NVARCHAR(MAX),
            gpt_response NVARCHAR(MAX),
            model NVARCHAR(255),
            created_at DATETIME DEFAULT GETDATE()
        )
    """)

    conn.commit()
    conn.close()


def create_document_store():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        IF NOT EXISTS (
            SELECT * FROM sys.tables
            WHERE name = 'document_store'
        )
        CREATE TABLE document_store (
            id INT IDENTITY(1,1) PRIMARY KEY,
            filename NVARCHAR(500),
            upload_timestamp DATETIME DEFAULT GETDATE()
        )
    """)

    conn.commit()
    conn.close()


def insert_application_logs(session_id, user_query, gpt_response, model):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO application_logs
        (session_id, user_query, gpt_response, model)
        VALUES (?, ?, ?, ?)
    """, (session_id, user_query, gpt_response, model))

    conn.commit()
    conn.close()


def get_chat_history(session_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT user_query, gpt_response
        FROM application_logs
        WHERE session_id = ?
        ORDER BY created_at
    """, (session_id,))

    messages = []

    for row in cursor.fetchall():
        messages.extend([
            {
                "role": "human",
                "content": row.user_query
            },
            {
                "role": "ai",
                "content": row.gpt_response
            }
        ])

    conn.close()
    return messages


def insert_document_record(filename):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO document_store (filename)
        OUTPUT INSERTED.id
        VALUES (?)
    """, (filename,))

    file_id = cursor.fetchone()[0]

    conn.commit()
    conn.close()

    return file_id


def delete_document_record(file_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM document_store WHERE id = ?",
        (file_id,)
    )

    conn.commit()
    conn.close()

    return True


def get_all_documents():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, filename, upload_timestamp
        FROM document_store
        ORDER BY upload_timestamp DESC
    """)

    columns = [column[0] for column in cursor.description]

    documents = [
        dict(zip(columns, row))
        for row in cursor.fetchall()
    ]

    conn.close()

    return documents


# Initialize database tables
create_application_logs()
create_document_store()