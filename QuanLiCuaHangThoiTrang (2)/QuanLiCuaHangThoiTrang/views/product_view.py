import customtkinter as ctk
from PIL import Image
import os


class ProductPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="#f8fafc")
        self.controller = controller
        self.image_refs = []  # Danh sách để giữ tham chiếu ảnh tránh bị garbage collected

        # --- HEADER ---
        self.header = ctk.CTkFrame(self, fg_color="white", height=70, corner_radius=0)
        self.header.pack(fill="x", side="top")

        ctk.CTkLabel(self.header, text="📦 DANH SÁCH SẢN PHẨM",
                     font=("Segoe UI", 20, "bold"), text_color="#1e293b").pack(side="left", padx=30)

        ctk.CTkButton(self.header, text="+ Thêm Sản Phẩm", fg_color="#2563eb",
                      hover_color="#1d4ed8", font=("Segoe UI", 13, "bold"),
                      width=150, height=40,
                      command=self.controller.open_add_popup).pack(side="right", padx=30)

        # --- VÙNG HIỂN THỊ ---
        self.scroll_container = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Cấu hình lưới 4 cột cố định
        for i in range(4):
            self.scroll_container.grid_columnconfigure(i, weight=1, uniform="column")

    def update_table(self, data):
        """Xóa cũ và nạp lại dữ liệu - Đảm bảo an toàn và tối ưu bộ nhớ"""
        # 1. Xóa các widget cũ
        for widget in self.scroll_container.winfo_children():
            widget.destroy()

        # 2. Xóa danh sách tham chiếu ảnh cũ
        self.image_refs.clear()

        if not data:
            ctk.CTkLabel(self.scroll_container, text="Chưa có sản phẩm nào trong hệ thống.",
                         font=("Segoe UI", 14), text_color="#64748b").pack(pady=50)
            return

        # 3. Duyệt dữ liệu để tạo Card
        for i, row in enumerate(data):
            try:
                col = i % 4
                r_idx = i // 4
                self.create_product_card(row, r_idx, col)
            except Exception as e:
                print(f"Lỗi hiển thị sản phẩm tại chỉ mục {i}: {e}")
                continue

    def create_product_card(self, product, r, c):
        # Card chính
        card = ctk.CTkFrame(self.scroll_container, fg_color="white", corner_radius=15,
                            border_width=1, border_color="#e2e8f0")
        card.grid(row=r, column=c, padx=10, pady=10, sticky="nsew")

        # 1. Hiển thị Ảnh (Sử dụng CTkImage để hiển thị đẹp hơn)
        img_label = ctk.CTkLabel(card, text="📷 No Image", width=200, height=200,
                                 fg_color="#f1f5f9", corner_radius=10)
        img_label.pack(pady=(15, 10), padx=15)

        img_path = product.get("image_path")
        if img_path and os.path.exists(img_path):
            try:
                pil_img = Image.open(img_path)
                # Tự động resize và tối ưu hiển thị
                ctk_img = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(200, 200))
                self.image_refs.append(ctk_img)  # Giữ tham chiếu
                img_label.configure(image=ctk_img, text="")
            except Exception as e:
                img_label.configure(text="❌ Lỗi File Ảnh")

        # 2. Tên & Giá
        name = str(product.get("name", "N/A")).upper()
        ctk.CTkLabel(card, text=name, font=("Segoe UI", 15, "bold"),
                     text_color="#1e293b", wraplength=180).pack(pady=2)

        # Xử lý giá tiền
        try:
            price_val = float(product.get("price", 0))
            price_str = f"{price_val:,.0f} VNĐ"
        except:
            price_str = "0 VNĐ"

        ctk.CTkLabel(card, text=price_str, font=("Segoe UI", 17, "bold"),
                     text_color="#ef4444").pack(pady=2)

        # 3. Mô tả ngắn
        desc = product.get("description") or "Chưa có mô tả."
        short_desc = (desc[:40] + '...') if len(desc) > 40 else desc
        ctk.CTkLabel(card, text=short_desc, font=("Segoe UI", 11), text_color="#64748b",
                     wraplength=180, height=40).pack(pady=5, padx=10)

        # 4. Nút bấm (Kết nối với Controller)
        btn_frame = ctk.CTkFrame(card, fg_color="transparent")
        btn_frame.pack(fill="x", pady=(5, 15))

        # Nút Sửa
        ctk.CTkButton(btn_frame, text="Sửa", width=75, height=32, fg_color="#f59e0b",
                      hover_color="#d97706", font=("Segoe UI", 12, "bold"),
                      command=lambda p=product: self.controller.open_edit_popup(p)).pack(side="left", padx=(15, 5))

        # Nút Xóa (Đã sửa tên hàm cho khớp với MainController)
        ctk.CTkButton(btn_frame, text="Xóa", width=75, height=32, fg_color="#ef4444",
                      hover_color="#dc2626", font=("Segoe UI", 12, "bold"),
                      command=lambda pid=product.get('id'): self.controller.delete_product_callback(pid)).pack(
            side="right", padx=(5, 15))