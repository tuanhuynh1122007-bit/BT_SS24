
# ==========================================
# DEFINITION OF CLASS DRINK (CHUẨN OOP)
# ==========================================
class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        # Áp dụng Name Mangling để đóng gói giá bán (Private Attribute)
        self.__price = price
        # Trạng thái kinh doanh mặc định là True (Đang bán)
        self.is_available = True

    # Sử dụng @property để cho phép đọc giá bán từ bên ngoài an toàn (Read-only)
    @property
    def price(self):
        return self.__price

    # Phương thức đảo ngược trạng thái kinh doanh (Instance Method)
    def toggle_available(self):
        self.is_available = not self.is_available


# ==========================================
# DỮ LIỆU KHỞI TẠO MẪU (LIST OF OBJECTS)
# ==========================================
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


# ==========================================
# HÀM TRỢ GIÚP (HELPER FUNCTIONS)
# ==========================================
def find_drink_by_code(code):
    """Tìm kiếm món uống trong menu dựa vào mã món"""
    for drink in menu:
        if drink.code.strip().upper() == code.strip().upper():
            return drink
    return None


# ==========================================
# CHƯƠNG TRÌNH CHÍNH (MAIN PROCESS)
# ==========================================
def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
        print("1. Xem danh sách đồ uống")
        print("2. Thêm đồ uống mới")
        print("3. Cập nhật trạng thái kinh doanh")
        print("4. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        if choice == "1":
            print("\n--- DANH SÁCH ĐỒ UỐNG ---\n")
            # Định dạng tiêu đề cột cho thẳng hàng thụt lề thụt dòng
            print(f"{'Mã món':<8} | {'Tên món':<18} | {'Giá bán':<8} | {'Trạng thái'}")
            print("-" * 55)
            
            for drink in menu:
                # Đọc giá bán qua property `drink.price` theo đúng yêu cầu đề bài
                status_str = "Đang bán" if drink.is_available else "Ngừng bán"
                print(f"{drink.code:<8} | {drink.name:<18} | {drink.price:<8} | {status_str}")
                
        elif choice == "2":
            print("\n--- THÊM ĐỒ UỐNG MỚI ---")
            code_input = input("Nhập mã món: ").strip().upper()
            
            # Kiểm tra bẫy 1: Mã món không được trùng
            if find_drink_by_code(code_input) is not None:
                print("❌ Mã món đã tồn tại trong hệ thống!")
                continue
                
            name_input = input("Nhập tên món: ").strip()
            
            # Kiểm tra bẫy 2: Giá bán phải là số hợp lệ và > 0
            try:
                price_input = int(input("Nhập giá bán: ").strip())
                if price_input <= 0:
                    print("❌ Giá bán không hợp lệ! (Phải lớn hơn 0)")
                    continue
            except ValueError:
                print("❌ Giá bán không hợp lệ! (Phải nhập ký tự số nguyên)")
                continue
            
            # Tạo object mới và thêm vào danh sách thực đơn
            new_drink = Drink(code_input, name_input, price_input)
            menu.append(new_drink)
            print(f"✨ Thành công: Đã thêm món {name_input} vào thực đơn!")
            
        elif choice == "3":
            print("\n--- CẬP NHẬT TRẠNG THÁI KINH DOANH ---")
            code_input = input("Nhập mã món cần cập nhật: ").strip().upper()
            
            drink = find_drink_by_code(code_input)
            
            if drink is None:
                print("❌ Không tìm thấy món có mã này!")
            else:
                # Gọi phương thức đã thiết kế sẵn trong Class để đảo trạng thái
                drink.toggle_available()
                status_str = "Đang bán" if drink.is_available else "Ngừng bán"
                print(f"✅ Đã cập nhật trạng thái món {drink.code}.")
                print(f"Trạng thái hiện tại: {status_str}")
                
        elif choice == "4":
            print("\n☕ Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
        else:
            print("❌ Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 4.")

if __name__ == "__main__":
    main()
