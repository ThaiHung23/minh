import customtkinter as ctk
from tkinter import ttk
from models.database import ProductModel


class CustomerPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="#F1F5F9")

        self.controller = controller
        self.database = ProductModel()

        # ================= HEADER =================
        self.header_container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.header_container.pack(
            fill="x",
            padx=40,
            pady=(30, 20)
        )

        ctk.CTkLabel(
            self.header_container,
            text="Quản lý khách hàng",
            font=("Segoe UI", 32, "bold"),
            text_color="#0F172A"
        ).pack(side="left")

        # Nút làm mới
        self.btn_refresh = ctk.CTkButton(
            self.header_container,
            text="↻ Làm mới",
            width=120,
            height=40,
            corner_radius=10,
            font=("Segoe UI", 14, "bold"),
            fg_color="#6366F1",
            hover_color="#4F46E5",
            command=self.controller.refresh_customer_data
        )

        self.btn_refresh.pack(side="right")

        # Nút lịch sử mua
        self.btn_history = ctk.CTkButton(
            self.header_container,
            text="🧾 Lịch sử mua",
            width=140,
            height=40,
            corner_radius=10,
            font=("Segoe UI", 14, "bold"),
            fg_color="#10B981",
            hover_color="#059669",
            command=self.open_selected_customer_history
        )

        self.btn_history.pack(side="right", padx=10)

        # ================= DASHBOARD =================
        self.stats_container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.stats_container.pack(
            fill="x",
            padx=40,
            pady=10
        )

        self.card_total = self.create_stat_card(
            self.stats_container,
            "TỔNG ĐƠN HÀNG",
            "0",
            "#3B82F6",
            "🛒"
        )

        self.card_total.pack(side="left", padx=(0, 25))

        self.card_new = self.create_stat_card(
            self.stats_container,
            "KHÁCH MỚI HÔM NAY",
            "0",
            "#10B981",
            "👤"
        )

        self.card_new.pack(side="left")

        # ================= TABLE =================
        self.table_bg = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=20
        )

        self.table_bg.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=(20, 40)
        )

        # Thanh màu trên bảng
        ctk.CTkFrame(
            self.table_bg,
            height=4,
            fg_color="#6366F1",
            corner_radius=0
        ).pack(fill="x", padx=20)

        self.setup_table_style()

        cols = (
            "id",
            "name",
            "phone",
            "address",
            "product",
            "date",
            "status"
        )

        self.tree = ttk.Treeview(
            self.table_bg,
            columns=cols,
            show="headings",
            selectmode="browse"
        )

        col_configs = {
            "id": ("ID", 60),
            "name": ("Khách Hàng", 200),
            "phone": ("Số Điện Thoại", 130),
            "address": ("Địa Chỉ Giao Hàng", 280),
            "product": ("Sản Phẩm", 180),
            "date": ("Ngày Đặt Hàng", 160),
            "status": ("Trạng Thái", 130)
        }

        for col, (text, width) in col_configs.items():
            self.tree.heading(col, text=text.upper())

            self.tree.column(
                col,
                width=width,
                anchor="center" if col in ["id", "status"] else "w"
            )

        scrollbar = ctk.CTkScrollbar(
            self.table_bg,
            orientation="vertical",
            command=self.tree.yview,
            width=12
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(20, 0),
            pady=20
        )

        scrollbar.pack(
            side="right",
            fill="y",
            padx=(0, 10),
            pady=20
        )

    # ================= CARD =================
    def create_stat_card(self, parent, title, value, color, icon):

        card = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            width=280,
            height=120,
            corner_radius=16
        )

        card.pack_propagate(False)

        icon_lbl = ctk.CTkLabel(
            card,
            text=icon,
            font=("Segoe UI", 45),
            text_color="#E2E8F0"
        )

        icon_lbl.place(
            relx=0.85,
            rely=0.4,
            anchor="center"
        )

        ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 12, "bold"),
            text_color="#64748B"
        ).pack(anchor="w", padx=20, pady=(20, 0))

        val_lbl = ctk.CTkLabel(
            card,
            text=value,
            font=("Segoe UI", 32, "bold"),
            text_color="#1E293B"
        )

        val_lbl.pack(anchor="w", padx=20)

        ctk.CTkFrame(
            card,
            height=5,
            fg_color=color,
            width=50,
            corner_radius=2
        ).place(x=20, y=100)

        if "TỔNG" in title:
            self.lbl_total_val = val_lbl

        return card

    # ================= STYLE TABLE =================
    def setup_table_style(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#FFFFFF",
            foreground="#334155",
            rowheight=50,
            font=("Segoe UI", 11),
            fieldbackground="#FFFFFF",
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            background="#F8FAFC",
            foreground="#64748B",
            font=("Segoe UI", 10, "bold"),
            borderwidth=0,
            padding=10
        )

        style.map(
            "Treeview",
            background=[('selected', '#EEF2FF')],
            foreground=[('selected', '#4F46E5')]
        )

    # ================= UPDATE TABLE =================
    def update_table(self, data):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for row in data:

            self.tree.insert(
                "",
                "end",
                values=(
                    row.get('id'),
                    row.get('fullname'),
                    row.get('phone'),
                    row.get('address'),
                    row.get('product_name'),
                    row.get('created_at'),
                    row.get('status')
                )
            )

    # ================= OPEN HISTORY =================
    def open_selected_customer_history(self):

        selected = self.tree.selection()

        if not selected:
            return

        item = self.tree.item(selected[0])

        values = item['values']

        customer = {
            'id': values[0],
            'fullname': values[1]
        }

        self.show_customer_history(customer)

    # ================= SHOW HISTORY =================
    def show_customer_history(self, customer):

        history = self.database.get_customer_history(
            customer['id']
        )

        print(customer)
        print(history)

        window = ctk.CTkToplevel(self)

        window.title("Lịch sử mua hàng")

        window.geometry("850x500")

        title = ctk.CTkLabel(
            window,
            text=f"Lịch sử mua - {customer['fullname']}",
            font=("Segoe UI", 24, "bold")
        )

        title.pack(pady=15)

        frame = ctk.CTkScrollableFrame(window)

        frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        if not history:

            ctk.CTkLabel(
                frame,
                text="Khách hàng chưa có lịch sử mua",
                font=("Segoe UI", 15)
            ).pack(pady=20)

            return

        for item in history:

            card = ctk.CTkFrame(
                frame,
                corner_radius=12
            )

            card.pack(
                fill="x",
                pady=6,
                padx=5
            )

            info = f"""
Mã đơn: #{item['order_id']}
Ngày mua: {item['created_at']}

Sản phẩm: {item['product_name']}
Số lượng: {item['quantity']}
Đơn giá: {item['price']:,} VNĐ
Tổng tiền: {item['total_price']:,} VNĐ
"""

            ctk.CTkLabel(
                card,
                text=info,
                justify="left",
                anchor="w",
                font=("Segoe UI", 13)
            ).pack(
                fill="x",
                padx=12,
                pady=10
            )