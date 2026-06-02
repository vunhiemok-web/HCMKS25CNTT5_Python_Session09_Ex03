order_list = ["GE001", "GE002", "GE003"]
def main():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
        print("1. Hiển thị danh sách đơn hàng")
        print("2. Thêm đơn hàng mới")
        print("3. Xóa đơn hàng theo mã")
        print("4. Thoát chương trình")

        choice = int(input(">> Nhập lựa chọn: "))
        
        match choice:
            case 1:
                if order_list == []:
                    print(" Danh sách đơn hàng hiện đang trống")
                else:
                    print("Danh sách đơn hàng hiện tại:")
                    for index, id in enumerate(order_list):
                        print(f"{index}: {id}")
            case 2:
                new_order_id = input("Nhập mã đơn hàng mới: ")
                new_order_id = new_order_id.strip().upper()
                order_list.append(new_order_id)
                print(order_list)
            case 3:
                id_order = input("Nhập mã đơn hàng cần xóa: ")
                if id_order not in order_list:
                    print("Không tìm thấy mã đơn hàng cần xóa.")
                else:
                    order_list.remove(id_order)
                    print("Xóa đơn hàng thành công")
            case 4:
                print("Thoát chương trình.")
                break
    
if __name__ == "__main__":
    main()
    
    
# ===============================
# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# ===============================

# 1. Phân tích Input / Output

# a. Dữ liệu đầu vào

# - Lựa chọn chức năng từ menu (kiểu int):
#     + 1: Hiển thị danh sách đơn hàng
#     + 2: Thêm đơn hàng mới
#     + 3: Xóa đơn hàng theo mã
#     + 4: Thoát chương trình

# - Mã đơn hàng mới khi thêm (kiểu string)

# - Mã đơn hàng cần xóa (kiểu string)

# - Danh sách đơn hàng ban đầu:
#     order_list = ["GE001", "GE002", "GE003"]

# b. Dữ liệu đầu ra

# - Hiển thị menu chức năng.
# - Hiển thị danh sách đơn hàng hiện tại.
# - Thông báo thêm đơn hàng thành công.
# - Thông báo xóa đơn hàng thành công.
# - Thông báo không tìm thấy mã đơn hàng cần xóa.
# - Thông báo lựa chọn không hợp lệ.
# - Thông báo thoát chương trình.

# ===============================
# 2. Đề xuất giải pháp
# ===============================

# - Sử dụng vòng lặp while True để hiển thị menu liên tục cho đến khi người dùng chọn thoát.

# - Sử dụng danh sách (List) để lưu trữ các mã đơn hàng.

# - Chức năng hiển thị:
#     + Kiểm tra độ dài danh sách bằng len().
#     + Nếu danh sách rỗng, thông báo danh sách trống.
#     + Nếu có dữ liệu, sử dụng vòng lặp for để hiển thị từng đơn hàng.

# - Chức năng thêm:
#     + Nhập mã đơn hàng.
#     + Chuẩn hóa dữ liệu bằng:
#         * strip() để loại bỏ khoảng trắng đầu cuối.
#         * upper() để chuyển thành chữ hoa.
#     + Thêm vào cuối danh sách bằng append().

# - Chức năng xóa:
#     + Nhập mã đơn hàng.
#     + Chuẩn hóa dữ liệu bằng strip() và upper().
#     + Kiểm tra sự tồn tại bằng toán tử in.
#     + Nếu tồn tại:
#         * Xóa bằng remove().
#     + Nếu không tồn tại:
#         * Hiển thị thông báo lỗi.

# - Chức năng thoát:
#     + Sử dụng break để kết thúc vòng lặp.

# - Xử lý lỗi nhập menu:
#     + Sử dụng try-except khi ép kiểu int.
#     + Nếu nhập chữ hoặc số ngoài phạm vi 1-4 thì thông báo lỗi và yêu cầu nhập lại.

# ===============================
# 3. Thiết kế thuật toán (Pseudocode)
# ===============================

# Khởi tạo:
#     order_list = ["GE001", "GE002", "GE003"]

# Lặp vô hạn:

#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu lựa chọn = 1:
#         Nếu danh sách rỗng:
#             In thông báo danh sách trống
#         Ngược lại:
#             Hiển thị toàn bộ đơn hàng

#     Nếu lựa chọn = 2:
#         Nhập mã đơn hàng mới
#         Chuẩn hóa bằng strip() và upper()
#         Thêm vào cuối danh sách
#         Thông báo thêm thành công

#     Nếu lựa chọn = 3:
#         Nhập mã đơn hàng cần xóa
#         Chuẩn hóa bằng strip() và upper()

#         Nếu mã tồn tại trong danh sách:
#             Xóa đơn hàng
#             Thông báo xóa thành công
#         Ngược lại:
#             Thông báo không tìm thấy mã đơn hàng

#     Nếu lựa chọn = 4:
#         In "Thoát chương trình"
#         Kết thúc vòng lặp

#     Ngược lại:
#         In "Lựa chọn không hợp lệ"

# Kết thúc chương trình.