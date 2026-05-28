import customtkinter as ctk
from PIL import Image
import os
from tkinter import messagebox
from models.database import ProductModel

class SalesPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="#F1F5F9")

        self.controller = controller
        self.cart = []
        self.all_products = []
        self.current_category = "Tất cả"
        self.payment_method = "Tiền mặt"
        self.db = ProductModel()

        self.bank_name = "TECHCOMBANK"
        self.bank_account = "9160 4200 4567 89"
        self.bank_owner = "DANG DUC TRI"
        self.qr_path = os.path.join("images", "qr_bank.png")

        self.category_alias = {
            "Tất cả": ["tất cả"],
            "Áo": ["áo", "ao", "shirt", "sơ mi", "hoodie"],
            "Quần": ["quần", "quan", "pants", "jean", "váy", "vay", "chân váy"],
            "Giày dép": ["giày", "giay", "dép", "dep", "shoe", "sneaker"]
        }

        self.render()

    def render(self):
        self.main_container = ctk.CTkFrame(self, fg_color="#F1F5F9")
        self.main_container.pack(fill="both", expand=True, padx=18, pady=16)

        self.main_container.grid_columnconfigure(0, weight=1)
        self.main_container.grid_columnconfigure(1, weight=0)
        self.main_container.grid_rowconfigure(0, weight=1)

        self.left_frame = ctk.CTkFrame(self.main_container, fg_color="#F1F5F9")
        self.left_frame.grid(row=0, column=0, sticky="nsew", padx=(0, 16))

        self.cart_panel = ctk.CTkFrame(
            self.main_container,
            fg_color="#FFFFFF",
            corner_radius=22,
            width=410
        )
        self.cart_panel.grid(row=0, column=1, sticky="ns")
        self.cart_panel.grid_propagate(False)

        self.build_product_area()
        self.build_cart_area()

    def build_product_area(self):
        header = ctk.CTkFrame(self.left_frame, fg_color="#F1F5F9")
        header.pack(fill="x", pady=(0, 12))

        ctk.CTkLabel(
            header,
            text="DANH SÁCH SẢN PHẨM",
            font=("Segoe UI", 26, "bold"),
            text_color="#1E293B"
        ).pack(side="left")

        self.search_entry = ctk.CTkEntry(
            header,
            placeholder_text="Tìm kiếm sản phẩm, màu, size, danh mục...",
            width=360,
            height=42,
            corner_radius=12,
            font=("Segoe UI", 13)
        )
        self.search_entry.pack(side="right")
        self.search_entry.bind("<KeyRelease>", lambda e: self.apply_filters())

        self.category_frame = ctk.CTkFrame(self.left_frame, fg_color="#F1F5F9")
        self.category_frame.pack(fill="x", pady=(0, 14))

        self.category_buttons = {}
        categories = ["Tất cả", "Áo", "Quần", "Giày dép"]

        for cat in categories:
            btn = ctk.CTkButton(
                self.category_frame,
                text=cat,
                width=145,
                height=42,
                corner_radius=12,
                fg_color="#FFFFFF",
                text_color="#0F172A",
                border_width=1,
                border_color="#CBD5E1",
                hover_color="#E0F2FE",
                font=("Segoe UI", 13, "bold"),
                command=lambda c=cat: self.select_category(c)
            )
            btn.pack(side="left", padx=(0, 10))
            self.category_buttons[cat] = btn

        self.product_count_label = ctk.CTkLabel(
            self.left_frame,
            text="",
            font=("Segoe UI", 13, "bold"),
            text_color="#64748B"
        )
        self.product_count_label.pack(anchor="w", pady=(0, 8))

        self.products_scroll = ctk.CTkScrollableFrame(
            self.left_frame,
            fg_color="#F1F5F9"
        )
        self.products_scroll.pack(fill="both", expand=True)

        self.select_category("Tất cả")

    def build_cart_area(self):
        ctk.CTkLabel(
            self.cart_panel,
            text="🛒 GIỎ HÀNG",
            font=("Segoe UI", 22, "bold"),
            text_color="#1E293B"
        ).pack(pady=(20, 6))

        ctk.CTkLabel(
            self.cart_panel,
            text="Sản phẩm đã chọn sẽ hiển thị ở đây",
            font=("Segoe UI", 12),
            text_color="#64748B"
        ).pack(pady=(0, 8))

        self.customer_search_entry = ctk.CTkEntry(
            self.cart_panel,
            placeholder_text="Tìm khách hàng theo tên hoặc SĐT...",
            height=40,
            corner_radius=10
        )
        self.customer_search_entry.pack(fill="x", padx=16, pady=(0, 10))

        self.customer_search_entry.bind(
            "<KeyRelease>",
            lambda e: self.search_old_customers()
        )

        self.customer_result_frame = ctk.CTkScrollableFrame(
            self.cart_panel,
            height=120,
            fg_color="#F8FAFC"
        )
        self.customer_result_frame.pack(fill="x", padx=16, pady=(0, 10))

        self.cart_items_frame = ctk.CTkScrollableFrame(
            self.cart_panel,
            fg_color="#FFFFFF",
            height=430
        )
        self.cart_items_frame.pack(fill="both", expand=True, padx=16, pady=(0, 8))

        self.summary_frame = ctk.CTkFrame(
            self.cart_panel,
            fg_color="#F8FAFC",
            corner_radius=18
        )
        self.summary_frame.pack(fill="x", padx=18, pady=14)

        self.total_label = ctk.CTkLabel(
            self.summary_frame,
            text="Tổng cộng: 0 VNĐ",
            font=("Segoe UI", 20, "bold"),
            text_color="#EF4444"
        )
        self.total_label.pack(pady=(18, 12))

        self.btn_checkout = ctk.CTkButton(
            self.summary_frame,
            text="XÁC NHẬN THANH TOÁN",
            fg_color="#10B981",
            hover_color="#059669",
            height=52,
            corner_radius=12,
            font=("Segoe UI", 15, "bold"),
            command=self.open_payment_popup
        )
        self.btn_checkout.pack(fill="x", padx=16, pady=(0, 16))

        self.refresh_cart_ui()

    def update_view(self, products, on_edit=None, on_delete=None):
        self.all_products = products or []
        self.apply_filters()

    def select_category(self, category):
        self.current_category = category

        for cat, btn in self.category_buttons.items():
            if cat == category:
                btn.configure(fg_color="#2563EB", text_color="#FFFFFF", border_width=0)
            else:
                btn.configure(fg_color="#FFFFFF", text_color="#0F172A", border_width=1)

        self.apply_filters()

    def apply_filters(self):
        keyword = self.search_entry.get().strip().lower() if hasattr(self, "search_entry") else ""
        filtered = []

        for p in self.all_products:
            full_text = (
                str(p.get("name", "")).lower()
                + " "
                + str(p.get("category", "")).lower()
                + " "
                + str(p.get("color", "")).lower()
                + " "
                + str(p.get("size", "")).lower()
                + " "
                + str(p.get("description", "")).lower()
            )

            if self.is_match_category(p, self.current_category) and (keyword == "" or keyword in full_text):
                filtered.append(p)

        self.render_products(filtered)

    def is_match_category(self, product, selected_category):
        if selected_category == "Tất cả":
            return True

        text = (
            str(product.get("name", "")).lower()
            + " "
            + str(product.get("category", "")).lower()
            + " "
            + str(product.get("description", "")).lower()
        )

        aliases = self.category_alias.get(selected_category, [selected_category.lower()])
        return any(alias in text for alias in aliases)

    def render_products(self, products):
        for widget in self.products_scroll.winfo_children():
            widget.destroy()

        self.product_count_label.configure(
            text=f"Danh mục: {self.current_category} | Tìm thấy: {len(products)} sản phẩm"
        )

        if not products:
            ctk.CTkLabel(
                self.products_scroll,
                text="Không tìm thấy sản phẩm trong mục này.",
                font=("Segoe UI", 18, "bold"),
                text_color="#64748B"
            ).pack(pady=50)
            return

        grid = ctk.CTkFrame(self.products_scroll, fg_color="#F1F5F9")
        grid.pack(fill="both", expand=True)

        columns_count = 4

        for i, p in enumerate(products):
            row = i // columns_count
            col = i % columns_count
            self.create_product_card(grid, row, col, p)

        for i in range(columns_count):
            grid.grid_columnconfigure(i, weight=1)

    def create_product_card(self, parent, row, col, p):
        card = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            corner_radius=16,
            border_width=1,
            border_color="#E2E8F0"
        )
        card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")

        img_path = p.get("image_path", "")

        if img_path and os.path.exists(img_path):
            try:
                img = ctk.CTkImage(Image.open(img_path), size=(145, 125))
                ctk.CTkLabel(card, image=img, text="").pack(pady=(12, 6))
            except Exception:
                ctk.CTkLabel(
                    card,
                    text="Không tải được ảnh",
                    height=125,
                    text_color="#EF4444"
                ).pack(pady=(12, 6))
        else:
            ctk.CTkLabel(
                card,
                text="Không có ảnh",
                height=125,
                text_color="#94A3B8"
            ).pack(pady=(12, 6))

        name = p.get("name", "Sản phẩm")
        price = float(p.get("price", 0) or 0)
        size = p.get("size", "Tùy chọn") or "Tùy chọn"
        color = p.get("color", "Tùy chọn") or "Tùy chọn"
        category = p.get("category", "Khác") or "Khác"
        quantity = p.get("quantity", 0)

        ctk.CTkLabel(
            card,
            text=name,
            font=("Segoe UI", 14, "bold"),
            text_color="#0F172A",
            wraplength=145
        ).pack(padx=8, pady=(2, 4))

        ctk.CTkLabel(
            card,
            text=self.format_money(price),
            font=("Segoe UI", 13, "bold"),
            text_color="#2563EB"
        ).pack(pady=(0, 4))

        ctk.CTkLabel(
            card,
            text=f"{category} | Size: {size} | Màu: {color}",
            font=("Segoe UI", 10),
            text_color="#64748B",
            wraplength=155
        ).pack(pady=(0, 2))

        stock_color = "#16A34A" if int(quantity or 0) > 0 else "#EF4444"
        stock_text = f"Tồn kho: {quantity}" if int(quantity or 0) > 0 else "Hết hàng"

        ctk.CTkLabel(
            card,
            text=stock_text,
            font=("Segoe UI", 10, "bold"),
            text_color=stock_color
        ).pack(pady=(0, 8))

        ctk.CTkButton(
            card,
            text="+ Thêm vào giỏ",
            fg_color="#6366F1",
            hover_color="#4F46E5",
            height=36,
            corner_radius=10,
            font=("Segoe UI", 12, "bold"),
            command=lambda item=p: self.open_variant_selector(item)
        ).pack(fill="x", padx=12, pady=(0, 12))

    def open_variant_selector(self, product):
        stock = int(product.get("quantity", 0) or 0)
        if stock <= 0:
            messagebox.showwarning("Thông báo", "Sản phẩm này đã hết hàng.")
            return

        name = product.get("name", "Sản phẩm")
        category_text = self.get_product_text(product)

        sizes = self.get_sizes_by_product(category_text)
        colors = self.get_colors_by_product(category_text)

        popup = ctk.CTkToplevel(self)
        popup.title("Chọn phân loại sản phẩm")
        popup.geometry("460x620")
        popup.resizable(False, False)
        popup.attributes("-topmost", True)
        popup.grab_set()

        ctk.CTkLabel(
            popup,
            text=name.upper(),
            font=("Segoe UI", 18, "bold"),
            text_color="#6366F1",
            wraplength=390
        ).pack(pady=(24, 8))

        ctk.CTkLabel(
            popup,
            text=f"Tồn kho hiện tại: {stock}",
            font=("Segoe UI", 13, "bold"),
            text_color="#16A34A"
        ).pack(pady=(0, 18))

        ctk.CTkLabel(
            popup,
            text="Chọn size:",
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=48)

        size_var = ctk.StringVar(value=sizes[0])
        ctk.CTkOptionMenu(
            popup,
            values=sizes,
            variable=size_var,
            width=360,
            height=42
        ).pack(pady=(8, 16))

        ctk.CTkLabel(
            popup,
            text="Chọn màu sắc:",
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=48)

        color_var = ctk.StringVar(value=colors[0])
        ctk.CTkOptionMenu(
            popup,
            values=colors,
            variable=color_var,
            width=360,
            height=42
        ).pack(pady=(8, 16))

        ctk.CTkLabel(
            popup,
            text="Số lượng:",
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w", padx=48)

        quantity_entry = ctk.CTkEntry(
            popup,
            width=360,
            height=42,
            placeholder_text="Nhập số lượng khách muốn mua"
        )
        quantity_entry.insert(0, "1")
        quantity_entry.pack(pady=(8, 10))

        ctk.CTkButton(
            popup,
            text="XÁC NHẬN THÊM VÀO GIỎ",
            fg_color="#10B981",
            hover_color="#059669",
            height=52,
            width=360,
            corner_radius=12,
            font=("Segoe UI", 14, "bold"),
            command=lambda: self.confirm_add_to_cart(
                popup,
                product,
                size_var.get(),
                color_var.get(),
                quantity_entry.get()
            )
        ).pack(pady=(10, 12))

        ctk.CTkButton(
            popup,
            text="HỦY",
            fg_color="#64748B",
            hover_color="#475569",
            height=42,
            width=360,
            corner_radius=12,
            font=("Segoe UI", 13, "bold"),
            command=popup.destroy
        ).pack()

    def get_product_text(self, product):
        return (
            str(product.get("name", "")).lower()
            + " "
            + str(product.get("category", "")).lower()
            + " "
            + str(product.get("description", "")).lower()
        )

    def get_sizes_by_product(self, text):
        if any(word in text for word in ["giày", "giay", "dép", "dep", "shoe", "sneaker"]):
            return [str(i) for i in range(35, 46)]

        if any(word in text for word in ["quần", "quan", "jean", "pants", "váy", "vay", "chân váy"]):
            return ["FreeSize", "26", "27", "28", "29", "30", "31", "32", "33", "34", "35", "36"]

        return ["FreeSize", "S", "M", "L", "XL", "XXL"]

    def get_colors_by_product(self, text):
        if any(word in text for word in ["giày", "giay", "dép", "dep", "shoe", "sneaker"]):
            return ["Trắng", "Đen", "Xanh", "Nâu", "Kem", "Xám"]

        if any(word in text for word in ["quần", "quan", "jean", "pants", "váy", "vay", "chân váy"]):
            return ["Đen", "Xanh Jean", "Xanh Đậm", "Khaki", "Trắng", "Nâu", "Hồng"]

        return ["Mặc định", "Trắng", "Đen", "Xám", "Kem", "Hồng", "Đỏ", "Xanh"]

    def confirm_add_to_cart(self, popup, product, size, color, quantity_text):
        try:
            quantity = int(quantity_text)
            if quantity <= 0:
                raise ValueError
        except Exception:
            messagebox.showwarning("Lỗi", "Số lượng phải là số nguyên lớn hơn 0.")
            return

        stock = int(product.get("quantity", 0) or 0)
        if quantity > stock:
            messagebox.showwarning("Lỗi", f"Số lượng tồn kho chỉ còn {stock}.")
            return

        self.add_to_cart(product, size, color, quantity)
        popup.destroy()

    def add_to_cart(self, item, size, color, quantity=1):
        cart_data = {
            "id": item.get("id"),
            "name": item.get("name"),
            "variant": f"Size {size} - {color}",
            "price": float(item.get("price", 0) or 0),
            "quantity": int(quantity or 1),
            "size": size,
            "color": color,
            "payment_method": ""
        }

        self.cart.append(cart_data)
        self.refresh_cart_ui()

    def remove_from_cart(self, index):
        if 0 <= index < len(self.cart):
            self.cart.pop(index)
            self.refresh_cart_ui()

    def calculate_cart_total(self):
        total = 0
        for item in self.cart:
            total += float(item.get("price", 0) or 0) * int(item.get("quantity", 1) or 1)
        return total

    def refresh_cart_ui(self):
        for widget in self.cart_items_frame.winfo_children():
            widget.destroy()

        total = self.calculate_cart_total()

        if not self.cart:
            ctk.CTkLabel(
                self.cart_items_frame,
                text="Giỏ hàng đang trống",
                font=("Segoe UI", 14, "bold"),
                text_color="#94A3B8"
            ).pack(pady=30)

        for i, item in enumerate(self.cart):
            row = ctk.CTkFrame(
                self.cart_items_frame,
                fg_color="#F8FAFC",
                corner_radius=12
            )
            row.pack(fill="x", pady=6)

            left = ctk.CTkFrame(row, fg_color="#F8FAFC")
            left.pack(side="left", fill="both", expand=True, padx=10, pady=8)

            ctk.CTkLabel(
                left,
                text=item["name"],
                font=("Segoe UI", 12, "bold"),
                text_color="#0F172A",
                anchor="w",
                wraplength=230
            ).pack(anchor="w")

            ctk.CTkLabel(
                left,
                text=f"{item['variant']} | SL: {item['quantity']}",
                font=("Segoe UI", 11),
                text_color="#64748B",
                anchor="w"
            ).pack(anchor="w", pady=(2, 0))

            line_total = float(item["price"]) * int(item["quantity"])

            ctk.CTkLabel(
                left,
                text=self.format_money(line_total),
                font=("Segoe UI", 12, "bold"),
                text_color="#2563EB",
                anchor="w"
            ).pack(anchor="w", pady=(2, 0))

            ctk.CTkButton(
                row,
                text="✕",
                width=32,
                height=32,
                corner_radius=8,
                fg_color="#FEE2E2",
                text_color="#EF4444",
                hover_color="#FECACA",
                command=lambda idx=i: self.remove_from_cart(idx)
            ).pack(side="right", padx=8)

        self.total_label.configure(text=f"Tổng cộng: {self.format_money(total)}")

    def open_payment_popup(self):
        if not self.cart:
            messagebox.showwarning("Thông báo", "Giỏ hàng đang trống!")
            return

        popup = ctk.CTkToplevel(self)
        popup.title("Xác nhận thanh toán")
        popup.geometry("540x760")
        popup.resizable(False, False)
        popup.attributes("-topmost", True)
        popup.grab_set()

        selected_method = ctk.StringVar(value="Tiền mặt")

        ctk.CTkLabel(
            popup,
            text="XÁC NHẬN THANH TOÁN",
            font=("Segoe UI", 22, "bold"),
            text_color="#0F172A"
        ).pack(pady=(20, 6))

        ctk.CTkLabel(
            popup,
            text=f"Tổng tiền: {self.format_money(self.calculate_cart_total())}",
            font=("Segoe UI", 18, "bold"),
            text_color="#EF4444"
        ).pack(pady=(0, 16))

        method_frame = ctk.CTkFrame(
            popup,
            fg_color="#F8FAFC",
            corner_radius=14
        )
        method_frame.pack(fill="x", padx=24, pady=(0, 14))

        ctk.CTkLabel(
            method_frame,
            text="Chọn phương thức thanh toán",
            font=("Segoe UI", 14, "bold"),
            text_color="#334155"
        ).pack(anchor="w", padx=16, pady=(14, 8))

        qr_container = ctk.CTkFrame(
            popup,
            fg_color="#FFFFFF",
            corner_radius=16,
            border_width=1,
            border_color="#E2E8F0"
        )

        def refresh_method_view():
            if selected_method.get() == "Chuyển khoản":
                qr_container.pack(fill="both", expand=True, padx=24, pady=(0, 14))
            else:
                qr_container.pack_forget()

        ctk.CTkRadioButton(
            method_frame,
            text="Tiền mặt",
            variable=selected_method,
            value="Tiền mặt",
            font=("Segoe UI", 14, "bold"),
            command=refresh_method_view
        ).pack(anchor="w", padx=18, pady=6)

        ctk.CTkRadioButton(
            method_frame,
            text="Chuyển khoản",
            variable=selected_method,
            value="Chuyển khoản",
            font=("Segoe UI", 14, "bold"),
            command=refresh_method_view
        ).pack(anchor="w", padx=18, pady=(6, 14))

        self.build_qr_container(qr_container)

        button_frame = ctk.CTkFrame(popup, fg_color="transparent")
        button_frame.pack(fill="x", padx=24, pady=(0, 20))

        ctk.CTkButton(
            button_frame,
            text="HOÀN TẤT THANH TOÁN",
            fg_color="#10B981",
            hover_color="#059669",
            height=48,
            corner_radius=12,
            font=("Segoe UI", 14, "bold"),
            command=lambda: self.complete_payment(popup, selected_method.get())
        ).pack(side="left", fill="x", expand=True, padx=(0, 8))

        ctk.CTkButton(
            button_frame,
            text="HỦY",
            fg_color="#64748B",
            hover_color="#475569",
            height=48,
            corner_radius=12,
            font=("Segoe UI", 14, "bold"),
            command=popup.destroy
        ).pack(side="left", fill="x", expand=True)

        refresh_method_view()

    def build_qr_container(self, parent):
        for widget in parent.winfo_children():
            widget.destroy()

        ctk.CTkLabel(
            parent,
            text="QUÉT MÃ ĐỂ CHUYỂN KHOẢN",
            font=("Segoe UI", 15, "bold"),
            text_color="#0F172A"
        ).pack(pady=(14, 6))

        ctk.CTkLabel(
            parent,
            text=f"{self.bank_owner}\n{self.bank_account}",
            font=("Segoe UI", 16, "bold"),
            text_color="#111827",
            justify="center"
        ).pack(pady=(0, 8))

        if os.path.exists(self.qr_path):
            try:
                qr_img = ctk.CTkImage(
                    Image.open(self.qr_path),
                    size=(280, 280)
                )
                qr_label = ctk.CTkLabel(parent, image=qr_img, text="")
                qr_label.pack(pady=(0, 10))
            except Exception:
                ctk.CTkLabel(
                    parent,
                    text="Không tải được ảnh QR",
                    text_color="#EF4444",
                    font=("Segoe UI", 13, "bold")
                ).pack(pady=20)
        else:
            ctk.CTkLabel(
                parent,
                text="Chưa có ảnh QR\nHãy lưu ảnh QR vào: images/qr_bank.jpg",
                text_color="#EF4444",
                font=("Segoe UI", 13, "bold"),
                justify="center"
            ).pack(pady=20)

        ctk.CTkLabel(
            parent,
            text=(
                f"Ngân hàng: {self.bank_name}\n"
                f"Số tiền: {self.format_money(self.calculate_cart_total())}\n"
                f"Nội dung CK: THANHTOAN MINHTRI"
            ),
            font=("Segoe UI", 13, "bold"),
            text_color="#334155",
            justify="center"
        ).pack(pady=(0, 14))

    def complete_payment(self, popup, method):
        self.payment_method = method

        for item in self.cart:
            item["payment_method"] = method

        self.controller.payment_method = method
        popup.destroy()

        if hasattr(self.controller, "go_to_customer_registration_multi"):
            self.controller.go_to_customer_registration_multi(self.cart)

    def clear_cart(self):
        self.cart = []
        self.payment_method = "Tiền mặt"
        self.refresh_cart_ui()

    def format_money(self, value):
        try:
            return f"{int(float(value or 0)):,} VNĐ".replace(",", ".")
        except Exception:
            return "0 VNĐ"
        
    def search_old_customers(self):
        keyword = self.customer_search_entry.get().strip()

        for widget in self.customer_result_frame.winfo_children():
            widget.destroy()

        if keyword == "":
            return

        customers = self.db.search_customers(keyword)

        if not customers:
            ctk.CTkLabel(
                self.customer_result_frame,
                text="Không tìm thấy khách hàng",
                text_color="red"
            ).pack(pady=5)
            return

        for customer in customers:
            item = ctk.CTkFrame(
                self.customer_result_frame,
                fg_color="#FFFFFF",
                corner_radius=8
            )
            item.pack(fill="x", pady=4, padx=2)

            info_text = (
                f"{customer['fullname']} | "
                f"{customer['phone']}\n"
                f"Đã mua: {customer['product_name']}"
            )

            ctk.CTkLabel(
                item,
                text=info_text,
                justify="left",
                anchor="w"
            ).pack(side="left", padx=10, pady=8)

            ctk.CTkButton(
                item,
                text="Chọn",
                width=70,
                command=lambda c=customer: self.select_old_customer(c)
            ).pack(side="right", padx=8)


    def select_old_customer(self, customer):
        messagebox.showinfo(
            "Khách hàng cũ",
            f"Đã chọn khách hàng:\n\n"
            f"Tên: {customer['fullname']}\n"
            f"SĐT: {customer['phone']}\n"
            f"Địa chỉ: {customer['address']}"
        )