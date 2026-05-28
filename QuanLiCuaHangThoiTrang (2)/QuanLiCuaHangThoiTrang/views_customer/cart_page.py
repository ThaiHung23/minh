import customtkinter as ctk
from tkinter import messagebox
import mysql.connector


class CartPage(ctk.CTkFrame):

    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="#f1f5f9")

        self.controller = controller

        # TITLE
        ctk.CTkLabel(
            self,
            text="GIỎ HÀNG",
            font=("Arial", 24, "bold")
        ).pack(pady=20)

        # SCROLL
        self.scroll = ctk.CTkScrollableFrame(
            self,
            fg_color="white",
            width=760,
            height=430
        )

        self.scroll.pack(pady=10, padx=30)

        # TOTAL
        self.total_label = ctk.CTkLabel(
            self,
            text="Tổng tiền: 0đ",
            font=("Arial", 18, "bold"),
            text_color="red"
        )

        self.total_label.pack(pady=10)

        # BUTTON
        ctk.CTkButton(
            self,
            text="THANH TOÁN",
            height=45,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            command=self.open_checkout_popup
        ).pack(pady=20)

    # =========================================
    # REFRESH CART
    # =========================================

    def refresh_cart(self, items):

        for widget in self.scroll.winfo_children():
            widget.destroy()

        if not items:

            ctk.CTkLabel(
                self.scroll,
                text="Giỏ hàng trống",
                font=("Arial", 16)
            ).pack(pady=20)

            self.total_label.configure(
                text="Tổng tiền: 0đ"
            )

            return

        total = 0

        for item in items:

            row = ctk.CTkFrame(
                self.scroll,
                fg_color="#f8fafc"
            )

            row.pack(fill="x", pady=5, padx=10)

            left = ctk.CTkFrame(
                row,
                fg_color="#f8fafc"
            )

            left.pack(side="left", padx=15, pady=10)

            ctk.CTkLabel(
                left,
                text=item["name"],
                font=("Arial", 15, "bold")
            ).pack(anchor="w")

            ctk.CTkLabel(
                left,
                text=f"SL: {item['quantity']}",
                font=("Arial", 13)
            ).pack(anchor="w")

            line_total = (
                float(item["price"]) *
                int(item["quantity"])
            )

            total += line_total

            ctk.CTkLabel(
                row,
                text=f"{line_total:,.0f}đ",
                font=("Arial", 14, "bold"),
                text_color="blue"
            ).pack(side="right", padx=20)

        self.total_label.configure(
            text=f"Tổng tiền: {total:,.0f}đ"
        )

    # =========================================
    # POPUP THANH TOÁN
    # =========================================

    def open_checkout_popup(self):

        if not self.controller.cart:

            messagebox.showwarning(
                "Thông báo",
                "Giỏ hàng trống!"
            )

            return

        popup = ctk.CTkToplevel(self)

        popup.title("Thanh toán")
        popup.geometry("420x420")

        ctk.CTkLabel(
            popup,
            text="THÔNG TIN KHÁCH HÀNG",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        name_entry = ctk.CTkEntry(
            popup,
            placeholder_text="Tên khách hàng",
            width=320
        )

        name_entry.pack(pady=10)

        phone_entry = ctk.CTkEntry(
            popup,
            placeholder_text="Số điện thoại",
            width=320
        )

        phone_entry.pack(pady=10)

        address_entry = ctk.CTkEntry(
            popup,
            placeholder_text="Địa chỉ",
            width=320
        )

        address_entry.pack(pady=10)

        ctk.CTkButton(
            popup,
            text="XÁC NHẬN THANH TOÁN",
            height=45,
            fg_color="green",
            hover_color="#15803d",
            command=lambda: self.save_order_to_database(
                popup,
                name_entry.get(),
                phone_entry.get(),
                address_entry.get()
            )
        ).pack(pady=25)

    # =========================================
    # SAVE DATABASE
    # =========================================

    def save_order_to_database(
        self,
        popup,
        customer_name,
        phone,
        address
    ):

        if not customer_name or not phone:

            messagebox.showwarning(
                "Lỗi",
                "Vui lòng nhập đầy đủ thông tin."
            )

            return

        try:

            connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="quan_ly_cua_hang"
            )

            cursor = connection.cursor()

            # =========================
            # THÊM CUSTOMER
            # =========================

            customer_query = """
                INSERT INTO customers(
                    fullname,
                    phone,
                    address,
                    status
                )
                VALUES(%s, %s, %s, %s)
            """

            cursor.execute(
                customer_query,
                (
                    customer_name,
                    phone,
                    address,
                    "Hoàn thành"
                )
            )

            connection.commit()

            customer_id = cursor.lastrowid

            # =========================
            # TÍNH TOTAL
            # =========================

            total_price = 0

            for item in self.controller.cart:

                total_price += (
                    float(item["price"]) *
                    int(item["quantity"])
                )

            # =========================
            # INSERT ORDERS
            # =========================

            order_query = """
                INSERT INTO orders(
                    customer_id,
                    total_price
                )
                VALUES(%s, %s)
            """

            cursor.execute(
                order_query,
                (
                    customer_id,
                    total_price
                )
            )

            connection.commit()

            order_id = cursor.lastrowid

            # =========================
            # INSERT ORDER ITEMS
            # =========================

            item_query = """
                INSERT INTO order_items(
                    order_id,
                    product_id,
                    quantity,
                    price
                )
                VALUES(%s, %s, %s, %s)
            """

            for item in self.controller.cart:

                cursor.execute(
                    item_query,
                    (
                        order_id,
                        item["id"],
                        item["quantity"],
                        item["price"]
                    )
                )

            connection.commit()

            # =========================
            # UPDATE STOCK
            # =========================

            update_query = """
                UPDATE products
                SET quantity = quantity - %s
                WHERE id = %s
            """

            for item in self.controller.cart:

                cursor.execute(
                    update_query,
                    (
                        item["quantity"],
                        item["id"]
                    )
                )

            connection.commit()

            messagebox.showinfo(
                "Thành công",
                "Thanh toán thành công!"
            )

            # CLEAR CART
            self.controller.cart.clear()

            self.refresh_cart(
                self.controller.cart
            )

            popup.destroy()

        except Exception as e:

            messagebox.showerror(
                "Lỗi",
                str(e)
            )