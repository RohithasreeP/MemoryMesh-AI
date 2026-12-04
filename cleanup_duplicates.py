
from database import get_connection

connection = get_connection()
cursor = connection.cursor()

# Keep the oldest record (ID 2)
cursor.execute("""
    DELETE FROM memories
    WHERE entity = 'Server A'
    AND attribute = 'Operating System'
    AND id != 2
""")

connection.commit()

print("Duplicate records cleaned successfully!")

connection.close()
