# Hệ thống Thẻ thành viên Rikkei Coffee hoàn chỉnh (Chuẩn OOP)
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        # Khởi tạo thuộc tính ẩn với Name Mangling
        self.__points = 0  
        # Gọi setter để kiểm duyệt giá trị points ban đầu truyền vào
        self.points = points 

    # Getter: Cho phép đọc số điểm hiện tại một cách an toàn
    @property
    def points(self):
        return self.__points

    # Setter: Bộ lọc kiểm duyệt dữ liệu trước khi gán giá trị mới
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    # Phương thức cộng thêm điểm khi mua hàng
    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.points += amount  # Sẽ chạy qua setter để kiểm duyệt
        else:
            print("Số điểm cộng thêm phải là số nguyên dương!")

    # SỬA LỖI 2: Chuyển thành Static Method (Hàm tiện ích độc lập không dùng 'self')
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# --- KỊCH BẢN THAO TÁC VÀ KIỂM CHỨNG HỆ THỐNG ---

# Khởi tạo thẻ thành viên hợp lệ ban đầu
card1 = MemberCard("Le Van C", 100)

print("--- THỬ NGHIỆM GIAN LẬN / NHẬP SAI DỮ LIỆU ---")
# 1. Thu ngân gõ nhầm, gán điểm thành số âm (Hệ thống phải từ chối và in cảnh báo)
card1.points = -50 

# Thử nghiệm gán chuỗi (Hệ thống phải từ chối)
card1.points = "một trăm" 

print("\n--- THỬ NGHIỆM GỌI HÀM TIỆN ÍCH (STATIC METHOD) ---")
# 2. Gọi hàm check voucher trực tiếp từ tên Class MemberCard mà không cần qua object
bill_check = 250000
result = MemberCard.is_eligible_for_voucher(bill_check)

print("-" * 50)
print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points} (Không bị đổi thành số âm)")
print(f"Hóa đơn {bill_check:,} VNĐ có được tặng Voucher không? -> {result}")
print("-" * 50)