# PHÂN TÍCH
# 1. sort(key=tuple)
# Python so sánh tuple theo thứ tự từ trái sang phải
# (-rating, price) giúp:
# rating cao hơn -> đứng trước (vì âm nhỏ hơn)
# nếu bằng rating -> giá thấp hơn đứng trước
# 2. reduce()
# Hoạt động như:
# (((a + b) + c) + d)
# a là accumulator (tổng tạm)
# dùng khi cần xử lý cộng dồn hoặc logic phức tạp

import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def parse_product(product):
    """Tách chuỗi sản phẩm an toàn"""
    try:
        parts = product.split("-")
        if len(parts) != 4:
            raise IndexError
        code, name, price, rating = parts
        if not price.isdigit():
            price = "".join(filter(str.isdigit, price))
        return {"code": code,"name": name,"price": int(price),"rating": float(rating)}
    except (IndexError, ValueError):
        code = product.split("-")[0] if "-" in product else "UNKNOWN"
        print(f"Bỏ qua sản phẩm [{code}] do sai cấu trúc dữ liệu")
        return None

def display_labels():
    """Hiển thị tem nhãn sản phẩm"""
    template = ("Mã: {code:<10} " | "Tên: {name:<22} " | "Giá: {price:,} VND " | "Rating: {rating}*")
    print("\nDANH SÁCH TEM NHÃN")
    for p in product_list:
        data = parse_product(p)
        if data:
            print(template.format_map(data))

def sort_products():
    """Sắp xếp sản phẩm theo rating giảm dần, giá tăng dần"""
    def sort_key(product):
        data = parse_product(product)
        if not data:
            return (float("-inf"), float("inf"))
        return (-data["rating"],data["price"])
    product_list.sort(key=sort_key)
    print("\nDA SAP XEP SAN PHAM")
    for i, p in enumerate(product_list, 1):
        print(i, p)

def total_value():
    """ Tính tổng giá trị kho hàng"""
    prices = [parse_product(p)["price"] 
              for p in product_list if parse_product(p)]
    total = functools.reduce(lambda a, b: a + b, prices, 0)
    print("\nTONG GIA TRI KHO")
    print(f"{total:,} VND")

def menu():
    print("\nE-COMMERCE ANALYTICS")
    print("1. Hien thi tem nhan")
    print("2. Sap xep san pham")
    print("3. Tinh tong gia tri kho")
    print("4. Thoat")

def main():
    while True:
        menu()
        choice =input("Chon chuc nang (1-4): ")
        match choice:
            case "1":
                display_labels()
            case "2":
                sort_products()
            case "3":
                total_value()
            case "4":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")
main()