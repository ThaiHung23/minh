import customtkinter as ctk


class MainView(ctk.CTk):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.title("MINH TRÍ STORE - ERP System")
        self.geometry("1400x850")

        # --- Sidebar ---
        self.sidebar = ctk.CTkFrame(self, width=260, corner_radius=0, fg_color="#1e293b")
        self.sidebar.pack(side="left", fill="y")

        # Logo/Tên cửa hàng
        ctk.CTkLabel(self.sidebar, text="👕 QUA RANG",
                     font=ctk.CTkFont(size=26, weight="bold"),
                     text_color="#f8fafc").pack(pady=(40, 50))

        # --- Menu điều hướng ---
        # Dashboard
        self.btn_dash = self.create_nav_btn("📊  Dashboard", "DashboardPage")

        # Bán hàng
        self.btn_sales = self.create_nav_btn("💰  Bán hàng", "SalesPage")

        # MỤC MỚI: Hóa đơn (Nằm ngay sau Bán hàng để dễ quản lý giao dịch)
        self.btn_orders = self.create_nav_btn("🧾  Hóa đơn", "OrderPage")

        # Sản phẩm
        self.btn_prod = self.create_nav_btn("📦  Sản phẩm", "ProductPage")

        # Kho hàng
        self.btn_inv = self.create_nav_btn("🏭  Kho hàng", "InventoryPage")

        # Khách hàng
        self.btn_cust = self.create_nav_btn("👥  Khách hàng", "CustomerPage")

        # Báo cáo
        self.btn_report = self.create_nav_btn("📈  Báo cáo", "ReportPage")

        # Khoảng trống đẩy nút Đăng xuất xuống dưới (Tùy chọn)
        # ctk.CTkLabel(self.sidebar, text="").pack(expand=True)

        # Nút Đăng xuất
        self.btn_logout = self.create_nav_btn("🚪  Đăng xuất", "LogoutPage")
        self.btn_logout.configure(text_color="#fb7185")  # Màu đỏ/hồng nổi bật

        # --- Main Content Area (Vùng hiển thị nội dung các trang) ---
        self.container = ctk.CTkFrame(self, fg_color="#f1f5f9", corner_radius=0)
        self.container.pack(side="right", fill="both", expand=True)

        # Grid config cho container để các trang đè lên nhau chính xác
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

    def create_nav_btn(self, text, page_name):
        """Hàm hỗ trợ tạo nút menu nhanh chóng và đồng bộ"""
        btn = ctk.CTkButton(self.sidebar,
                            text=text,
                            fg_color="transparent",
                            text_color="#cbd5e1",
                            hover_color="#334155",
                            height=50,
                            anchor="w",
                            corner_radius=10,
                            font=ctk.CTkFont(size=15, weight="bold"),
                            # Lệnh gọi hàm show_frame từ Controller đã thiết lập ở file main.py
                            command=lambda: self.controller.show_frame(page_name))
        btn.pack(fill="x", padx=15, pady=8)
        return btn