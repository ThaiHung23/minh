import mysql.connector
from mysql.connector import Error
from datetime import datetime, timedelta


class ProductModel:
    def __init__(self):
        self.config = {
            "host": "localhost",
            "user": "root",
            "password": "",
            "database": "quan_ly_cua_hang",
            "port": 3306
        }

        self.conn = None
        self.cursor = None
        self.connect_db()
        self.create_tables()

    def connect_db(self):
        try:
            if self.conn and self.conn.is_connected():
                self.conn.close()

            self.conn = mysql.connector.connect(**self.config)

            if self.conn.is_connected():
                self.cursor = self.conn.cursor(dictionary=True)
                print("Kết nối Database thành công!")

        except Error as e:
            self.conn = None
            self.cursor = None
            print(f"Lỗi kết nối database: {e}")

    def ensure_connection(self):
        try:
            if self.conn is None or not self.conn.is_connected():
                self.connect_db()

            if self.conn:
                self.conn.ping(reconnect=True, attempts=3, delay=1)
                self.cursor = self.conn.cursor(dictionary=True)

            return self.conn is not None and self.cursor is not None

        except Error as e:
            print(f"Lỗi kiểm tra kết nối database: {e}")
            self.connect_db()
            return self.conn is not None and self.cursor is not None

    def create_tables(self):
        if not self.ensure_connection():
            return

        try:
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    price DECIMAL(15,2) DEFAULT 0,
                    quantity INT DEFAULT 0,
                    description TEXT,
                    image_path TEXT,
                    category VARCHAR(100) DEFAULT 'Khác',
                    size VARCHAR(50),
                    color VARCHAR(50),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS customers (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    fullname VARCHAR(255) NOT NULL,
                    phone VARCHAR(30),
                    address TEXT,
                    product_name TEXT,
                    product_price DECIMAL(15,2) DEFAULT 0,
                    status VARCHAR(100) DEFAULT 'Hoàn thành',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    customer_id INT,
                    total_price DECIMAL(15,2) DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (customer_id) REFERENCES customers(id)
                    ON DELETE CASCADE
                )
            """)

            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS order_items (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    order_id INT,
                    product_id INT,
                    quantity INT DEFAULT 1,
                    price DECIMAL(15,2) DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (order_id) REFERENCES orders(id)
                    ON DELETE CASCADE,
                    FOREIGN KEY (product_id) REFERENCES products(id)
                    ON DELETE SET NULL
                )
            """)

            self.conn.commit()
            print("Đã kiểm tra/tạo bảng thành công!")

        except Exception as e:
            print(f"Lỗi tạo bảng database: {e}")

    def get_all_products(self):
        if not self.ensure_connection():
            return []

        try:
            query = """
                SELECT id, name, price, quantity, description,
                       image_path, category, size, color
                FROM products
                ORDER BY id DESC
            """
            self.cursor.execute(query)
            return self.cursor.fetchall() or []

        except Exception as e:
            print(f"Lỗi lấy danh sách sản phẩm: {e}")
            return []

    def add_product(self, data):
        if not self.ensure_connection():
            return False

        try:
            query = """
                INSERT INTO products
                (name, price, quantity, description, image_path, category, size, color)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """

            values = (
                data.get("name", ""),
                float(data.get("price", 0) or 0),
                int(data.get("quantity", 0) or 0),
                data.get("description", ""),
                data.get("image_path", ""),
                data.get("category", "Khác"),
                data.get("size", ""),
                data.get("color", "")
            )

            self.cursor.execute(query, values)
            self.conn.commit()
            return True

        except Exception as e:
            print(f"Lỗi thêm sản phẩm SQL: {e}")
            return False

    def update_product(self, p_id, data):
        if not self.ensure_connection():
            return False

        try:
            query = """
                UPDATE products SET
                    name=%s,
                    price=%s,
                    quantity=%s,
                    description=%s,
                    image_path=%s,
                    category=%s,
                    size=%s,
                    color=%s
                WHERE id=%s
            """

            values = (
                data.get("name", ""),
                float(data.get("price", 0) or 0),
                int(data.get("quantity", 0) or 0),
                data.get("description", ""),
                data.get("image_path", ""),
                data.get("category", "Khác"),
                data.get("size", ""),
                data.get("color", ""),
                p_id
            )

            self.cursor.execute(query, values)
            self.conn.commit()
            return True

        except Exception as e:
            print(f"Lỗi cập nhật sản phẩm SQL: {e}")
            return False

    def delete_product(self, p_id):
        if not self.ensure_connection():
            return False

        try:
            self.cursor.execute("DELETE FROM products WHERE id=%s", (p_id,))
            self.conn.commit()
            return True

        except Exception as e:
            print(f"Lỗi xóa sản phẩm: {e}")
            return False

    def add_order(self, name, phone, address, cart_items, total_price):
        if not self.ensure_connection():
            return False

        try:
            items_str = ", ".join([item.get("name", "") for item in cart_items]) if isinstance(cart_items, list) else str(cart_items)
            clean_price = float(str(total_price).replace(",", "").replace("VNĐ", "").strip() or 0)

            query_cust = """
                INSERT INTO customers
                (fullname, phone, address, product_name, product_price, status)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            self.cursor.execute(query_cust, (name, phone, address, items_str, clean_price, "Hoàn thành"))
            customer_id = self.cursor.lastrowid

            query_order = """
                INSERT INTO orders (customer_id, total_price)
                VALUES (%s, %s)
            """
            self.cursor.execute(query_order, (customer_id, clean_price))
            order_id = self.cursor.lastrowid

            if isinstance(cart_items, list):
                for item in cart_items:
                    product_id = item.get("id")
                    quantity = int(item.get("quantity", 1) or 1)
                    price = float(item.get("price", 0) or 0)

                    query_item = """
                        INSERT INTO order_items
                        (order_id, product_id, quantity, price)
                        VALUES (%s, %s, %s, %s)
                    """
                    self.cursor.execute(query_item, (order_id, product_id, quantity, price))

                    query_stock = """
                        UPDATE products
                        SET quantity = quantity - %s
                        WHERE id = %s
                    """
                    self.cursor.execute(query_stock, (quantity, product_id))

            self.conn.commit()
            return True

        except Exception as e:
            if self.conn:
                self.conn.rollback()
            print(f"Lỗi lưu hóa đơn: {e}")
            return False

    def get_all_orders(self):
        if not self.ensure_connection():
            return []

        try:
            query = """
                SELECT
                    o.id AS order_id,
                    c.fullname,
                    c.phone,
                    c.address,
                    p.name AS product_name,
                    p.size,
                    p.color,
                    oi.quantity,
                    oi.price,
                    o.total_price,
                    o.created_at
                FROM orders o
                LEFT JOIN customers c ON o.customer_id = c.id
                LEFT JOIN order_items oi ON o.id = oi.order_id
                LEFT JOIN products p ON oi.product_id = p.id
                ORDER BY o.created_at DESC
            """
            self.cursor.execute(query)
            return self.cursor.fetchall() or []

        except Exception as e:
            print(f"Lỗi lấy dữ liệu hóa đơn chi tiết: {e}")
            return []

    def get_all_customers(self):
        if not self.ensure_connection():
            return []

        try:
            query = """
                SELECT id, fullname, phone, address, product_name,
                       product_price, created_at, status
                FROM customers
                ORDER BY id DESC
            """
            self.cursor.execute(query)
            return self.cursor.fetchall() or []

        except Exception as e:
            print(f"Lỗi lấy danh sách khách hàng: {e}")
            return []

    def get_inventory_stats(self):
        if not self.ensure_connection():
            return {"total_items": 0, "low_stock_count": 0}

        try:
            self.cursor.execute("SELECT COUNT(*) AS total FROM products")
            total_items = self.cursor.fetchone()["total"] or 0

            self.cursor.execute("SELECT COUNT(*) AS total FROM products WHERE quantity < 30")
            low_stock_count = self.cursor.fetchone()["total"] or 0

            return {
                "total_items": total_items,
                "low_stock_count": low_stock_count
            }

        except Exception as e:
            print(f"Lỗi thống kê kho: {e}")
            return {"total_items": 0, "low_stock_count": 0}

    def get_dashboard_stats(self):
        if not self.ensure_connection():
            return {
                "total_revenue": 0,
                "total_orders": 0,
                "total_customers": 0,
                "low_stock_count": 0
            }

        try:
            self.cursor.execute("SELECT COALESCE(SUM(total_price), 0) AS total FROM orders")
            total_revenue = self.cursor.fetchone()["total"] or 0

            self.cursor.execute("SELECT COUNT(*) AS total FROM orders")
            total_orders = self.cursor.fetchone()["total"] or 0

            self.cursor.execute("SELECT COUNT(*) AS total FROM customers")
            total_customers = self.cursor.fetchone()["total"] or 0

            low_stock_count = self.get_inventory_stats()["low_stock_count"]

            return {
                "total_revenue": int(total_revenue),
                "total_orders": total_orders,
                "total_customers": total_customers,
                "low_stock_count": low_stock_count
            }

        except Exception as e:
            print(f"Lỗi thống kê dashboard: {e}")
            return {
                "total_revenue": 0,
                "total_orders": 0,
                "total_customers": 0,
                "low_stock_count": 0
            }

    def get_revenue_by_day(self):
        if not self.ensure_connection():
            return ["T2", "T3", "T4", "T5", "T6", "T7", "CN"], [0] * 7

        try:
            query = """
                SELECT DATE(created_at) AS date, COALESCE(SUM(total_price), 0) AS revenue
                FROM orders
                WHERE created_at >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
                GROUP BY DATE(created_at)
                ORDER BY DATE(created_at) ASC
            """
            self.cursor.execute(query)
            rows = self.cursor.fetchall()

            revenue_map = {
                (datetime.now() - timedelta(days=i)).strftime("%d/%m"): 0
                for i in range(6, -1, -1)
            }

            for row in rows:
                date_str = row["date"].strftime("%d/%m")
                if date_str in revenue_map:
                    revenue_map[date_str] = int(row["revenue"] or 0)

            return list(revenue_map.keys()), list(revenue_map.values())

        except Exception as e:
            print(f"Lỗi lấy doanh thu theo ngày: {e}")
            return ["T2", "T3", "T4", "T5", "T6", "T7", "CN"], [0] * 7

    def close(self):
        try:
            if self.cursor:
                self.cursor.close()
            if self.conn and self.conn.is_connected():
                self.conn.close()
        except Exception:
            pass

    def get_top_customers(self):

        if not self.ensure_connection():
            return []

        try:

            query = """
                SELECT
                    c.id,
                    c.fullname,
                    c.phone,

                    COUNT(DISTINCT o.id) AS total_orders,

                    SUM(oi.quantity * oi.price) AS total_spent,

                    CASE
                        WHEN SUM(oi.quantity * oi.price) >= 20000000 THEN 'Kim Cương'
                        WHEN SUM(oi.quantity * oi.price) >= 10000000 THEN 'Vàng'
                        WHEN SUM(oi.quantity * oi.price) >= 5000000 THEN 'Bạc'
                        ELSE 'Thường'
                    END AS member_rank

                FROM customers c

                INNER JOIN orders o
                    ON c.id = o.customer_id

                INNER JOIN order_items oi
                    ON o.id = oi.order_id

                GROUP BY c.id

                ORDER BY total_spent DESC
            """

            self.cursor.execute(query)

            return self.cursor.fetchall()

        except Exception as e:
            print("Lỗi get_top_customers:", e)
            return []

    def get_customer_history(self, customer_id):

        if not self.ensure_connection():
            return []

        try:

            query = """
                SELECT 
                    o.id AS order_id,
                    o.created_at,
                    p.name AS product_name,
                    oi.quantity,
                    oi.price,
                    (oi.quantity * oi.price) AS total_price
                FROM orders o

                INNER JOIN order_items oi
                    ON o.id = oi.order_id

                INNER JOIN products p
                    ON oi.product_id = p.id

                WHERE o.customer_id = %s

                ORDER BY o.created_at DESC
            """

            self.cursor.execute(query, (customer_id,))

            result = self.cursor.fetchall()

            print("RESULT:", result)

            return result

        except Exception as e:
            print("LỖI get_customer_history:", e)
            return []
        
    def get_customer_history(self, customer_id):
        if not self.ensure_connection():
            return []

        try:
            query = """
                SELECT
                    o.id AS order_id,
                    o.created_at,
                    p.name AS product_name,
                    oi.quantity,
                    oi.price,
                    (oi.quantity * oi.price) AS total_price
                FROM orders o
                JOIN order_items oi ON o.id = oi.order_id
                JOIN products p ON oi.product_id = p.id
                WHERE o.customer_id = %s
                ORDER BY o.created_at DESC
            """

            self.cursor.execute(query, (customer_id,))
            return self.cursor.fetchall()

        except Exception as e:
            print(f"Lỗi lấy lịch sử mua hàng: {e}")
            return []
        
    def get_customer_ranking(self):

        if not self.ensure_connection():
            return []

        try:

            query = """
                SELECT 
                    c.id,
                    c.fullname,
                    c.phone,
                    COUNT(o.id) AS total_orders,
                    SUM(o.total_price) AS total_spent
                FROM customers c

                LEFT JOIN orders o
                    ON c.id = o.customer_id

                GROUP BY c.id

                ORDER BY total_spent DESC
            """

            self.cursor.execute(query)

            return self.cursor.fetchall()

        except Exception as e:
            print("Lỗi xếp hạng khách hàng:", e)
            return []
        
    def get_customer_history_by_phone(self, phone):

        if not self.ensure_connection():
            return []

        try:

            query = """
                SELECT 
                    o.id AS order_id,
                    p.name AS product_name,
                    oi.quantity,
                    oi.price,
                    (oi.quantity * oi.price) AS total_price,
                    o.created_at
                FROM orders o

                INNER JOIN customers c
                    ON o.customer_id = c.id

                INNER JOIN order_items oi
                    ON o.id = oi.order_id

                INNER JOIN products p
                    ON oi.product_id = p.id

                WHERE c.phone = %s

                ORDER BY o.created_at DESC
            """

            self.cursor.execute(query, (phone,))

            return self.cursor.fetchall()

        except Exception as e:
            print("Lỗi lịch sử mua:", e)
            return []
        
    def get_monthly_revenue(self):

        query = """
            SELECT 
                MONTH(created_at) as month,
                SUM(total_price) as revenue
            FROM orders
            GROUP BY MONTH(created_at)
            ORDER BY MONTH(created_at)
        """

        self.cursor.execute(query)

        return self.cursor.fetchall()


    def get_yearly_revenue(self):

        query = """
            SELECT 
                YEAR(created_at) as year,
                SUM(total_price) as revenue
            FROM orders
            GROUP BY YEAR(created_at)
            ORDER BY YEAR(created_at)
        """

        self.cursor.execute(query)

        return self.cursor.fetchall()