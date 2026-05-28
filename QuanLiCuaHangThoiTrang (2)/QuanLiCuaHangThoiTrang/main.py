import customtkinter as ctk
from tkinter import messagebox
import os
import sys
from datetime import datetime

# 1. CẤU HÌNH ĐƯỜNG DẪN HỆ THỐNG
root_path = os.path.dirname(os.path.abspath(__file__))
if root_path not in sys.path:
    sys.path.append(root_path)

# Thêm đường dẫn để nhận diện các thư mục con
sys.path.append(os.path.join(root_path, 'views'))
sys.path.append(os.path.join(root_path, 'models'))

from models.database import ProductModel


class LoginView(ctk.CTk):
    def __init__(self, on_login_success):
        super().__init__()
        self.on_login_success = on_login_success
        self.title("MINH TRÍ STORE - LOGIN")
        self.geometry("450x650")
        self.resizable(False, False)
        self.configure(fg_color="#0f172a")

        # Căn giữa màn hình
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (450 // 2)
        y = (self.winfo_screenheight() // 2) - (650 // 2)
        self.geometry(f"+{x}+{y}")

        self.card = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=30)
        self.card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.85, relheight=0.75)

        ctk.CTkLabel(self.card, text="M T", font=("Arial Black", 45), text_color="#2563eb").pack(pady=(40, 5))
        ctk.CTkLabel(self.card, text="ĐĂNG NHẬP", font=("Segoe UI", 20, "bold"), text_color="#1e293b").pack()

        self.user_entry = ctk.CTkEntry(self.card, placeholder_text="Tên đăng nhập", width=320, height=50,
                                       corner_radius=15)
        self.user_entry.pack(pady=10)

        self.pass_entry = ctk.CTkEntry(self.card, placeholder_text="Mật khẩu", show="*", width=320, height=50,
                                       corner_radius=15)
        self.pass_entry.pack(pady=10)

        self.btn_login = ctk.CTkButton(self.card, text="VÀO HỆ THỐNG", width=320, height=55, corner_radius=15,
                                       font=("Segoe UI", 14, "bold"), fg_color="#2563eb",
                                       command=self.on_login_success)
        self.btn_login.pack(pady=(35, 20))


