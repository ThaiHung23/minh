import customtkinter as ctk


class LoginView(ctk.CTk):
    def __init__(self, on_login_success):
        super().__init__()
        self.on_login_success = on_login_success
        self.title("MINH TRÍ STORE - QUẢN TRỊ HỆ THỐNG")
        self.geometry("480x680")
        self.resizable(False, False)

        # Màu sắc chủ đạo (Deep Navy & Electric Blue)
        self.primary_blue = "#2563eb"
        self.bg_color = "#0f172a"  # Màu nền tối sang trọng
        self.configure(fg_color=self.bg_color)

        # Căn giữa màn hình
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (480 // 2)
        y = (self.winfo_screenheight() // 2) - (680 // 2)
        self.geometry(f"+{x}+{y}")

        # --- Decor trang trí (Tạo điểm nhấn nghệ thuật) ---
        self.circle_decor = ctk.CTkFrame(self, width=300, height=300, corner_radius=150, fg_color="#1e293b")
        self.circle_decor.place(x=-100, y=-100)

        # --- Login Card (Lớp kính trắng nổi bật trên nền tối) ---
        self.card = ctk.CTkFrame(self, fg_color="#ffffff", corner_radius=30)
        self.card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.85, relheight=0.8)

        # Header
        self.logo_lbl = ctk.CTkLabel(self.card, text="M T", font=("Arial Black", 40),
                                     text_color=self.primary_blue)
        self.logo_lbl.pack(pady=(40, 5))

        ctk.CTkLabel(self.card, text="MINH TRÍ STORE", font=("Segoe UI", 24, "bold"),
                     text_color="#1e293b").pack()
        ctk.CTkLabel(self.card, text="Hệ thống quản lý thời trang cao cấp",
                     font=("Segoe UI", 12), text_color="#64748b").pack(pady=(0, 40))

        # Nhập liệu (Thiết kế lại Entry mượt hơn)
        input_width = 320
        self.user_entry = ctk.CTkEntry(self.card, placeholder_text="Tên đăng nhập",
                                       width=input_width, height=50, corner_radius=15,
                                       fg_color="#f8fafc", border_color="#e2e8f0")
        self.user_entry.pack(pady=12)

        self.pass_entry = ctk.CTkEntry(self.card, placeholder_text="Mật khẩu", show="*",
                                       width=input_width, height=50, corner_radius=15,
                                       fg_color="#f8fafc", border_color="#e2e8f0")
        self.pass_entry.pack(pady=12)

        # Nút Đăng nhập Gradient-like
        self.btn_login = ctk.CTkButton(self.card, text="ĐĂNG NHẬP HỆ THỐNG",
                                       width=input_width, height=55, corner_radius=15,
                                       font=("Segoe UI", 14, "bold"),
                                       fg_color=self.primary_blue, hover_color="#1d4ed8",
                                       command=self.on_login_success)
        self.btn_login.pack(pady=(40, 20))

        # Footer
        ctk.CTkLabel(self.card, text="Hotline hỗ trợ: 1900 6789",
                     font=("Segoe UI", 11), text_color="#94a3b8").pack(side="bottom", pady=20)