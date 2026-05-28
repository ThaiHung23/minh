import customtkinter as ctk
from tkinter import messagebox
import math
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class DashboardPage(ctk.CTkFrame):

    def __init__(self, parent=None, controller=None):
        super().__init__(parent, fg_color="#f3f6fb")

        self.controller = controller

        self.bg = "#f3f6fb"
        self.card = "#ffffff"
        self.text = "#1f2937"
        self.muted = "#6b7280"

        self.stat_labels = {}

        self.chart_days = []
        self.chart_revenue = []

        self.product_chart_data = []

        self.max_day_label = None
        self.total_chart_label = None
        self.avg_chart_label = None
        self.risk_label = None

        self.product_pie_canvas = None
        self.product_list_frame = None

        self.render()

    # =========================================================
    # RENDER
    # =========================================================

    def render(self):

        main = ctk.CTkFrame(
            self,
            fg_color=self.bg
        )

        main.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=18
        )

        # ================= HEADER =================

        header = ctk.CTkFrame(
            main,
            fg_color=self.bg
        )

        header.pack(
            fill="x",
            pady=(0, 16)
        )

        ctk.CTkLabel(
            header,
            text="Dashboard",
            font=("Segoe UI", 28, "bold"),
            text_color=self.text
        ).pack(side="left")

        ctk.CTkLabel(
            header,
            text="Minh Trí Store",
            font=("Segoe UI", 14, "bold"),
            text_color=self.muted
        ).pack(side="right")

        # ================= KPI =================

        stats = ctk.CTkFrame(
            main,
            fg_color=self.bg
        )

        stats.pack(
            fill="x",
            pady=(0, 18)
        )

        self.create_color_card(
            stats,
            0,
            "Doanh thu",
            "0 VNĐ",
            "#ff8a65",
            "total_revenue",
            "Tổng tiền bán hàng"
        )

        self.create_color_card(
            stats,
            1,
            "Đơn hàng",
            "0",
            "#00c982",
            "total_orders",
            "Hóa đơn đã tạo"
        )

        self.create_color_card(
            stats,
            2,
            "Khách hàng",
            "0",
            "#ff5c7a",
            "total_customers",
            "Khách đã mua"
        )

        self.create_color_card(
            stats,
            3,
            "Sắp hết hàng",
            "0",
            "#00bcd4",
            "low_stock_count",
            "Sản phẩm tồn thấp"
        )

        for i in range(4):
            stats.grid_columnconfigure(i, weight=1)

        # ================= BODY =================

        body = ctk.CTkFrame(
            main,
            fg_color=self.bg
        )

        body.pack(
            fill="both",
            expand=True
        )

        # ================= LEFT =================

        left = ctk.CTkFrame(
            body,
            fg_color=self.bg
        )

        left.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 12)
        )

        # ================= RIGHT =================

        right = ctk.CTkFrame(
            body,
            fg_color=self.bg,
            width=320
        )

        right.pack(
            side="right",
            fill="y"
        )

        right.pack_propagate(False)

        # =====================================================
        # CHART CARD
        # =====================================================

        chart_card = ctk.CTkFrame(
            left,
            fg_color=self.card,
            corner_radius=16
        )

        chart_card.pack(
            fill="both",
            expand=True
        )

        top_chart = ctk.CTkFrame(
            chart_card,
            fg_color=self.card
        )

        top_chart.pack(
            fill="x",
            padx=20,
            pady=(20, 8)
        )

        ctk.CTkLabel(
            top_chart,
            text="Doanh thu",
            font=("Segoe UI", 22, "bold"),
            text_color=self.text
        ).pack(side="left")

        # ================= COMBOBOX =================

        self.chart_type = ctk.StringVar(value="7 Ngày")

        chart_select = ctk.CTkComboBox(
            top_chart,
            values=["7 Ngày", "Tháng", "Năm"],
            variable=self.chart_type,
            width=140,
            command=lambda x: self.show_revenue_chart()
        )

        chart_select.pack(
            side="right",
            padx=10
        )

        # ================= BUTTON =================

        ctk.CTkButton(
            top_chart,
            text="Làm mới",
            width=110,
            height=38,
            corner_radius=10,
            fg_color="#2563eb",
            hover_color="#1d4ed8",
            command=self.refresh_dashboard
        ).pack(side="right")

        # ================= MÔ TẢ =================

        ctk.CTkLabel(
            chart_card,
            text="Biểu đồ doanh thu bán hàng.",
            font=("Segoe UI", 13),
            text_color=self.muted
        ).pack(
            anchor="w",
            padx=20,
            pady=(0, 10)
        )

        # ================= SUMMARY =================

        summary = ctk.CTkFrame(
            chart_card,
            fg_color="#f8fafc",
            corner_radius=12
        )

        summary.pack(
            fill="x",
            padx=20,
            pady=(0, 14)
        )

        self.total_chart_label = self.create_summary_item(
            summary,
            "Tổng doanh thu",
            "0 VNĐ",
            0
        )

        self.avg_chart_label = self.create_summary_item(
            summary,
            "Trung bình",
            "0 VNĐ",
            1
        )

        self.max_day_label = self.create_summary_item(
            summary,
            "Cao nhất",
            "---",
            2
        )

        for i in range(3):
            summary.grid_columnconfigure(i, weight=1)

        # ================= CHART AREA =================

        self.chart_frame = ctk.CTkFrame(
            chart_card,
            fg_color="#ffffff"
        )

        self.chart_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        # =====================================================
        # KHO
        # =====================================================

        risk = ctk.CTkFrame(
            right,
            fg_color=self.card,
            corner_radius=16
        )

        risk.pack(
            fill="x",
            pady=(0, 14)
        )

        ctk.CTkLabel(
            risk,
            text="Cảnh báo kho",
            font=("Segoe UI", 18, "bold"),
            text_color=self.text
        ).pack(
            pady=(20, 5)
        )

        self.risk_label = ctk.CTkLabel(
            risk,
            text="0",
            font=("Segoe UI", 42, "bold"),
            text_color="#ff8a65"
        )

        self.risk_label.pack(
            pady=(5, 0)
        )

        ctk.CTkLabel(
            risk,
            text="Sản phẩm sắp hết hàng",
            font=("Segoe UI", 13),
            text_color=self.muted
        ).pack(
            pady=(0, 20)
        )

        # =====================================================
        # TOP PRODUCT
        # =====================================================

        product_card = ctk.CTkFrame(
            right,
            fg_color=self.card,
            corner_radius=16
        )

        product_card.pack(
            fill="both",
            expand=True
        )

        ctk.CTkLabel(
            product_card,
            text="Top sản phẩm bán chạy",
            font=("Segoe UI", 18, "bold"),
            text_color=self.text
        ).pack(
            anchor="w",
            padx=18,
            pady=(18, 6)
        )

        self.product_pie_canvas = ctk.CTkCanvas(
            product_card,
            width=250,
            height=250,
            bg="#ffffff",
            highlightthickness=0
        )

        self.product_pie_canvas.pack(
            pady=(0, 8)
        )

        self.product_list_frame = ctk.CTkFrame(
            product_card,
            fg_color=self.card
        )

        self.product_list_frame.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=(0, 12)
        )

        self.show_revenue_chart()

    # =========================================================
    # CARD
    # =========================================================

    def create_color_card(
        self,
        parent,
        col,
        title,
        value,
        color,
        key,
        note
    ):

        card = ctk.CTkFrame(
            parent,
            fg_color=color,
            corner_radius=8
        )

        card.grid(
            row=0,
            column=col,
            padx=8,
            sticky="nsew"
        )

        ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 14, "bold"),
            text_color="white"
        ).pack(
            anchor="w",
            padx=18,
            pady=(16, 0)
        )

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Segoe UI", 24, "bold"),
            text_color="white"
        )

        value_label.pack(
            anchor="w",
            padx=18,
            pady=(4, 0)
        )

        ctk.CTkLabel(
            card,
            text=note,
            font=("Segoe UI", 12),
            text_color="#f8fafc"
        ).pack(
            anchor="w",
            padx=18,
            pady=(5, 16)
        )

        self.stat_labels[key] = value_label

    # =========================================================
    # SUMMARY
    # =========================================================

    def create_summary_item(
        self,
        parent,
        title,
        value,
        col
    ):

        box = ctk.CTkFrame(
            parent,
            fg_color="#f8fafc"
        )

        box.grid(
            row=0,
            column=col,
            sticky="nsew",
            padx=8,
            pady=10
        )

        ctk.CTkLabel(
            box,
            text=title,
            font=("Segoe UI", 12, "bold"),
            text_color=self.muted
        ).pack(anchor="w")

        value_label = ctk.CTkLabel(
            box,
            text=value,
            font=("Segoe UI", 16, "bold"),
            text_color=self.text
        )

        value_label.pack(
            anchor="w",
            pady=(2, 0)
        )

        return value_label

    # =========================================================
    # CHART
    # =========================================================

    def show_revenue_chart(self):

        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        chart_type = self.chart_type.get()

        labels = []
        revenue = []

        # ================= 7 NGÀY =================

        if chart_type == "7 Ngày":

            try:
                data = self.controller.model.get_revenue_by_day()

                labels = data[0]
                revenue = data[1]

            except Exception:
                labels = ["T2", "T3", "T4"]
                revenue = [0, 0, 0]

            title = "Doanh thu 7 ngày gần nhất"

        # ================= THÁNG =================

        elif chart_type == "Tháng":

            try:
                monthly_data = self.controller.model.get_monthly_revenue()

                for item in monthly_data:

                    labels.append(f"T{item['month']}")
                    revenue.append(float(item['revenue']))

            except Exception:
                labels = []
                revenue = []

            title = "Doanh thu theo tháng"

        # ================= NĂM =================

        else:

            try:
                yearly_data = self.controller.model.get_yearly_revenue()

                for item in yearly_data:

                    labels.append(str(item['year']))
                    revenue.append(float(item['revenue']))

            except Exception:
                labels = []
                revenue = []

            title = "Doanh thu theo năm"

        # ================= MATPLOTLIB =================

        fig, ax = plt.subplots(figsize=(9, 4))

        bars = ax.bar(labels, revenue)

        ax.set_title(title)

        ax.set_ylabel("VNĐ")

        ax.grid(True, axis='y')

        # hiện số tiền trên cột

        for bar in bars:

            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"{int(height):,}",
                ha='center',
                va='bottom',
                fontsize=9
            )

        fig.tight_layout()

        canvas = FigureCanvasTkAgg(
            fig,
            master=self.chart_frame
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

        # ================= SUMMARY =================

        total = sum(revenue)

        avg = total / len(revenue) if revenue else 0

        max_text = "---"

        if revenue:

            max_value = max(revenue)

            max_index = revenue.index(max_value)

            max_text = f"{labels[max_index]}: {self.format_money(max_value)}"

        self.total_chart_label.configure(
            text=self.format_money(total)
        )

        self.avg_chart_label.configure(
            text=self.format_money(avg)
        )

        self.max_day_label.configure(
            text=max_text
        )

    # =========================================================
    # UPDATE DATA
    # =========================================================

    def update_dashboard_data(self, stats):

        total_revenue = stats.get("total_revenue", 0)
        total_orders = stats.get("total_orders", 0)
        total_customers = stats.get("total_customers", 0)
        low_stock_count = stats.get("low_stock_count", 0)

        self.stat_labels["total_revenue"].configure(
            text=self.format_money(total_revenue)
        )

        self.stat_labels["total_orders"].configure(
            text=str(total_orders)
        )

        self.stat_labels["total_customers"].configure(
            text=str(total_customers)
        )

        self.stat_labels["low_stock_count"].configure(
            text=str(low_stock_count)
        )

        if self.risk_label:
            self.risk_label.configure(
                text=str(low_stock_count)
            )

        self.show_revenue_chart()

    # =========================================================
    # REFRESH
    # =========================================================

    def refresh_dashboard(self):

        if self.controller and hasattr(
            self.controller,
            "refresh_dashboard_data"
        ):

            self.controller.refresh_dashboard_data()

    # =========================================================
    # FORMAT MONEY
    # =========================================================

    def format_money(self, value):

        try:
            return f"{int(float(value or 0)):,} VNĐ".replace(",", ".")
        except Exception:
            return "0 VNĐ"


DashboardView = DashboardPage
