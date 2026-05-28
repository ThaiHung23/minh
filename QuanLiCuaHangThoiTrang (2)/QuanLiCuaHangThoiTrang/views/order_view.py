import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import datetime


class OrderPage(ctk.CTkFrame):
    def __init__(self, parent=None, controller=None):
        super().__init__(parent, fg_color="#f3f6fb")

        self.controller = controller
        self.orders_data = []
        self.grouped_orders = []
        self.selected_order = None

        self.bg = "#f3f6fb"
        self.card = "#ffffff"
        self.text = "#0f172a"
        self.muted = "#64748b"
        self.orange = "#ff8a65"
        self.green = "#00c982"
        self.blue = "#06b6d4"
        self.red = "#ff5c7a"

        self.detail_labels = {}
        self.render()

    def render(self):
        main = ctk.CTkFrame(self, fg_color=self.bg)
        main.pack(fill="both", expand=True, padx=18, pady=18)

        header = ctk.CTkFrame(main, fg_color=self.bg)
        header.pack(fill="x", pady=(0, 14))

        ctk.CTkLabel(
            header,
            text="Quản lý hóa đơn",
            font=("Segoe UI", 28, "bold"),
            text_color=self.text
        ).pack(side="left")

        ctk.CTkButton(
            header,
            text="← Về Dashboard",
            width=160,
            height=42,
            corner_radius=10,
            fg_color="#334155",
            hover_color="#1e293b",
            command=lambda: self.open_page("DashboardPage")
        ).pack(side="right")

        stats = ctk.CTkFrame(main, fg_color=self.bg)
        stats.pack(fill="x", pady=(0, 16))

        self.total_invoice_label = self.create_stat_card(stats, 0, "Tổng hóa đơn", "0", self.orange)
        self.total_revenue_label = self.create_stat_card(stats, 1, "Tổng doanh thu", "0 VNĐ", self.green)
        self.total_product_label = self.create_stat_card(stats, 2, "Sản phẩm đã bán", "0", self.blue)
        self.today_invoice_label = self.create_stat_card(stats, 3, "Hóa đơn hôm nay", "0", self.red)

        for i in range(4):
            stats.grid_columnconfigure(i, weight=1)

        body = ctk.CTkFrame(main, fg_color=self.bg)
        body.pack(fill="both", expand=True)
        body.grid_columnconfigure(0, weight=3)
        body.grid_columnconfigure(1, weight=2)
        body.grid_rowconfigure(0, weight=1)

        left = ctk.CTkFrame(body, fg_color=self.card, corner_radius=16)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        right = ctk.CTkScrollableFrame(body, fg_color=self.card, corner_radius=16)
        right.grid(row=0, column=1, sticky="nsew")

        top_left = ctk.CTkFrame(left, fg_color=self.card)
        top_left.pack(fill="x", padx=18, pady=(18, 10))

        ctk.CTkLabel(
            top_left,
            text="Danh sách hóa đơn",
            font=("Segoe UI", 20, "bold"),
            text_color=self.text
        ).pack(side="left")

        self.search_entry = ctk.CTkEntry(
            top_left,
            placeholder_text="Tìm mã HĐ, tên KH, SĐT...",
            height=40,
            width=320,
            corner_radius=10,
            font=("Segoe UI", 13)
        )
        self.search_entry.pack(side="right")
        self.search_entry.bind("<KeyRelease>", lambda e: self.search_order())

        table_frame = ctk.CTkFrame(left, fg_color=self.card)
        table_frame.pack(fill="both", expand=True, padx=18, pady=(0, 18))

        columns = (
            "order_id",
            "fullname",
            "phone",
            "address",
            "total_quantity",
            "total_price",
            "created_at"
        )

        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=18)

        headings = {
            "order_id": "Mã HĐ",
            "fullname": "Khách hàng",
            "phone": "SĐT",
            "address": "Địa chỉ",
            "total_quantity": "Tổng SL",
            "total_price": "Tổng tiền",
            "created_at": "Ngày tạo"
        }

        widths = {
            "order_id": 70,
            "fullname": 150,
            "phone": 120,
            "address": 180,
            "total_quantity": 80,
            "total_price": 140,
            "created_at": 150
        }

        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="center", stretch=False)

        style = ttk.Style()
        style.theme_use("default")
        style.configure(
            "Treeview",
            background="#ffffff",
            foreground="#0f172a",
            rowheight=38,
            fieldbackground="#ffffff",
            font=("Segoe UI", 10)
        )
        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 10, "bold"),
            background="#e2e8f0",
            foreground="#0f172a"
        )
        style.map(
            "Treeview",
            background=[("selected", "#ff8a65")],
            foreground=[("selected", "white")]
        )

        scrollbar_y = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        scrollbar_x = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)

        self.tree.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar_y.grid(row=0, column=1, sticky="ns")
        scrollbar_x.grid(row=1, column=0, sticky="ew")

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        self.tree.bind("<<TreeviewSelect>>", self.on_select_order)
        self.tree.bind("<ButtonRelease-1>", self.on_select_order)

        ctk.CTkLabel(
            right,
            text="Chi tiết hóa đơn",
            font=("Segoe UI", 24, "bold"),
            text_color=self.text
        ).pack(anchor="w", padx=20, pady=(20, 6))

        ctk.CTkLabel(
            right,
            text="Ấn vào một hóa đơn để xem thông tin khách hàng và sản phẩm.",
            font=("Segoe UI", 13),
            text_color=self.muted
        ).pack(anchor="w", padx=20, pady=(0, 16))

        self.create_section(right, "THÔNG TIN HÓA ĐƠN", [
            ("order_id", "Mã hóa đơn"),
            ("created_at", "Ngày tạo"),
            ("total_price", "Tổng tiền"),
            ("total_quantity", "Tổng số lượng"),
        ])

        self.create_section(right, "THÔNG TIN KHÁCH HÀNG", [
            ("fullname", "Tên khách hàng"),
            ("phone", "Số điện thoại"),
            ("address", "Địa chỉ"),
        ])

        self.product_section = ctk.CTkFrame(right, fg_color="#f8fafc", corner_radius=14)
        self.product_section.pack(fill="x", padx=20, pady=(0, 14))

        ctk.CTkLabel(
            self.product_section,
            text="DANH SÁCH SẢN PHẨM TRONG HÓA ĐƠN",
            font=("Segoe UI", 17, "bold"),
            text_color=self.text
        ).pack(anchor="w", padx=16, pady=(14, 8))

        self.product_list_frame = ctk.CTkFrame(self.product_section, fg_color="#f8fafc")
        self.product_list_frame.pack(fill="x", padx=16, pady=(0, 14))

        ctk.CTkButton(
            right,
            text="Làm mới dữ liệu",
            height=44,
            corner_radius=12,
            fg_color=self.blue,
            hover_color="#0891b2",
            font=("Segoe UI", 14, "bold"),
            command=self.refresh_from_controller
        ).pack(fill="x", padx=20, pady=(10, 10))

        ctk.CTkButton(
            right,
            text="In / xem trước hóa đơn",
            height=44,
            corner_radius=12,
            fg_color=self.orange,
            hover_color="#f97316",
            font=("Segoe UI", 14, "bold"),
            command=self.print_invoice
        ).pack(fill="x", padx=20, pady=(0, 20))

    def create_stat_card(self, parent, col, title, value, color):
        card = ctk.CTkFrame(parent, fg_color=color, corner_radius=8)
        card.grid(row=0, column=col, padx=8, sticky="nsew")

        ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 14, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=18, pady=(14, 0))

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Segoe UI", 24, "bold"),
            text_color="white"
        )
        value_label.pack(anchor="w", padx=18, pady=(4, 14))

        return value_label

    def create_section(self, parent, title, rows):
        section = ctk.CTkFrame(parent, fg_color="#f8fafc", corner_radius=14)
        section.pack(fill="x", padx=20, pady=(0, 14))

        ctk.CTkLabel(
            section,
            text=title,
            font=("Segoe UI", 17, "bold"),
            text_color=self.text
        ).pack(anchor="w", padx=16, pady=(14, 8))

        for key, label in rows:
            row = ctk.CTkFrame(section, fg_color="#f8fafc")
            row.pack(fill="x", padx=16, pady=7)

            ctk.CTkLabel(
                row,
                text=label + ":",
                font=("Segoe UI", 13, "bold"),
                text_color=self.muted,
                width=125,
                anchor="w"
            ).pack(side="left")

            value_label = ctk.CTkLabel(
                row,
                text="---",
                font=("Segoe UI", 13, "bold"),
                text_color=self.text,
                anchor="w",
                justify="left",
                wraplength=260
            )
            value_label.pack(side="left", fill="x", expand=True)

            self.detail_labels[key] = value_label

    def update_table(self, data):
        self.orders_data = data or []
        self.grouped_orders = self.group_orders(self.orders_data)
        self.fill_table(self.grouped_orders)
        self.update_stats(self.grouped_orders)

        if self.grouped_orders:
            self.show_detail(self.grouped_orders[0])

    def group_orders(self, data):
        grouped = {}

        for row in data:
            order_id = row.get("order_id")

            if order_id not in grouped:
                grouped[order_id] = {
                    "order_id": row.get("order_id"),
                    "fullname": row.get("fullname"),
                    "phone": row.get("phone"),
                    "address": row.get("address"),
                    "total_price": row.get("total_price"),
                    "created_at": row.get("created_at"),
                    "items": [],
                    "total_quantity": 0
                }

            quantity = int(self.to_number(row.get("quantity")))
            if quantity <= 0:
                quantity = 1

            item = {
                "product_name": self.safe_value(row.get("product_name")),
                "size": self.safe_value(row.get("size")),
                "color": self.safe_value(row.get("color")),
                "quantity": quantity,
                "price": row.get("price")
            }

            grouped[order_id]["items"].append(item)
            grouped[order_id]["total_quantity"] += quantity

        return list(grouped.values())

    def fill_table(self, data):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for row in data:
            self.tree.insert(
                "",
                "end",
                values=(
                    self.safe_value(row.get("order_id")),
                    self.safe_value(row.get("fullname")),
                    self.safe_value(row.get("phone")),
                    self.safe_value(row.get("address")),
                    self.safe_value(row.get("total_quantity")),
                    self.format_money(row.get("total_price")),
                    self.format_date(row.get("created_at"))
                )
            )

    def on_select_order(self, event=None):
        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(selected[0], "values")

        if not values:
            return

        order_id = str(values[0])

        found = None
        for row in self.grouped_orders:
            if str(row.get("order_id")) == order_id:
                found = row
                break

        if found:
            self.show_detail(found)

    def show_detail(self, row):
        self.selected_order = row

        data = {
            "order_id": self.safe_value(row.get("order_id")),
            "created_at": self.format_date(row.get("created_at")),
            "total_price": self.format_money(row.get("total_price")),
            "total_quantity": self.safe_value(row.get("total_quantity")),
            "fullname": self.safe_value(row.get("fullname")),
            "phone": self.safe_value(row.get("phone")),
            "address": self.safe_value(row.get("address")),
        }

        for key, value in data.items():
            if key in self.detail_labels:
                self.detail_labels[key].configure(text=value)

        self.show_products(row.get("items", []))

    def show_products(self, items):
        for widget in self.product_list_frame.winfo_children():
            widget.destroy()

        if not items:
            ctk.CTkLabel(
                self.product_list_frame,
                text="Chưa có dữ liệu sản phẩm",
                font=("Segoe UI", 13, "bold"),
                text_color=self.red
            ).pack(anchor="w", pady=8)
            return

        for index, item in enumerate(items, start=1):
            box = ctk.CTkFrame(
                self.product_list_frame,
                fg_color="#ffffff",
                corner_radius=10,
                border_width=1,
                border_color="#e2e8f0"
            )
            box.pack(fill="x", pady=6)

            ctk.CTkLabel(
                box,
                text=f"{index}. {item.get('product_name')}",
                font=("Segoe UI", 14, "bold"),
                text_color=self.text,
                anchor="w"
            ).pack(fill="x", padx=12, pady=(10, 2))

            info = (
                f"Size: {item.get('size')} | "
                f"Màu: {item.get('color')} | "
                f"SL: {item.get('quantity')} | "
                f"Đơn giá: {self.format_money(item.get('price'))}"
            )

            ctk.CTkLabel(
                box,
                text=info,
                font=("Segoe UI", 12),
                text_color=self.muted,
                anchor="w",
                justify="left"
            ).pack(fill="x", padx=12, pady=(0, 10))

    def update_stats(self, data):
        total_invoice = len(data)
        total_revenue = 0
        total_quantity = 0
        today_count = 0
        today = datetime.now().date()

        for row in data:
            total_revenue += self.to_number(row.get("total_price"))
            total_quantity += self.to_number(row.get("total_quantity"))

            created_at = row.get("created_at")
            if isinstance(created_at, datetime) and created_at.date() == today:
                today_count += 1

        self.total_invoice_label.configure(text=str(total_invoice))
        self.total_revenue_label.configure(text=self.format_money(total_revenue))
        self.total_product_label.configure(text=str(int(total_quantity)))
        self.today_invoice_label.configure(text=str(today_count))

    def search_order(self):
        keyword = self.search_entry.get().strip().lower()

        if not keyword:
            self.fill_table(self.grouped_orders)
            return

        filtered = []

        for row in self.grouped_orders:
            product_names = " ".join([str(item.get("product_name", "")) for item in row.get("items", [])])

            text = " ".join([
                str(row.get("order_id", "")),
                str(row.get("fullname", "")),
                str(row.get("phone", "")),
                str(row.get("address", "")),
                product_names,
                str(row.get("created_at", "")),
            ]).lower()

            if keyword in text:
                filtered.append(row)

        self.fill_table(filtered)

    def refresh_from_controller(self):
        if self.controller and hasattr(self.controller, "refresh_order_data"):
            self.controller.refresh_order_data()
            messagebox.showinfo("Thành công", "Đã làm mới dữ liệu hóa đơn.")

    def print_invoice(self):
        if not self.selected_order:
            messagebox.showwarning("Thông báo", "Vui lòng chọn một hóa đơn để in.")
            return

        invoice = self.selected_order
        product_lines = ""

        for index, item in enumerate(invoice.get("items", []), start=1):
            product_lines += (
                f"{index}. {item.get('product_name')}\n"
                f"   Size: {item.get('size')} | Màu: {item.get('color')} | "
                f"SL: {item.get('quantity')} | Đơn giá: {self.format_money(item.get('price'))}\n"
            )

        content = f"""
MINH TRÍ STORE
==============================

HÓA ĐƠN BÁN HÀNG

Mã hóa đơn: {self.safe_value(invoice.get("order_id"))}
Ngày tạo: {self.format_date(invoice.get("created_at"))}

THÔNG TIN KHÁCH HÀNG
Khách hàng: {self.safe_value(invoice.get("fullname"))}
Số điện thoại: {self.safe_value(invoice.get("phone"))}
Địa chỉ: {self.safe_value(invoice.get("address"))}

SẢN PHẨM ĐÃ MUA
{product_lines}

THANH TOÁN
Tổng số lượng: {self.safe_value(invoice.get("total_quantity"))}
Tổng tiền: {self.format_money(invoice.get("total_price"))}

Cảm ơn quý khách!
==============================
"""

        messagebox.showinfo("Xem trước hóa đơn", content)

    def open_page(self, page_name):
        if self.controller and hasattr(self.controller, "show_frame"):
            if page_name in self.controller.pages:
                self.controller.show_frame(page_name)

    def safe_value(self, value):
        if value is None or value == "" or str(value).lower() == "none":
            return "Chưa có dữ liệu"
        return str(value)

    def format_money(self, value):
        try:
            number = float(value or 0)
            return f"{int(number):,} VNĐ".replace(",", ".")
        except Exception:
            return "0 VNĐ"

    def to_number(self, value):
        try:
            if value is None or str(value).lower() in ["none", "chưa có dữ liệu"]:
                return 0
            return float(value)
        except Exception:
            return 0

    def format_date(self, value):
        if not value:
            return "Chưa có dữ liệu"

        if isinstance(value, datetime):
            return value.strftime("%d/%m/%Y %H:%M")

        return str(value)


OrderView = OrderPage