class PTITStudent :
    #hàm khởi tạo thuộc tính
    def __init__(self,name,para_gpa):
        self.name = name
        self.__gpa = para_gpa # khi mà gặt thì nó sẽ để riêng tư

    # khởi tạo hành vi method 
    def say_hi(self,nick_name):
        print(f"tôi là {self.name} tôi có nick name là {nick_name}")
    # Yêu cầu : Tạo metod phân loại sinh viên trên 3.6 là in ra xuất sắt còn lại in ra khá
    def phan_loai(self):
        if self.__ngpa > 3.6:
            print(f"Sinh viên {self.name} đạt loại: Xuất sắc")
        else:
            print(f"Sinh viên {self.name} đạt loại: Bình thường (Khác)")


    
student_tuxa = PTITStudent("Tuna",3.0)
student_rikkei = PTITStudent("Minh nghĩa",3.6)
student_chinhquy = PTITStudent("Nhật huy b",33)

# biệt danh
# student_tuxa.say_hi("aaaaaaaaaaaaaaaa")
# student_chinhquy.say_hi("qaaaaaa")

# phân loại 
student_rikkei.phan_loai()

# in ra loại gì

#in ra
# print(F"Sinh viên {student_tuxa.name} có GPA là :{student_tuxa.gpa}")
# print(F"Sinh viên {student_rikkei.name} có GPA là :{student_rikkei.gpa}")
# print(F"Sinh viên {student_chinhquy.name} có GPA là :{student_chinhquy.gpa}")



