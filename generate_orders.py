import mysql.connector
import time
import random

def get_db_connection():
    # Ép dùng cổng 3307 để tránh đụng độ với MySQL Windows
    return mysql.connector.connect(
        host="127.0.0.1",
        port=3307,
        user="root",
        password="root",
        database="ecom_db",
        auth_plugin='mysql_native_password'
    )

def setup_database():
    try:
        # Kết nối ban đầu để tạo DB (dùng cổng 3307)
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS ecom_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        db.commit()
        db.close()
        
        # Kết nối vào DB vừa tạo để dựng bảng
        db = get_db_connection()
        cursor = db.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INT AUTO_INCREMENT PRIMARY KEY,
                customer_name VARCHAR(255),
                product_name VARCHAR(255),
                price DECIMAL(10, 2),
                order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """)
        db.commit()
        cursor.close()
        db.close()
        print("Đã khởi tạo Database")
    except Exception as e:
        print(f"Lỗi: {e}")

def generate_data():
    customers = ["An", "Bá Giang", "Minh", "Hưng", "Duy"]
    products = ["Laptop Gaming", "Bàn phím cơ", "Chuột không dây", "Màn hình 4K", "Tai nghe chống ồn"]
    
    print("Bắt đầu sinh đơn hàng")
    try:
        while True:
            db = get_db_connection()
            cursor = db.cursor()
            
            customer = random.choice(customers)
            product = random.choice(products)
            price = round(random.uniform(100.0, 2000.0), 2)
            
            sql = "INSERT INTO orders (customer_name, product_name, price) VALUES (%s, %s, %s)"
            cursor.execute(sql, (customer, product, price))
            
            db.commit()
            print(f"{customer} mua {product} - {price} VND")
            
            cursor.close()
            db.close()
            time.sleep(2) 
    except KeyboardInterrupt:
        print("\n Đã dừng sinh dữ liệu.")
    except Exception as e:
        print(f"Lỗi khi sinh dữ liệu: {e}")

if __name__ == "__main__":
    setup_database()
    generate_data()
