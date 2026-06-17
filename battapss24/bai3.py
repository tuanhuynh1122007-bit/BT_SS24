import re

class MemberCard:
    # Class Attribute - Tỷ giá quy đổi chung toàn hệ thống
    point_value_vnd = 1000 

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        # Thuộc tính đóng gói bảo mật (Private Attributes)
        self.__points = 0
        self.__tier = "Standard"

    # --- GETTERS (Đọc dữ liệu an toàn) ---
    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    # --- STATIC METHOD (Kiểm tra định dạng mã thẻ) ---
    @staticmethod
    def is_valid_card_id(card_id):
        # Bẫy 2: Định dạng phải bắt đầu bằng 'RC' (viết hoa) và đúng 2 chữ số tiếp theo
        # Sử dụng biểu thức chính quy (Regex) để kiểm tra khớp tuyệt đối
        return bool(re.match(r"^RC\d{2}$", card_id))

    # --- CLASS METHOD (Cập nhật tỷ giá hệ thống) ---
    @classmethod
    def update_point_value(cls, new_value):
        if isinstance(new_value, int) and new_value > 0:
            cls.point_value_vnd = new_value
            return True
        return False

    # --- INSTANCE METHODS (Các hàm nghiệp vụ) ---
    def earn_points(self, bill_amount):
        if bill_amount <= 0:
            print("Số tiền hóa đơn không hợp lệ!")
            return 0
            
        # Logic: Cứ 10,000 VNĐ tích 1 điểm (lấy phần nguyên)
        points_earned = int(bill_amount // 10000)
        self.__points += points_earned
        
        # Tự động thăng hạng lên VIP nếu điểm tích lũy >= 100
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            print("\n🎉 Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            
        return points_earned

    def redeem_points(self, points_to_use):
        # Bẫy 3: Kiểm tra điều kiện số điểm muốn tiêu
        if points_to_use <= 0:
            print("Số điểm sử dụng phải lớn hơn 0!")
            return False, 0
            
        if points_to_use > self.__points:
            print("\n❌ Không thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print("Điểm cũ được giữ nguyên:")
            return False, 0
            
        # Thực hiện trừ điểm và tính tiền giảm giá
        self.__points -= points_to_use
        discount_amount = points_to_use * MemberCard.point_value_vnd
        return True, discount_amount


# --- HÀM TRỢ GIÚP TÌM THẺ TRONG DATABASE ---
def find_card(card_id, database):
    for card in database:
        if card.card_id == card_id:
            return card
    return None


# --- CHƯƠNG TRÌNH CHÍNH (MAIN FLOW) ---
def main():
    cards_database = []
    
    # Tạo sẵn một vài dữ liệu mẫu để hệ thống không bị trống ban đầu
    demo1 = MemberCard("RC01", "Nguyen Van A")
    demo1.earn_points(1500000) # 150 điểm -> Lên VIP
    demo2 = MemberCard("RC02", "Tran Thi B")
    demo2.earn_points(200000)  # 20 điểm -> Standard
    cards_database.extend([demo1, demo2])

    while True:
        print("\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
        print("1. Xem danh sách thẻ thành viên")
        print("2. Đăng ký thẻ mới")
        print("3. Khách mua hàng (Tích điểm)")
        print("4. Khách dùng điểm (Đổi ưu đãi)")
        print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
        print("6. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")
            if not cards_database:
                print("Hệ thống chưa có thẻ thành viên nào!")
            else:
                for idx, card in enumerate(cards_database, 1):
                    # Sử dụng getter (.points và .tier) để lấy dữ liệu private công khai
                    print(f"{idx}. Mã: {card.card_id} | Tên: {card.name:<15} | Điểm: {card.points:<3} | Hạng: {card.tier}")
                    
        elif choice == "2":
            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id = input("Nhập mã thẻ (VD: RC01): ").strip()
            
            # Kiểm tra định dạng thẻ bằng Static Method
            if not MemberCard.is_valid_card_id(card_id):
                print("❌ Mã thẻ không hợp lệ! Định dạng chuẩn phải là 'RC' kèm 2 chữ số (VD: RC03, RC99).")
                continue
                
            # Kiểm tra trùng mã thẻ trong database
            if find_card(card_id, cards_database) is not None:
                print("\n❌ Mã thẻ đã tồn tại trong hệ thống!")
                print("Vui lòng kiểm tra lại.")
                continue
                
            name = input("Nhập tên khách hàng: ").strip().title() # Chuẩn hóa viết hoa chữ cái đầu
            
            # Tạo đối tượng mới hợp lệ
            new_card = MemberCard(card_id, name)
            cards_database.append(new_card)
            
            print("\n✨ Đăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {new_card.card_id}")
            print(f"Tên khách hàng: {new_card.name}")
            print(f"Điểm ban đầu: {new_card.points}")
            print(f"Hạng thẻ: {new_card.tier}")
            
        elif choice == "3":
            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id = input("Nhập mã thẻ: ").strip()
            card = find_card(card_id, cards_database)
            
            if card is None:
                print("❌ Không tìm thấy mã thẻ thành viên này!")
                continue
                
            try:
                bill_amount = int(input("Nhập tổng tiền hóa đơn: ").strip())
                if bill_amount <= 0:
                    raise ValueError
            except ValueError:
                print("❌ Số tiền hóa đơn phải là số nguyên dương hợp lệ!")
                continue
                
            points_earned = card.earn_points(bill_amount)
            
            print(f"\nKhách hàng: {card.name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {points_earned}")
            print(f"Tổng điểm hiện tại: {card.points}")
            print(f"Hạng thẻ hiện tại: {card.tier}")
            
        elif choice == "4":
            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            print(f"Tỷ giá hiện tại là: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            card_id = input("Nhập mã thẻ: ").strip()
            card = find_card(card_id, cards_database)
            
            if card is None:
                print("❌ Không tìm thấy mã thẻ thành viên này!")
                continue
                
            try:
                points_to_use = int(input("Nhập số điểm muốn sử dụng: ").strip())
            except ValueError:
                print("❌ Số điểm phải là số nguyên dương hợp lệ!")
                continue
                
            success, discount = card.redeem_points(points_to_use)
            if success:
                print(f"\n✅ Đã trừ {points_to_use} điểm.")
                print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
                print(f"Số điểm còn lại: {card.points}")
                print(f"Hạng thẻ hiện tại: {card.tier}")
            else:
                print(f"Số điểm sau giao dịch: {card.points}")
                
        elif choice == "5":
            print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            try:
                new_value = int(input("Nhập tỷ giá mới cho 1 điểm: ").strip())
            except ValueError:
                print("❌ Tỷ giá phải là một số nguyên dương hợp lệ!")
                continue
                
            # Sử dụng Class Method để cập nhật trên toàn hệ thống
            if MemberCard.update_point_value(new_value):
                print("\n❇️ Cập nhật tỷ giá thành công!")
                print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            else:
                print("❌ Cập nhật thất bại. Giá trị không hợp lệ!")
                
        elif choice == "6":
            print("\n☕ Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break
        else:
            print("❌ Chức năng không hợp lệ, vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()