import customtkinter as ctk
from tkinter import ttk, messagebox
from models.product_model import ProductModel
import mysql.connector


class InventoryPage(ctk.CTkFrame):

    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="#F1F5F9")

        self.controller = controller
        self.product_model = ProductModel()

        # =========================
        # HEADER
        # =========================
        self.header_container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.header_container.pack(
            fill="x",
            padx=40,
            pady=(30, 10)
        )

        ctk.CTkLabel(
            self.header_container,
            text="Quản lý kho hàng",
            font=("Segoe UI", 32, "bold"),
            text_color="#0F172A"
        ).pack(side="left")

        # =========================
        # THỐNG KÊ
        # =========================
        self.stats_container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        self.stats_container.pack(
            fill="x",
            padx=40,
            pady=10
        )

        self.card_total, self.lbl_total_items = self.create_stat_card(
            self.stats_container,
            "TỔNG MẶT HÀNG",
            "0",
            "#3B82F6"
        )

        self.card_total.pack(side="left", padx=(0, 25))

        self.card_warning, self.lbl_low_stock = self.create_stat_card(
            self.stats_container,
            "SẮP HẾT HÀNG",
            "0",
            "#F59E0B"
        )

        self.card_warning.pack(side="left")

        # =========================
        # TOOL BAR
        # =========================
        self.tool_bar = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.tool_bar.pack(
            fill="x",
            padx=40,
            pady=10
        )

        self.search_entry = ctk.CTkEntry(
            self.tool_bar,
            placeholder_text="Tìm kiếm mã, tên, màu, size...",
            width=420,
            height=45,
            corner_radius=10,
            font=("Segoe UI", 13)
        )

        self.search_entry.pack(side="left")

        self.search_entry.bind(
            "<KeyRelease>",
            self.search_product
        )

        # NÚT NHẬP KHO
        self.btn_import = ctk.CTkButton(
            self.tool_bar,
            text="+ Nhập kho",
            fg_color="#10B981",
            hover_color="#059669",
            height=45,
            width=140,
            font=("Segoe UI", 13, "bold"),
            command=self.import_selected_product
        )

        self.btn_import.pack(side="right", padx=(10, 0))

        # NÚT XUẤT KHO
        self.btn_export = ctk.CTkButton(
            self.tool_bar,
            text="Xuất kho",
            fg_color="#EF4444",
            hover_color="#DC2626",
            height=45,
            width=140,
            font=("Segoe UI", 13, "bold"),
            command=self.export_selected_product
        )

        self.btn_export.pack(side="right")

        # =========================
        # TABLE
        # =========================
        self.table_bg = ctk.CTkFrame(
            self,
            fg_color="#FFFFFF",
            corner_radius=20
        )

        self.table_bg.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=20
        )

        self.setup_table_style()

        cols = (
            "id",
            "name",
            "category",
            "price",
            "stock",
            "size",
            "color",
            "description",
            "status"
        )

        self.tree = ttk.Treeview(
            self.table_bg,
            columns=cols,
            show="headings"
        )

        titles = {
            "id": "MÃ SP",
            "name": "TÊN SẢN PHẨM",
            "category": "DANH MỤC",
            "price": "GIÁ NHẬP",
            "stock": "TỒN KHO",
            "size": "SIZE",
            "color": "MÀU",
            "description": "MÔ TẢ",
            "status": "CẬP NHẬT"
        }

        for col in cols:
            self.tree.heading(col, text=titles[col])

        self.tree.column("id", width=80, anchor="center")
        self.tree.column("name", width=240)
        self.tree.column("category", width=120, anchor="center")
        self.tree.column("price", width=120, anchor="center")
        self.tree.column("stock", width=90, anchor="center")
        self.tree.column("size", width=80, anchor="center")
        self.tree.column("color", width=100, anchor="center")
        self.tree.column("description", width=240)
        self.tree.column("status", width=150, anchor="center")

        scrollbar = ttk.Scrollbar(
            self.table_bg,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        scrollbar.pack(side="right", fill="y")

    # =========================
    # THẺ THỐNG KÊ
    # =========================
    def create_stat_card(self, parent, title, value, color):

        card = ctk.CTkFrame(
            parent,
            fg_color="#FFFFFF",
            width=280,
            height=100,
            corner_radius=15
        )

        card.pack_propagate(False)

        ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 12, "bold"),
            text_color="#64748B"
        ).pack(
            pady=(15, 0),
            padx=20,
            anchor="w"
        )

        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Segoe UI", 30, "bold"),
            text_color=color
        )

        value_label.pack(
            padx=20,
            anchor="w"
        )

        return card, value_label

    # =========================
    # STYLE TABLE
    # =========================
    def setup_table_style(self):

        style = ttk.Style()

        style.theme_use("clam")

        style.configure(
            "Treeview",
            rowheight=45,
            font=("Segoe UI", 11),
            background="#FFFFFF",
            fieldbackground="#FFFFFF",
            borderwidth=0
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 12, "bold"),
            background="#F8FAFC",
            foreground="#64748B"
        )

        style.map(
            "Treeview",
            background=[('selected', '#DBEAFE')],
            foreground=[('selected', '#1D4ED8')]
        )

    # =========================
    # CẬP NHẬT THỐNG KÊ
    # =========================
    def update_inventory_stats(self, total, low_stock):

        self.lbl_total_items.configure(
            text=str(total)
        )

        self.lbl_low_stock.configure(
            text=str(low_stock)
        )

        if int(low_stock) > 0:
            self.lbl_low_stock.configure(
                text_color="#EF4444"
            )
        else:
            self.lbl_low_stock.configure(
                text_color="#10B981"
            )

    # =========================
    # CẬP NHẬT BẢNG
    # =========================
    def update_table(self, data):

        for item in self.tree.get_children():
            self.tree.delete(item)

        total_items = 0
        low_stock = 0

        for row in data:

            stock = int(row.get("quantity", 0))

            if stock <= 5:
                low_stock += 1

            total_items += 1

            try:
                price = float(row.get("price", 0))
                price_str = f"{price:,.0f} VNĐ".replace(",", ".")
            except:
                price_str = "0 VNĐ"

            # TRẠNG THÁI KHO
            if stock == 0:
                status = "Hết hàng"
            elif stock <= 5:
                status = "Sắp hết hàng"
            else:
                status = "Còn hàng"

            self.tree.insert(
                "",
                "end",
                values=(
                    f"#{row.get('id')}",
                    row.get("name", ""),
                    row.get("category", "Khác"),
                    price_str,
                    stock,
                    row.get("size", "---"),
                    row.get("color", "---"),
                    row.get("description", "---"),
                    status
                )
            )

        self.update_inventory_stats(
            total_items,
            low_stock
        )

    # =========================
    # TÌM KIẾM
    # =========================
    def search_product(self, event=None):

        keyword = self.search_entry.get().lower().strip()

        for item in self.tree.get_children():

            values = self.tree.item(item)["values"]

            text = " ".join(
                [str(v).lower() for v in values]
            )

            if keyword in text:
                self.tree.reattach(item, '', 'end')
            else:
                self.tree.detach(item)

    # =========================
    # XUẤT KHO
    # =========================
    def export_selected_product(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "Thông báo",
                "Vui lòng chọn sản phẩm"
            )

            return

        item = selected[0]

        values = self.tree.item(item)["values"]

        stock = int(values[4])

        if stock <= 0:

            messagebox.showwarning(
                "Thông báo",
                "Sản phẩm đã hết hàng"
            )

            return

        stock -= 1

        values = list(values)

        values[4] = stock

        self.tree.item(item, values=values)

        messagebox.showinfo(
            "Thành công",
            "Xuất kho thành công"
        )

    # =========================
    def import_selected_product(self):

        selected = self.tree.selection()

        if not selected:

            messagebox.showwarning(
                "Thông báo",
                "Vui lòng chọn sản phẩm"
            )

            return

        item = selected[0]

        values = self.tree.item(item)["values"]

        product_id = str(values[0]).replace("#", "")

        dialog = ctk.CTkInputDialog(
            text="Nhập số lượng cần thêm:",
            title="Nhập kho"
        )

        quantity = dialog.get_input()

        if quantity is None:
            return

        try:

            quantity = int(quantity)

            if quantity <= 0:

                messagebox.showwarning(
                    "Thông báo",
                    "Số lượng phải lớn hơn 0"
                )

                return

            success = self.product_model.import_stock(
                product_id,
                quantity
            )

            print("SUCCESS:", success)

            if success:

                # LOAD LẠI DATABASE
                data = self.product_model.get_all_products()

                self.update_table(data)

                messagebox.showinfo(
                    "Thành công",
                    f"Đã nhập thêm {quantity} sản phẩm"
                )

            else:

                messagebox.showerror(
                    "Lỗi",
                    "Không cập nhật được database"
                )

        except Exception as e:

            print(e)

            messagebox.showerror(
                "Lỗi",
                str(e)
            )