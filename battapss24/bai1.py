# Hệ thống quản lý hóa đơn Rikkei Coffee hoàn chỉnh (Chuẩn OOP)
class CoffeeOrder:
    # Thuộc tính của lớp (Class Attribute) - Áp dụng chung cho toàn bộ hệ thống
    _vat_rate = 0.10  # Mặc định thuế VAT là 10%

    def __init__(self, table_number):
        self.table_number = table_number
        # SỬA LỖI 1: Kích hoạt Name Mangling bằng cách thêm __ để bảo mật thuộc tính
        self.__total_amount = 0  

    # Dùng @property để cho phép đọc số dư hóa đơn một cách an toàn (Read-only)
    @property
    def total_amount(self):
        return self.__total_amount

    # Phương thức thêm tiền món ăn vào hóa đơn
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price
        else:
            print("Giá tiền món ăn phải lớn hơn 0!")

    # Tính tổng tiền khách phải trả (đã cộng VAT)
    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * CoffeeOrder._vat_rate)

    # Dùng @property để lấy thông tin thuế VAT hiện tại của hệ thống
    @property
    def vat_rate(self):
        return CoffeeOrder._vat_rate

    # SỬA LỖI 2: Viết lại phương thức cập nhật thuế thành một Class Method
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls._vat_rate = new_rate
        else:
            print("Tỉ lệ thuế VAT không hợp lệ!")


# --- KỊCH BẢN TẤN CÔNG & KIỂM CHỨNG HỆ THỐNG ---

# 1. Khách vào quán, hệ thống mở hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# 2. Khách gọi món
order_table1.add_item(50000)  # Bàn 1 gọi Cà phê sữa
order_table2.add_item(30000)  # Bàn 2 gọi Trà đào

# 3. Thử nghiệm hành vi gian lận (Nhân viên cố tình gán đè tổng tiền về 0 từ bên ngoài)
try:
    order_table1.total_amount = 0  # Sẽ gây ra lỗi AttributeError vì thuộc tính chỉ đọc
except AttributeError:
    print("[BẢO MẬT] Cảnh báo: Không thể sửa đổi trực tiếp tổng tiền hóa đơn từ bên ngoài!")

# 4. Quản lý chi nhánh cập nhật thuế VAT xuống 8% (0.08) cho TOÀN HỆ THỐNG
# Gọi thông qua Class thay vì qua Instance để đúng bản chất Class Method
CoffeeOrder.update_vat_rate(0.08)

# --- IN KẾT QUẢ KIỂM CHỨNG RA CONSOLE ---
print("-" * 50)
print(f"Tổng tiền gốc Bàn 1: {order_table1.total_amount} VNĐ (Không bị sửa về 0)")
print(f"Tổng tiền Bàn 1 (sau VAT 8%): {order_table1.calculate_final_bill()} VNĐ")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate * 100}%")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate * 100}%")
print("-" * 50)