import mysql.connector

class ProductModel:
    def __init__(self):

        self.config = {
            'host': 'localhost',
            'user': 'root',
            'password': '',
            'database': 'quan_ly_cua_hang'
        }

        self.conn = mysql.connector.connect(**self.config)
        self.cursor = self.conn.cursor(dictionary=True)

    # =========================
    # LẤY TOÀN BỘ SẢN PHẨM
    # =========================
    def get_all_products(self):

        try:

            query = "SELECT * FROM products"

            self.cursor.execute(query)

            return self.cursor.fetchall()

        except Exception as e:

            print("GET PRODUCT ERROR:", e)

            return []

    # =========================
    # XUẤT KHO
    # =========================
    def export_stock(self, product_id, quantity):

        try:

            query = """
                UPDATE products
                SET quantity = quantity - %s
                WHERE id = %s
                AND quantity >= %s
            """

            self.cursor.execute(query, (
                quantity,
                product_id,
                quantity
            ))

            self.conn.commit()

            return self.cursor.rowcount > 0

        except Exception as e:
            print("Lỗi export_stock:", e)
            return False

    # =========================
    # ĐÓNG KẾT NỐI
    # =========================
    def __del__(self):

        try:
            self.cursor.close()
            self.conn.close()
        except:
            pass

    def import_stock(self, product_id, quantity):

        try:

            query = """
                UPDATE products
                SET quantity = quantity + %s
                WHERE id = %s
            """

            self.cursor.execute(
                query,
                (quantity, product_id)
            )

            self.conn.commit()

            print("UPDATE SUCCESS")

            return self.cursor.rowcount > 0

        except Exception as e:

            print("IMPORT ERROR:", e)

            return False