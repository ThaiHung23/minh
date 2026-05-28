import customtkinter as ctk
from tkinter import messagebox, filedialog
from PIL import Image
import os
import shutil


class ProductEntryWindow(ctk.CTkToplevel):
    def __init__(self, parent, callback, edit_mode=False, data=None):
        super().__init__(parent)
        self.callback = callback
        self.edit_mode = edit_mode
        self.product_data = data
        # Lấy đường dẫn ảnh cũ nếu là chế độ sửa
        self.image_path = data.get('image_path', '') if (edit_mode and data) else ""

        self.title("QUẢN LÝ THÔNG TIN SẢN PHẨM" if not edit_mode else "CẬP NHẬT SẢN PHẨM")
        self.geometry("850x600")
        self.configure(fg_color="#f8fafc")

        # Căn giữa màn hình và khóa tương tác cửa sổ chính
        self.attributes("-topmost", True)
        self.grab_set()

        # --- BỐ CỤC CHÍNH (2 CỘT) ---
        self.grid_columnconfigure(0, weight=1)  # Cột trái: Ảnh
        self.grid_columnconfigure(1, weight=1)  # Cột phải: Thông tin
        self.grid_rowconfigure(0, weight=1)

        # --- CỘT TRÁI: KHU VỰC ẢNH ---
        self.left_frame = ctk.CTkFrame(self, fg_color="white", corner_radius=15)
        self.left_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")

        ctk.CTkLabel(self.left_frame, text="HÌNH ẢNH SẢN PHẨM", font=("Segoe UI", 14, "bold"),
                     text_color="#1e293b").pack(pady=15)

        # Khung hiển thị ảnh xem trước
        self.preview_label = ctk.CTkLabel(self.left_frame, text="Chưa có ảnh", width=280, height=280,
                                          fg_color="#f1f5f9", corner_radius=10)
        self.preview_label.pack(pady=10, padx=20)

        self.btn_img = ctk.CTkButton(self.left_frame, text="CHỌN ẢNH TỪ MÁY TÍNH", fg_color="#3b82f6",
                                     hover_color="#2563eb", font=("Segoe UI", 12, "bold"),
                                     command=self.choose_image, height=45)
        self.btn_img.pack(pady=20)

        # Nếu đã có đường dẫn ảnh thì hiển thị ngay
        if self.image_path:
            self.update_preview()

        # --- CỘT PHẢI: KHU VỰC NHẬP LIỆU ---
        self.right_frame = ctk.CTkFrame(self, fg_color="white", corner_radius=15)
        self.right_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        ctk.CTkLabel(self.right_frame, text="THÔNG TIN CHI TIẾT", font=("Segoe UI", 14, "bold"),
                     text_color="#1e293b").pack(pady=15)

        # Các trường nhập liệu
        self.name_ent = self.create_input(self.right_frame, "Tên sản phẩm:", "Nhập tên sản phẩm...")
        self.price_ent = self.create_input(self.right_frame, "Giá bán (VNĐ):", "Ví dụ: 500000")
        self.qty_ent = self.create_input(self.right_frame, "Số lượng tồn:", "Ví dụ: 100")

        # Trường mô tả
        ctk.CTkLabel(self.right_frame, text="Mô tả sản phẩm:", font=("Segoe UI", 12, "bold"),
                     text_color="#64748b").pack(anchor="w", padx=35)
        self.desc_txt = ctk.CTkTextbox(self.right_frame, width=320, height=100, border_width=1, corner_radius=10,
                                       border_color="#e2e8f0")
        self.desc_txt.pack(pady=(5, 15), padx=30)

        # Nút Lưu
        btn_text = "CẬP NHẬT THAY ĐỔI" if edit_mode else "THÊM SẢN PHẨM"
        btn_color = "#f59e0b" if edit_mode else "#10b981"

        self.btn_save = ctk.CTkButton(self.right_frame, text=btn_text, fg_color=btn_color,
                                      font=("Segoe UI", 14, "bold"), height=50, command=self._on_save_click)
        self.btn_save.pack(fill="x", padx=35, pady=10)

        # Điền dữ liệu nếu là chế độ Sửa
        if edit_mode and data:
            self.name_ent.insert(0, str(data.get('name', '')))
            self.price_ent.insert(0, str(data.get('price', '')))
            self.qty_ent.insert(0, str(data.get('quantity', '0')))
            self.desc_txt.insert("0.0", str(data.get('description', '')))

    def create_input(self, parent, label_text, placeholder):
        ctk.CTkLabel(parent, text=label_text, font=("Segoe UI", 12, "bold"), text_color="#64748b").pack(anchor="w",
                                                                                                        padx=35)
        entry = ctk.CTkEntry(parent, placeholder_text=placeholder, width=320, height=40, corner_radius=10,
                             border_color="#e2e8f0")
        entry.pack(pady=(5, 12), padx=30)
        return entry

    def choose_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image files", "*.png *.jpg *.jpeg")])
        if file_path:
            # Tạo thư mục images nếu chưa có để lưu trữ cục bộ
            folder = "images"
            if not os.path.exists(folder):
                os.makedirs(folder)

            # Copy ảnh vào thư mục dự án để tránh mất đường dẫn
            filename = os.path.basename(file_path)
            new_path = os.path.join(folder, filename)
            try:
                shutil.copy(file_path, new_path)
                self.image_path = new_path
                self.update_preview()
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể lưu ảnh: {e}")

    def update_preview(self):
        """Hiển thị ảnh xem trước sắc nét bằng CTkImage"""
        if os.path.exists(self.image_path):
            try:
                img = Image.open(self.image_path)
                # Sử dụng CTkImage để tương thích tốt với DPI màn hình
                ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=(280, 280))
                self.preview_label.configure(image=ctk_img, text="")
                self.preview_label.image = ctk_img  # Giữ tham chiếu
            except Exception as e:
                self.preview_label.configure(text="Lỗi định dạng ảnh")

    def _on_save_click(self):
        """Xử lý thu thập dữ liệu và gọi callback về Controller"""
        name = self.name_ent.get().strip()
        price = self.price_ent.get().strip()
        qty = self.qty_ent.get().strip()
        desc = self.desc_txt.get("0.0", "end").strip()
        img = self.image_path

        # Kiểm tra tính hợp lệ
        if not name or not price:
            messagebox.showwarning("Thông báo", "Vui lòng nhập Tên và Giá sản phẩm!")
            return

        if not img:
            messagebox.showwarning("Thông báo", "Vui lòng chọn hình ảnh cho sản phẩm!")
            return

        try:
            # Chuyển đổi kiểu dữ liệu để gửi về Database
            data_dict = {
                "name": name,
                "price": float(price),
                "quantity": int(qty) if qty else 0,
                "description": desc,
                "image_path": img,
                "category": self.product_data.get('category', 'Khác') if self.product_data else 'Khác'
            }

            # QUAN TRỌNG: Phân biệt cách gọi callback giữa Thêm và Sửa
            if self.edit_mode:
                # Gọi update_product_callback(p_id, data)
                self.callback(self.product_data['id'], data_dict)
            else:
                # Gọi add_product_callback(data)
                self.callback(data_dict)

            self.destroy()
        except ValueError:
            messagebox.showerror("Lỗi dữ liệu", "Giá và Số lượng phải là con số!")