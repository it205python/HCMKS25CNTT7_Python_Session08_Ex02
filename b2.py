""" (1) Phân tích và thiết kế giải pháp (Bắt buộc)
Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
input: tên shop(str), tên sản phẩm(str), mô tả(str), danh mục sản phẩm (str), danh sách từ khóa (str)
output:
cn1:tên shop, tên sản phẩm, mô tả sản phẩm, độ dài mô tả, danh mục sản phẩm, danh sách từ khóa, số lượng từ khóa
mô tả chữ thường, mô tả chữ hoa
cn2:tên shop ban đầu, tên shop chuẩn hóa
cn3: mã giảm giá hợp lệ/mã giảm giá không hợp lệ
cn4: số lần xuất hiện, mô tả sau khi thay thế
Đề xuất giải pháp: Cách sử các phương thức, hàm, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
strip(), title(), lower(), upper(), replace(), split(), count(), startswith(), isalnum(), len()
Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
khai báo
shop_name = ""
product_name = ""
description = ""
category = ""
keywords = ""
discount_codes = ""
hiển thị menu->nhập lựa chọn
cn1:nhập dữ liệu->kiểm tra shop_name->kiểm tra description->chuẩn hóa dữ liệu->thống kê->hiển thị báo cáo
cn2: chuẩn hóa tên shop
cn3: kiểm tra mã giảm giá -> nếu hợp lệ thêm vào discount_codes
cn4: tìm kiếm và thay thế từ khóa
cn5: thoát
"""
# (2) Triển khai code
# Viết source code Python hoàn chỉnh.
# Xử lý các Edge cases đã nêu ở trên.
# Code phải sạch sẽ, dễ đọc, sử dụng snake_case cho tên biến và có comment. Chạy mượt mà với cả trường hợp hợp lệ và không hợp lệ.
shop_name = ""
product_name = ""
description = ""
category = ""
keywords = ""
discount_codes = ""

while True:
    print("HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    menu = input("Nhập lựa chọn: ")

    match menu:
        case "1":
            while True:
                shop_name = input("Nhập tên shop: ")
                if (shop_name.strip() == ""):
                    print("Tên shop không được bỏ trống")
                else:
                    break
            product_name = input("Nhập tên sản phẩm: ")
            while True:
                description = input("Nhập mô tả sản phẩm: ")
                if (description.strip() == ""):
                    print("Mô tả sản phẩm không được rỗng")
                else:
                    break
            category = input("Nhập danh mục sản phẩm: ")
            keywords = input("Nhập danh sách từ khóa: ")
            keywords = keywords.replace(" ", "")
            keyword_count = len(keywords.split(","))
            print("===== BÁO CÁO =====")
            print(f"Tên shop: {shop_name.strip()}")
            print(f"Tên sản phẩm: {product_name.strip().title()}")
            print(f"Mô tả sản phẩm: {description.strip()}")
            print(f"Độ dài mô tả: {len(description)}")
            print(f"Danh mục: {category.strip().lower()}")
            print(f"Danh sách từ khóa: {keywords.strip()}")
            print(f"Số lượng từ khóa: {keyword_count}")
            print(f"Mô tả chữ thường: {description.lower()}")
            print(f"Mô tả chữ hoa: {description.upper()}")
        case "2":
            if (shop_name == ""):
                print("Vui lòng nhập dữ liệu trước")
            else:
                print(f"Tên shop ban đầu: {shop_name}")
                new_shop = shop_name.strip().lower()
                new_shop = new_shop.replace(" ", "-")
                if (not new_shop.startswith("shop-")):
                    new_shop = "shop-" + new_shop
                print(f"Tên shop chuẩn hóa: {new_shop}")
        case "3":
            discount = input("Nhập mã giảm giá: ").strip()
            if (discount == ""):
                print("Mã giảm giá không được rỗng")
            elif (" " in discount):
                print("Mã giảm giá không được chứa khoảng trắng")
            elif (len(discount) < 6 or len(discount) > 12):
                print("Mã giảm giá phải từ 6 đến 12 ký tự")
            elif (not discount.isupper()):
                print("Mã giảm giá phải viết hoa toàn bộ")
            elif (not discount.isalnum()):
                print("Mã giảm giá chỉ chứa chữ cái và chữ số")
            elif (not discount.startswith("SALE")):
                print("Mã giảm giá phải bắt đầu bằng SALE")
            else:
                print("Mã giảm giá hợp lệ")
                if (discount_codes == ""):
                    discount_codes = discount
                else:
                    discount_codes += "," + discount
                print("Danh sách mã giảm giá hiện tại:")
                print(discount_codes)
        case "4":
            if (description == ""):
                print("Vui lòng nhập dữ liệu trước")
            else:
                keyword = input("Nhập từ khóa cần tìm: ").strip()
                new_keyword = input("Nhập từ khóa thay thế: ").strip()
                if (keyword in description):
                    count = description.count(keyword)
                    description = description.replace(keyword, new_keyword)
                    print(f"Số lần xuất hiện: {count}")
                    print(f"Mô tả sau khi thay thế: {description}")
                else:
                    print("Không tìm thấy từ khóa")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
