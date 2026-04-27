"""Create a new administrator account"""
import mysql.connector
from werkzeug.security import generate_password_hash


DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'database': 'cafelink_ai'
}


NEW_ADMIN = {
    'username': 'admin2',
    'email': 'admin2@cafelink.ai',
    'password': 'admin123',
    'full_name': 'New Administrator',
    'phone': '+1234567899',
    'role': 'admin'
}

def create_admin():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        cursor.execute("SELECT id FROM users WHERE username = %s", (NEW_ADMIN['username'],))
        if cursor.fetchone():
            print(f"Username '{NEW_ADMIN['username']}' already exists!")
            cursor.close()
            conn.close()
            return
        
       
        password_hash = generate_password_hash(NEW_ADMIN['password'])
        
        
        cursor.execute("""
            INSERT INTO users (username, email, password_hash, full_name, phone, role, preferences)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            NEW_ADMIN['username'],
            NEW_ADMIN['email'],
            password_hash,
            NEW_ADMIN['full_name'],
            NEW_ADMIN['phone'],
            NEW_ADMIN['role'],
            '{"notifications": true}'
        ))
        
        conn.commit()
        user_id = cursor.lastrowid
        
        cursor.close()
        conn.close()
        
        print(f"[OK] Admin created successfully!")
        print(f"  Username: {NEW_ADMIN['username']}")
        print(f"  Password: {NEW_ADMIN['password']}")
        print(f"  User ID: {user_id}")
        print(f"\nYou can now login with these credentials.")
        
    except mysql.connector.Error as e:
        print(f"[ERROR] {e}")
        if e.errno == 1049:
            print("-> Database 'cafelink_ai' doesn't exist!")
        elif e.errno == 1045:
            print("-> Access denied! Check MySQL root password")
        elif e.errno == 2003:
            print("-> Can't connect to MySQL server. Is XAMPP running?")

if __name__ == '__main__':
    create_admin()