class MainController:
    def __init__(self):
        ctk.set_appearance_mode("light")
        self.model = ProductModel()
        self.view = None
        self.pages = {}
        self.run_login()

    def run_login(self):
        self.login_screen = LoginView(on_login_success=self.check_login_role)
        self.login_screen.mainloop()

    def check_login_role(self):
        u = self.login_screen.user_entry.get().strip()
        p = self.login_screen.pass_entry.get().strip()
        if u == "admin" and p == "123456":
            self.login_screen.destroy()
            self.init_admin_app()
        else:
            messagebox.showerror("Lỗi", "Tài khoản hoặc mật khẩu không đúng!")

    def init_admin_app(self):
        from views.main_view import MainView
        from views.dashboard_view import DashboardPage
        from views.product_view import ProductPage
        from views.sales_view import SalesPage
        from views.customer_reg_view import CustomerRegistrationPage
        from views.customer_view import CustomerPage
        from views.inventory_view import InventoryPage
        from views.report_view import ReportPage
        # Giả sử bạn đã tạo file views/order_view.py
        try:
            from views.order_view import OrderPage
        except ImportError:
            OrderPage = None

        self.view = MainView(self)

        # Danh sách các trang
        all_pages = [DashboardPage, ProductPage, SalesPage,
                     CustomerRegistrationPage, CustomerPage, InventoryPage, ReportPage]
        if OrderPage: all_pages.append(OrderPage)

        for PageClass in all_pages:
            page_name = PageClass.__name__
            frame = PageClass(parent=self.view.container, controller=self)
            self.pages[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        # Ánh xạ menu sidebar
        menu_mapping = {
            'btn_dash': "DashboardPage",
            'btn_sales': "SalesPage",
            'btn_orders': "OrderPage",  # Nút mới cho hóa đơn
            'btn_prod': "ProductPage",
            'btn_inv': "InventoryPage",
            'btn_cust': "CustomerPage",
            'btn_report': "ReportPage"
        }

        for btn_attr, target_page in menu_mapping.items():
            if hasattr(self.view, btn_attr):
                getattr(self.view, btn_attr).configure(command=lambda p=target_page: self.show_frame(p))

        if hasattr(self.view, 'btn_logout'):
            self.view.btn_logout.configure(command=self.logout_process)

        self.refresh_all_data()
        self.show_frame("DashboardPage")
        self.view.mainloop()

    def show_frame(self, page_name):
        page = self.pages.get(page_name)
        if page:
            page.tkraise()
            # Làm mới dữ liệu theo trang
            if page_name == "DashboardPage":
                self.refresh_dashboard_data()
            elif page_name == "ProductPage":
                self.refresh_product_data("ProductPage")
            elif page_name == "SalesPage":
                self.refresh_product_data("SalesPage")
            elif page_name == "CustomerPage":
                self.refresh_customer_data()
            elif page_name == "InventoryPage":
                self.refresh_inventory_data()
            elif page_name == "ReportPage":
                self.refresh_report_data()
            elif page_name == "OrderPage":
                self.refresh_order_data()

    def refresh_all_data(self):
        """Đồng bộ hóa toàn bộ các trang dữ liệu"""
        self.refresh_product_data("ProductPage")
        self.refresh_product_data("SalesPage")
        self.refresh_inventory_data()
        self.refresh_dashboard_data()
        self.refresh_customer_data()
        self.refresh_order_data()

    # --- QUẢN LÝ SẢN PHẨM ---
    def refresh_product_data(self, page_name):
        raw_data = self.model.get_all_products()
        normalized_data = []
        for p in raw_data:
            raw_time = p.get('updated_at')
            formatted_time = "---"
            if raw_time:
                if isinstance(raw_time, datetime):
                    formatted_time = raw_time.strftime("%d/%m/%Y %H:%M")
                else:
                    formatted_time = str(raw_time)

            item = {
                'id': p.get('id'),
                'name': p.get('name', 'N/A'),
                'price': p.get('price', 0),
                'quantity': p.get('quantity', 0),
                'description': p.get('description', ''),
                'image_path': p.get('image_path', ''),
                'category': str(p.get('category', 'Khác')).strip() or 'Khác',
                'size': p.get('size', 'FreeSize') if p.get('size') else 'FreeSize',
                'color': p.get('color', 'Mặc định') if p.get('color') else 'Mặc định',
                'updated_at': formatted_time
            }
            normalized_data.append(item)

        if page_name in self.pages:
            target_page = self.pages[page_name]
            if page_name == "ProductPage" and hasattr(target_page, "update_table"):
                target_page.update_table(normalized_data)
            elif page_name == "SalesPage" and hasattr(target_page, "update_view"):
                target_page.update_view(normalized_data)

    def open_add_popup(self):
        from views.product_entry_window import ProductEntryWindow
        ProductEntryWindow(self.view, self.add_product_callback, edit_mode=False)

    def add_product_callback(self, data):
        if self.model.add_product(data):
            messagebox.showinfo("Thành công", "Đã thêm sản phẩm mới!")
            self.refresh_all_data()
        else:
            messagebox.showerror("Lỗi", "Không thể thêm sản phẩm.")

    def open_edit_popup(self, product_data):
        from views.product_entry_window import ProductEntryWindow
        ProductEntryWindow(self.view, self.update_product_callback, edit_mode=True, data=product_data)

    def update_product_callback(self, p_id, data):
        if self.model.update_product(p_id, data):
            messagebox.showinfo("Thành công", "Đã cập nhật thông tin sản phẩm!")
            self.refresh_all_data()
        else:
            messagebox.showerror("Lỗi", "Cập nhật thất bại.")

    def delete_product_callback(self, p_id):
        if messagebox.askyesno("Xác nhận", "Xóa sản phẩm này khỏi hệ thống?"):
            if self.model.delete_product(p_id):
                self.refresh_all_data()
            else:
                messagebox.showerror("Lỗi", "Không thể xóa sản phẩm.")

    # --- QUẢN LÝ ĐƠN HÀNG & THANH TOÁN ---
    def go_to_customer_registration_multi(self, cart_data):
        """Mở trang nhập thông tin khách hàng, truyền kèm dữ liệu giỏ hàng"""
        if "CustomerRegistrationPage" in self.pages:
            target_page = self.pages["CustomerRegistrationPage"]
            if hasattr(target_page, "update_view"):
                target_page.update_view(cart_data)  # cart_data là list dict sản phẩm
                self.show_frame("CustomerRegistrationPage")

    def save_order_process(self, data):
        """Xử lý lưu hóa đơn đa tầng (Customer -> Order -> Order Items)"""
        try:
            # data nhận từ CustomerRegistrationPage: (name, phone, addr, cart_items, total_price)
            name, phone, addr, cart_items, total_price = data

            # Gọi hàm add_order mới trong model (hàm xử lý 3 bảng và trừ kho)
            if self.model.add_order(name, phone, addr, cart_items, total_price):
                messagebox.showinfo("Thành công", f"Hóa đơn của {name} đã được xuất và trừ kho!")

                if "SalesPage" in self.pages:
                    sales_pg = self.pages["SalesPage"]
                    if hasattr(sales_pg, "clear_cart"): sales_pg.clear_cart()

                self.show_frame("SalesPage")
                self.refresh_all_data()
            else:
                messagebox.showerror("Lỗi", "Lỗi lưu Database. Kiểm tra bảng orders/order_items.")
        except Exception as e:
            messagebox.showerror("Lỗi hệ thống", f"Chi tiết lỗi: {e}")

    # --- LÀM MỚI DỮ LIỆU PHỤ TRỢ ---
    def refresh_order_data(self):
        """Làm mới danh sách hóa đơn (nếu có trang OrderPage)"""
        if "OrderPage" in self.pages:
            # Giả sử model có hàm get_all_orders
            if hasattr(self.model, "get_all_orders"):
                data = self.model.get_all_orders()
                self.pages["OrderPage"].update_table(data)

    def refresh_inventory_data(self):
        data = self.model.get_all_products()
        stats = self.model.get_inventory_stats()
        if "InventoryPage" in self.pages:
            self.pages["InventoryPage"].update_table(data)
            self.pages["InventoryPage"].update_inventory_stats(stats['total_items'], stats['low_stock_count'])

    def refresh_dashboard_data(self):
        stats = self.model.get_dashboard_stats()
        days, revenues = self.model.get_revenue_by_day()
        stats["chart_days"] = days
        stats["chart_revenue"] = revenues

        if "DashboardPage" in self.pages:
            self.pages["DashboardPage"].update_dashboard_data(stats)

    def refresh_customer_data(self):
        data = self.model.get_all_customers()
        if "CustomerPage" in self.pages:
            self.pages["CustomerPage"].update_table(data)

    def refresh_report_data(self):
        stats = self.model.get_dashboard_stats()
        days, revenues = self.model.get_revenue_by_day()
        stats['chart_days'] = days
        stats['chart_revenue'] = revenues
        if "ReportPage" in self.pages:
            self.pages["ReportPage"].update_report_data(stats)

    def logout_process(self):
        if messagebox.askyesno("Đăng xuất", "Thoát hệ thống?"):
            self.view.destroy()
            os.execl(sys.executable, sys.executable, *sys.argv)


if __name__ == "__main__":
    app = MainController()