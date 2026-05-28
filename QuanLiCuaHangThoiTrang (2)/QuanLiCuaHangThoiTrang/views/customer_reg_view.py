import customtkinter as ctk
from tkinter import messagebox


class CustomerRegistrationPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="#f8fafc")

        self.controller = controller
        self.cart_items = []

        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=30, pady=(20, 10))

        ctk.CTkLabel(
            header,
            text="THÔNG TIN ĐẶT HÀNG",
            font=("Segoe UI", 28, "bold"),
            text_color="#1e293b"
        ).pack(side="left")

        self.main_container = ctk.CTkFrame(self, fg_color="white", corner_radius=20)
        self.main_container.pack(fill="both", expand=True, padx=30, pady=20)

        self.left_col = ctk.CTkFrame(
            self.main_container,
            fg_color="#f1f5f9",
            width=420,
            corner_radius=15
        )
        self.left_col.pack(side="left", fill="both", padx=20, pady=20)
        self.left_col.pack_propagate(False)

        ctk.CTkLabel(
            self.left_col,
            text="SẢN PHẨM ĐÃ CHỌN",
            font=("Segoe UI", 17, "bold"),
            text_color="#475569"
        ).pack(pady=15)

        self.scroll_cart = ctk.CTkScrollableFrame(
            self.left_col,
            fg_color="transparent",
            height=360
        )
        self.scroll_cart.pack(fill="both", expand=True, padx=10)

        self.total_frame = ctk.CTkFrame(
            self.left_col,
            fg_color="#e2e8f0",
            height=90,
            corner_radius=10
        )
        self.total_frame.pack(fill="x", padx=15, pady=15)

        ctk.CTkLabel(
            self.total_frame,
            text="TỔNG THANH TOÁN:",
            font=("Segoe UI", 13, "bold")
        ).pack(pady=(12, 0))

        self.total_price_lbl = ctk.CTkLabel(
            self.total_frame,
            text="0 VNĐ",
            font=("Segoe UI", 24, "bold"),
            text_color="#ef4444"
        )
        self.total_price_lbl.pack(pady=(0, 10))

        self.right_col = ctk.CTkFrame(
            self.main_container,
            fg_color="transparent"
        )
        self.right_col.pack(side="left", fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(
            self.right_col,
            text="Vui lòng nhập đầy đủ thông tin khách hàng",
            font=("Segoe UI", 17, "bold"),
            text_color="#1e293b"
        ).pack(anchor="w", pady=(0, 8))

        ctk.CTkLabel(
            self.right_col,
            text="Thông tin này sẽ được lưu vào hóa đơn và hiển thị tại trang Quản lý hóa đơn.",
            font=("Segoe UI", 13),
            text_color="#64748b"
        ).pack(anchor="w", pady=(0, 20))

        self.name_ent = self.create_input_field("Họ và tên khách hàng:", "Nhập tên khách hàng...")
        self.phone_ent = self.create_input_field("Số điện thoại:", "Nhập số điện thoại...")
        self.address_ent = self.create_input_field("Địa chỉ nhận hàng:", "Nhập địa chỉ cụ thể...")

        btn_frame = ctk.CTkFrame(self.right_col, fg_color="transparent")
        btn_frame.pack(fill="x", pady=30)

        self.btn_confirm = ctk.CTkButton(
            btn_frame,
            text="XÁC NHẬN ĐƠN HÀNG",
            height=55,
            corner_radius=12,
            font=("Segoe UI", 16, "bold"),
            fg_color="#10b981",
            hover_color="#059669",
            command=self.handle_confirm
        )
        self.btn_confirm.pack(side="left", expand=True, fill="x", padx=(0, 10))

        self.btn_back = ctk.CTkButton(
            btn_frame,
            text="QUAY LẠI",
            height=55,
            corner_radius=12,
            font=("Segoe UI", 16, "bold"),
            fg_color="#64748b",
            hover_color="#475569",
            command=lambda: self.controller.show_frame("SalesPage")
        )
        self.btn_back.pack(side="left", expand=True, fill="x")

    def create_input_field(self, label_text, placeholder):
        container = ctk.CTkFrame(self.right_col, fg_color="transparent")
        container.pack(fill="x", pady=10)

        ctk.CTkLabel(
            container,
            text=label_text,
            font=("Segoe UI", 14, "bold"),
            text_color="#334155"
        ).pack(anchor="w")

        entry = ctk.CTkEntry(
            container,
            placeholder_text=placeholder,
            height=46,
            corner_radius=10,
            font=("Segoe UI", 13)
        )
        entry.pack(fill="x", pady=(6, 0))

        return entry

    def update_view(self, cart_data):
        self.cart_items = cart_data or []

        for widget in self.scroll_cart.winfo_children():
            widget.destroy()

        total_all = 0

        for index, item in enumerate(self.cart_items, start=1):
            item_frame = ctk.CTkFrame(
                self.scroll_cart,
                fg_color="white",
                corner_radius=10
            )
            item_frame.pack(fill="x", pady=6, padx=5)

            name = item.get("name", "Chưa có tên")
            price = float(item.get("price", 0) or 0)
            size = item.get("size", "Chưa có size")
            color = item.get("color", "Chưa có màu")
            quantity = int(item.get("quantity", 1) or 1)

            total_line = price * quantity
            total_all += total_line

            ctk.CTkLabel(
                item_frame,
                text=f"{index}. {name}",
                font=("Segoe UI", 13, "bold"),
                text_color="#0f172a",
                anchor="w"
            ).pack(fill="x", padx=12, pady=(10, 2))

            ctk.CTkLabel(
                item_frame,
                text=f"Size: {size} | Màu: {color} | SL: {quantity}",
                font=("Segoe UI", 12),
                text_color="#64748b",
                anchor="w"
            ).pack(fill="x", padx=12)

            ctk.CTkLabel(
                item_frame,
                text=f"Đơn giá: {self.format_money(price)}",
                font=("Segoe UI", 12, "bold"),
                text_color="#2563eb",
                anchor="w"
            ).pack(fill="x", padx=12, pady=(2, 10))

        self.total_price_lbl.configure(text=self.format_money(total_all))

        self.name_ent.delete(0, "end")
        self.phone_ent.delete(0, "end")
        self.address_ent.delete(0, "end")

    def handle_confirm(self):
        name = self.name_ent.get().strip()
        phone = self.phone_ent.get().strip()
        addr = self.address_ent.get().strip()

        if not self.cart_items:
            messagebox.showerror("Lỗi", "Giỏ hàng trống!")
            return

        if not name or not phone or not addr:
            messagebox.showwarning("Chú ý", "Vui lòng nhập đầy đủ thông tin giao hàng!")
            return

        fixed_cart_items = []

        for item in self.cart_items:
            fixed_cart_items.append({
                "id": item.get("id"),
                "name": item.get("name", "Sản phẩm"),
                "price": float(item.get("price", 0) or 0),
                "quantity": int(item.get("quantity", 1) or 1),
                "size": item.get("size", "Chưa có size"),
                "color": item.get("color", "Chưa có màu"),
                "variant": item.get("variant", "")
            })

        total_price = sum(
            float(item.get("price", 0) or 0) * int(item.get("quantity", 1) or 1)
            for item in fixed_cart_items
        )

        customer_data = (
            name,
            phone,
            addr,
            fixed_cart_items,
            total_price
        )

        self.controller.save_order_process(customer_data)

    def format_money(self, value):
        try:
            return f"{int(float(value or 0)):,} VNĐ".replace(",", ".")
        except Exception:
            return "0 VNĐ"