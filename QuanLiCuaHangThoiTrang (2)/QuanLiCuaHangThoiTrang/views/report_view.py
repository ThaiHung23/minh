import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd
from tkinter import filedialog, messagebox
import customtkinter as ctk
from tkinter import ttk
from models.database import ProductModel

class ReportPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="#F8FAFC")
        self.controller = controller
        self.product_model = ProductModel()
        self.canvas = None  # Lưu trữ canvas để có thể xóa/vẽ lại biểu đồ

        # --- 1. HEADER ---
        self.header = ctk.CTkFrame(self, fg_color="white", height=70, corner_radius=0)
        self.header.pack(fill="x", side="top")

        ctk.CTkLabel(self.header, text="📈 PHÂN TÍCH KINH DOANH",
                     font=("Segoe UI", 24, "bold"), text_color="#1E293B").pack(side="left", padx=30)

        # Nút Xuất báo cáo Excel
        self.btn_export = ctk.CTkButton(self.header, text="Xuất Báo Cáo Excel",
                                        fg_color="#10B981", hover_color="#059669",
                                        font=("Segoe UI", 13, "bold"), width=150, height=40,
                                        command=self.export_to_excel)
        self.btn_export.pack(side="right", padx=30)

        self.btn_month_chart = ctk.CTkButton(
            self.header,
            text="📅 Doanh thu tháng",
            width=170,
            height=40,
            fg_color="#3B82F6",
            hover_color="#2563EB",
            command=self.show_month_chart
        )

        self.btn_month_chart.pack(side="right", padx=10)

        self.btn_year_chart = ctk.CTkButton(
            self.header,
            text="📈 Doanh thu năm",
            width=170,
            height=40,
            fg_color="#8B5CF6",
            hover_color="#7C3AED",
            command=self.show_year_chart
        )

        self.btn_year_chart.pack(side="right", padx=10)

        self.btn_customer_rank = ctk.CTkButton(
            self.header,
            text="🏆 Xếp hạng khách",
            width=170,
            height=40,
            corner_radius=10,
            font=("Segoe UI", 14, "bold"),
            fg_color="#F59E0B",
            hover_color="#D97706",
            command=self.show_customer_ranking
        )

        self.btn_customer_rank.pack(side="right", padx=10)

        # --- 2. VÙNG NỘI DUNG CUỘN ---
        self.scroll_container = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll_container.pack(fill="both", expand=True, padx=20, pady=20)

        # --- 3. THẺ CHỈ SỐ (KPI CARDS) ---
        self.kpi_container = ctk.CTkFrame(self.scroll_container, fg_color="transparent")
        self.kpi_container.pack(fill="x", pady=(0, 20))
        self.kpi_container.grid_columnconfigure((0, 1, 2), weight=1)

        # Labels hiển thị thông số
        self.kpi_revenue = self.create_kpi_card(0, "TỔNG DOANH THU", "0 ₫", "#3B82F6")
        self.kpi_orders = self.create_kpi_card(1, "ĐƠN HÀNG ĐÃ BÁN", "0", "#10B981")
        self.kpi_items = self.create_kpi_card(2, "SẢN PHẨM ĐÃ XUẤT", "0", "#F59E0B")

        # --- 4. KHU VỰC BIỂU ĐỒ ---
        self.chart_frame = ctk.CTkFrame(self.scroll_container, fg_color="white", corner_radius=20,
                                        border_width=1, border_color="#E2E8F0")
        self.chart_frame.pack(fill="x", padx=5, pady=10)

        ctk.CTkLabel(self.chart_frame, text="Biểu đồ tăng trưởng doanh thu 7 ngày qua",
                     font=("Segoe UI", 16, "bold"), text_color="#1E293B").pack(pady=(20, 0))

        # Khởi tạo biểu đồ trống ban đầu
        self.init_chart()

        # =====================================

        self.top_customer_frame = ctk.CTkFrame(
            self.scroll_container,
            fg_color="white",
            corner_radius=15
        )

        self.top_customer_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        ctk.CTkLabel(
            self.top_customer_frame,
            text="🏆 TOP KHÁCH HÀNG",
            font=("Arial", 20, "bold")
        ).pack(anchor="w", padx=20, pady=15)


        # TABLE
        columns = (
            "rank",
            "name",
            "phone",
            "orders",
            "spent",
            "member"
        )

        self.customer_tree = ttk.Treeview(
            self.top_customer_frame,
            columns=columns,
            show="headings",
            height=8
        )

        # HEADING
        self.customer_tree.heading("rank", text="Hạng")
        self.customer_tree.heading("name", text="Khách hàng")
        self.customer_tree.heading("phone", text="SĐT")
        self.customer_tree.heading("orders", text="Số đơn")
        self.customer_tree.heading("spent", text="Tổng chi")
        self.customer_tree.heading("member", text="Thành viên")

        # WIDTH
        self.customer_tree.column("rank", width=70)
        self.customer_tree.column("name", width=220)
        self.customer_tree.column("phone", width=120)
        self.customer_tree.column("orders", width=100)
        self.customer_tree.column("spent", width=150)
        self.customer_tree.column("member", width=120)

        self.customer_tree.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )


        # DOUBLE CLICK XEM LỊCH SỬ
        self.customer_tree.bind(
            "<Double-1>",
            self.show_customer_history
        )

    def create_kpi_card(self, col, title, value, color):
        """Tạo thẻ hiển thị thông số KPI"""
        card = ctk.CTkFrame(self.kpi_container, fg_color="white", corner_radius=15,
                            border_width=1, border_color="#E2E8F0", height=120)
        card.grid(row=0, column=col, padx=10, sticky="nsew")
        card.grid_propagate(False)

        ctk.CTkLabel(card, text=title, font=("Segoe UI", 12, "bold"),
                     text_color="#64748B").pack(pady=(15, 0))

        val_label = ctk.CTkLabel(card, text=value, font=("Segoe UI", 26, "bold"),
                                 text_color=color)
        val_label.pack(pady=(5, 10))
        return val_label

    def init_chart(self, days=None, revenue=None):
        """Vẽ biểu đồ đường dựa trên dữ liệu thực tế"""
        if days is None or revenue is None:
            # Dữ liệu giả lập khi mới mở app
            days = ["...", "...", "...", "...", "...", "...", "..."]
            revenue = [0, 0, 0, 0, 0, 0, 0]

        # Xóa biểu đồ cũ để vẽ lại
        if self.canvas:
            self.canvas.get_tk_widget().destroy()

        # Tạo figure với kích thước phù hợp
        fig, ax = plt.subplots(figsize=(10, 4), dpi=100)
        fig.patch.set_facecolor('#ffffff')

        # Vẽ vùng phủ màu (Area) và đường kẻ (Line)
        ax.fill_between(days, revenue, color='#3B82F6', alpha=0.1)
        ax.plot(days, revenue, marker='o', color='#3B82F6', linewidth=3, markersize=8,
                markerfacecolor='white', markeredgewidth=2)

        ax.set_facecolor('#ffffff')
        ax.tick_params(axis='both', which='major', labelsize=9, colors='#64748B')

        # Định dạng hiển thị tiền trên trục Y (ví dụ: 1.5M, 500k)
        def format_currency(x, p):
            if x >= 1_000_000:
                return f'{x / 1_000_000:.1f}M'
            elif x >= 1_000:
                return f'{int(x / 1000)}k'
            return f'{int(x)}'

        ax.yaxis.set_major_formatter(plt.FuncFormatter(format_currency))

        # Tối giản hóa khung biểu đồ
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_color('#E2E8F0')
        ax.spines['bottom'].set_color('#E2E8F0')
        ax.grid(axis='y', linestyle='--', alpha=0.3)

        # Nhúng vào CustomTkinter
        self.canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=20)
        plt.close(fig)

    def export_to_excel(self):
        """Xuất danh sách đơn hàng từ database ra Excel"""
        try:
            data = self.controller.model.get_data_for_excel()

            if not data:
                messagebox.showwarning("Thông báo", "Không có dữ liệu đơn hàng để xuất!")
                return

            df = pd.DataFrame(data)

            # Việt hóa tiêu đề cột
            column_map = {
                'fullname': 'Họ và Tên',
                'phone': 'Số Điện Thoại',
                'address': 'Địa Chỉ',
                'product_name': 'Tên Sản Phẩm',
                'product_price': 'Giá Tiền',
                'created_at': 'Ngày Đặt Hàng',
                'status': 'Trạng Thái'
            }
            df = df.rename(columns=column_map)

            file_path = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx")],
                title="Lưu báo cáo kinh doanh",
                initialfile="Bao_Cao_Minh_Tri_Store.xlsx"
            )

            if file_path:
                df.to_excel(file_path, index=False)
                messagebox.showinfo("Thành công", f"Đã lưu báo cáo tại:\n{file_path}")

        except Exception as e:
            messagebox.showerror("Lỗi", f"Lỗi khi xuất file: {e}")

    def update_report_data(self, stats):
        """Hàm này được gọi từ Controller để làm mới trang báo cáo"""
        # 1. Cập nhật các con số KPI
        revenue_val = stats.get('total_revenue', 0)
        self.kpi_revenue.configure(text=f"{revenue_val:,.0f} ₫")
        self.kpi_orders.configure(text=str(stats.get('total_orders', 0)))
        self.kpi_items.configure(text=str(stats.get('total_items_sold', 0)))
        

        # 2. Cập nhật biểu đồ nếu có dữ liệu ngày tháng thực tế
        if 'chart_days' in stats and 'chart_revenue' in stats:
            self.init_chart(stats['chart_days'], stats['chart_revenue'])

        self.load_top_customers()
        

    def load_top_customers(self):

        for item in self.customer_tree.get_children():
            self.customer_tree.delete(item)

        customers = self.product_model.get_top_customers()

        medals = ["🥇", "🥈", "🥉"]

        for index, customer in enumerate(customers):

            rank = medals[index] if index < 3 else f"TOP {index+1}"

            self.customer_tree.insert(
                "",
                "end",
                values=(
                    rank,
                    customer['fullname'],
                    customer['phone'],
                    customer['total_orders'],
                    f"{float(customer['total_spent']):,.0f} VNĐ",
                    customer['member_rank']
                )
            )

    def show_customer_history(self, event):

        selected = self.customer_tree.selection()

        if not selected:
            return

        item = self.customer_tree.item(selected[0])

        values = item['values']

        customer_name = values[1]

        customer_phone = values[2]

        history = self.product_model.get_customer_history_by_phone(
            customer_phone
        )

        top = ctk.CTkToplevel(self)

        top.title("Lịch sử mua hàng")

        top.geometry("950x500")

        ctk.CTkLabel(
            top,
            text=f"🛒 LỊCH SỬ MUA HÀNG - {customer_name}",
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        columns = (
            "order_id",
            "product",
            "quantity",
            "price",
            "total",
            "date"
        )

        tree = ttk.Treeview(
            top,
            columns=columns,
            show="headings"
        )

        tree.heading("order_id", text="Mã ĐH")
        tree.heading("product", text="Sản phẩm")
        tree.heading("quantity", text="SL")
        tree.heading("price", text="Đơn giá")
        tree.heading("total", text="Tổng")
        tree.heading("date", text="Ngày mua")

        tree.column("order_id", width=80)
        tree.column("product", width=220)
        tree.column("quantity", width=80)
        tree.column("price", width=120)
        tree.column("total", width=140)
        tree.column("date", width=180)

        tree.pack(fill="both", expand=True, padx=20, pady=20)

        if not history:

            tree.insert(
                "",
                "end",
                values=(
                    "",
                    "Khách hàng chưa có lịch sử mua",
                    "",
                    "",
                    "",
                    ""
                )
            )

            return

        for row in history:

            tree.insert(
                "",
                "end",
                values=(
                    row['order_id'],
                    row['product_name'],
                    row['quantity'],
                    f"{row['price']:,.0f} VNĐ",
                    f"{row['total_price']:,.0f} VNĐ",
                    row['created_at']
                )
            )

    def show_customer_ranking(self):

        data = self.product_model.get_customer_ranking()

        window = ctk.CTkToplevel(self)

        window.title("Xếp hạng khách hàng")

        window.geometry("900x550")

        title = ctk.CTkLabel(
            window,
            text="🏆 Xếp hạng khách hàng",
            font=("Segoe UI", 26, "bold")
        )

        title.pack(pady=20)

        cols = (
            "rank",
            "name",
            "phone",
            "orders",
            "spent"
        )

        tree = ttk.Treeview(
            window,
            columns=cols,
            show="headings",
            height=20
        )

        tree.heading("rank", text="HẠNG")
        tree.heading("name", text="KHÁCH HÀNG")
        tree.heading("phone", text="SỐ ĐIỆN THOẠI")
        tree.heading("orders", text="TỔNG ĐƠN")
        tree.heading("spent", text="TỔNG CHI TIÊU")

        tree.column("rank", width=100, anchor="center")
        tree.column("name", width=220)
        tree.column("phone", width=150)
        tree.column("orders", width=120, anchor="center")
        tree.column("spent", width=220)

        tree.pack(fill="both", expand=True, padx=20, pady=20)

        medals = ["🥇", "🥈", "🥉"]

        for index, item in enumerate(data):

            rank = medals[index] if index < 3 else f"TOP {index+1}"

            spent = item['total_spent'] or 0

            tree.insert(
                "",
                "end",
                values=(
                    rank,
                    item['fullname'],
                    item['phone'],
                    item['total_orders'],
                    f"{spent:,.0f} VNĐ"
                )
            )

    def show_month_chart(self):

        data = self.product_model.get_revenue_by_month()

        if not data:
            return

        months = []
        revenues = []

        for item in data:

            months.append(f"{item['month']}/{item['year']}")
            revenues.append(float(item['revenue']))

        self.draw_chart(
            months,
            revenues,
            "DOANH THU THEO THÁNG"
        )

    def show_year_chart(self):

        data = self.product_model.get_revenue_by_year()

        if not data:
            return

        years = []
        revenues = []

        for item in data:

            years.append(str(item['year']))
            revenues.append(float(item['revenue']))

        self.draw_chart(
            years,
            revenues,
            "DOANH THU THEO NĂM"
        )

    def draw_chart(self, labels, values, title):

        if self.canvas:
            self.canvas.get_tk_widget().destroy()

        fig, ax = plt.subplots(figsize=(10, 4), dpi=100)

        ax.plot(
            labels,
            values,
            marker='o',
            linewidth=3
        )

        ax.fill_between(labels, values, alpha=0.2)

        ax.set_title(title)

        ax.grid(True)

        self.canvas = FigureCanvasTkAgg(
            fig,
            master=self.chart_frame
        )

        self.canvas.draw()

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        plt.close(fig)