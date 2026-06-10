 # OrderRecord Schema (TEAM AGREEMENT)
# id: str (unique)
# agent_name: str
# total_amount: float > 0
# status: "Paid" | "Unpaid"

# #List đang trống:
# order_list = []

# #List có dữ liệu:
# orders_list = [
#     {
#         "id": "HD01",
#         "agent_name": "Dai ly A",
#         "total_amount": 150000,
#         "status": "Unpaid"
#     },
#     {
#         "id": "HD02",
#         "agent_name": "Dai ly B",
#         "total_amount": 320000,
#         "status": "Paid"
#     },
#     {
#         "id": "HD03",
#         "agent_name": "Dai ly C",
#         "total_amount": 500000,
#         "status": "Unpaid"
#     },
#     {
#         "id": "HD04",
#         "agent_name": "Dai ly D",
#         "total_amount": 275000,
#         "status": "Paid"
#     },
#     {
#         "id": "HD05",
#         "agent_name": "Dai ly E",
#         "total_amount": 410000,
#         "status": "Unpaid"
#     }
# ]

menu = [
    "1. Xem danh sách đơn hàng hiện có",
    "2. Tạo mới đơn hàng đại lí",
    "3. Cập nhật trạng thái thanh toán",
    "4. Tính tổng doanh thu & chiết khấu",
    "5. Thoát chương trình"
]
title = "QUẢN LÍ ĐƠN HÀNG - AGENT ORDER"
width =  max(len(title), max(len(i) for i in menu)) + 5
while True:
    print("\n"+"="*width)
    print(title.center(width))
    print("="*width)
    for i in menu:
        print(i)
    print("="*width)

    user_choice =  input("Mời chọn chức năng (1-5): ").strip()
    if not user_choice:
        print("[LỖI]: Lựa chọn không được bỏ trống!")
        continue

    try:
        user_choice = int(user_choice)
    except ValueError:
        print("[LỖI]: Nhập sai dữ liệu. Vui lòng nhập số!")
        continue

    if not (1<= user_choice <= 5):
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")
        continue

    match user_choice:
        case 1:
            pass
        case 2:
            pass
        case 3:
            pass
        case 4:
            pass
        case 5:
            print()
            print("Thoát chương trình...".center(width))
            print("Cảm ơn bạn đã tin dùng phần mềm!".center(width))
            break
        # case _:
        #     print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")