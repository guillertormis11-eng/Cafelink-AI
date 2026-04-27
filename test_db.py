import mysql.connector


try:
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='cafelink_ai'
    )
    print("✓ Connected successfully to cafelink_ai!")
    
    cursor = conn.cursor()
    cursor.execute("SHOW TABLES")
    tables = cursor.fetchall()
    print(f"✓ Found {len(tables)} tables:")
    for t in tables:
        print(f"  - {t[0]}")
   
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    print(f"✓ {count} users in database")
    
    conn.close()
    print("\nDatabase is ready!")
    
except mysql.connector.Error as e:
    print(f"✗ Error: {e}")
    print(f"\nError code: {e.errno}")
    print(f"Error message: {e.msg}")
    
    if e.errno == 1049:
        print("\n→ Database 'cafelink_ai' doesn't exist!")
    elif e.errno == 1045:
        print("\n→ Access denied! Check username/password")
    elif e.errno == 2003:
        print("\n→ Can't connect to MySQL server. Is XAMPP running?")
