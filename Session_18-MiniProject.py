# =============================================================================
# File     : main.py
# Dự án    : Quản lý đơn hàng đại lý
# Mô tả    : Gộp toàn bộ chức năng vào một file duy nhất.
#
# Hàm chức năng
# -------------
#   show_orders(orders_list)           → Chức năng 1: Xem danh sách đơn hàng
#   create_order(orders_list)          → Chức năng 2: Tạo mới đơn hàng
#   update_payment_status(orders_list) → Chức năng 3: Cập nhật trạng thái
#   calculate_financials(orders_list)  → Chức năng 4: Tính doanh thu & chiết khấu
#
# OrderRecord Schema
# ------------------
#   id           : str   — mã định danh duy nhất (vd: "HD01")
#   agent_name   : str   — tên đại lý
#   total_amount : float — giá trị đơn hàng (VND), > 0
#   status       : str   — "Paid" | "Unpaid"
# =============================================================================


# -----------------------------------------------------------------------------
# Chức năng 1 — Xem danh sách đơn hàng
# -----------------------------------------------------------------------------
def show_orders(orders_list):
    """
    Display all orders as an aligned console table.

    Prints column headers and one row per record.
    Prints an empty-state message if orders_list is empty.

    Parameters
    ----------
    orders_list : list[dict]
        Keys required per record: 'id', 'agent_name', 'total_amount', 'status'.

    Returns
    -------
    None
    """
    if not orders_list:
        print("\n  Hệ thống chưa có đơn hàng nào.")
        return

    W_ID     = 10
    W_NAME   = 25
    W_AMOUNT = 20
    W_STATUS = 12
    SEP = "-" * (W_ID + W_NAME + W_AMOUNT + W_STATUS + 2)

    print("\n" + SEP)
    print(
        f"{'MÃ ĐƠN':<{W_ID}}"
        f"{'TÊN ĐẠI LÝ':<{W_NAME}}"
        f"{'GIÁ TRỊ (VND)':>{W_AMOUNT}}"
        f"  {'TRẠNG THÁI':<{W_STATUS}}"
    )
    print(SEP)
    for o in orders_list:
        print(
            f"{o['id']:<{W_ID}}"
            f"{o['agent_name']:<{W_NAME}}"
            f"{o['total_amount']:>{W_AMOUNT},.0f}"
            f"  {o['status']:<{W_STATUS}}"
        )
    print(SEP)


# -----------------------------------------------------------------------------
# Chức năng 2 — Tạo mới đơn hàng
# -----------------------------------------------------------------------------
def create_order(orders_list):
    """
    Collect and validate new order data, then append the record to orders_list.

    Validation
    ----------
    ERR-01 : Duplicate order ID          → cancel, return unchanged list.
    (blank): Empty agent name            → cancel, return unchanged list.
    ERR-02 : amount <= 0 or non-numeric  → re-prompt in loop until valid.

    New record is assigned status='Unpaid' automatically.

    Parameters
    ----------
    orders_list : list[dict]
        Modified in-place on success.

    Returns
    -------
    list[dict]
        Updated list on success, or unchanged list on early validation failure.
    """
    print("\n--- TẠO ĐƠN HÀNG MỚI ---")

    order_id = input("Nhập mã đơn hàng: ").strip().upper()
    if order_id in [o["id"] for o in orders_list]:
        print("[Lỗi] ERR-01: Mã đơn hàng này đã tồn tại trong hệ thống!")
        return orders_list

    agent_name = input("Nhập tên đại lý: ").strip()
    if not agent_name:
        print("[Lỗi]: Tên đại lý không được để trống!")
        return orders_list

    total_amount = None
    while total_amount is None:
        raw = input("Nhập giá trị đơn hàng (VND): ").strip()
        try:
            value = float(raw)
            if value <= 0:
                raise ValueError
            total_amount = value
        except ValueError:
            print("[Lỗi] ERR-02: Giá trị đơn hàng phải là số tiền lớn hơn 0!")

    orders_list.append({
        "id"          : order_id,
        "agent_name"  : agent_name,
        "total_amount": total_amount,
        "status"      : "Unpaid",
    })
    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công.")
    return orders_list


# -----------------------------------------------------------------------------
# Chức năng 3 — Cập nhật trạng thái thanh toán
# -----------------------------------------------------------------------------
def update_payment_status(orders_list):
    """
    Change the status of one order from 'Unpaid' to 'Paid'.

    Error cases
    -----------
    (empty list) : Print notice and return early.
    ERR-03       : Order ID not found in list.
    ERR-04       : Order already has status 'Paid'.

    Parameters
    ----------
    orders_list : list[dict]
        Modified in-place when update succeeds.

    Returns
    -------
    None
    """
    if not orders_list:
        print("\n  Hệ thống chưa có đơn hàng nào để cập nhật.")
        return

    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()

    target = None
    for order in orders_list:
        if order["id"] == order_id:
            target = order
            break

    if target is None:
        print(f"[Lỗi] ERR-03: Không tìm thấy đơn hàng nào có mã {order_id}!")
        return

    if target["status"] == "Paid":
        print("[Lỗi] ERR-04: Đơn hàng này đã được thanh toán trước đó!")
        return

    target["status"] = "Paid"
    print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN.")


# -----------------------------------------------------------------------------
# Chức năng 4 — Tính tổng doanh thu & chiết khấu
# -----------------------------------------------------------------------------
def calculate_financials(orders_list):
    """
    Sum total_amount of all 'Paid' orders, apply discount rule, print report.

    Discount rule
    -------------
    total_revenue >= 100,000,000 VND  →  5%
    total_revenue <  100,000,000 VND  →  0%

    Parameters
    ----------
    orders_list : list[dict]

    Returns
    -------
    tuple[float, float, float]
        (total_revenue, discount_amount, net_revenue).
        Returns (0.0, 0.0, 0.0) when no paid orders exist.
    """
    paid_orders = [o for o in orders_list if o["status"] == "Paid"]

    if not paid_orders:
        print("\n  Không có đơn hàng nào ở trạng thái ĐÃ THANH TOÁN.")
        return (0.0, 0.0, 0.0)

    total_revenue   = sum(o["total_amount"] for o in paid_orders)
    discount_rate   = 0.05 if total_revenue >= 100_000_000 else 0.0
    discount_amount = total_revenue * discount_rate
    net_revenue     = total_revenue - discount_amount

    SEP = "-" * 52
    print("\n" + SEP)
    print("  BÁO CÁO TÀI CHÍNH")
    print(SEP)
    print(f"  Số đơn đã thanh toán    : {len(paid_orders)}")
    print(f"  Tổng doanh thu thực tế  : {total_revenue:>18,.0f} VND")
    print(f"  Tỷ lệ chiết khấu        : {discount_rate * 100:.0f}%")
    print(f"  Số tiền chiết khấu      : {discount_amount:>18,.0f} VND")
    print(f"  Doanh thu sau chiết khấu: {net_revenue:>18,.0f} VND")
    print(SEP)

    return (total_revenue, discount_amount, net_revenue)


# =============================================================================
# Menu chính
# =============================================================================

# Dữ liệu mẫu — bỏ comment để test không cần nhập tay
# orders_list = [
#     {"id": "HD01", "agent_name": "Dai ly A", "total_amount": 150000, "status": "Unpaid"},
#     {"id": "HD02", "agent_name": "Dai ly B", "total_amount": 320000, "status": "Paid"},
#     {"id": "HD03", "agent_name": "Dai ly C", "total_amount": 500000, "status": "Unpaid"},
#     {"id": "HD04", "agent_name": "Dai ly D", "total_amount": 275000, "status": "Paid"},
#     {"id": "HD05", "agent_name": "Dai ly E", "total_amount": 410000, "status": "Unpaid"},
# ]
orders_list = []

menu = [
    "1. Xem danh sách đơn hàng hiện có",
    "2. Tạo mới đơn hàng đại lí",
    "3. Cập nhật trạng thái thanh toán",
    "4. Tính tổng doanh thu & chiết khấu",
    "5. Thoát chương trình",
]
title = "QUẢN LÍ ĐƠN HÀNG - AGENT ORDER"
width = max(len(title), max(len(i) for i in menu)) + 5

while True:
    print("\n" + "=" * width)
    print(title.center(width))
    print("=" * width)
    for i in menu:
        print(i)
    print("=" * width)

    user_choice = input("Mời chọn chức năng (1-5): ").strip()
    if not user_choice:
        print("[LỖI]: Lựa chọn không được bỏ trống!")
        continue
    try:
        user_choice = int(user_choice)
    except ValueError:
        print("[LỖI]: Nhập sai dữ liệu. Vui lòng nhập số!")
        continue
    if not (1 <= user_choice <= 5):
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5!")
        continue

    match user_choice:
        case 1:
            show_orders(orders_list)
        case 2:
            orders_list = create_order(orders_list)
        case 3:
            update_payment_status(orders_list)
        case 4:
            calculate_financials(orders_list)
        case 5:
            print()
            print("Thoát chương trình...".center(width))
            print("Cảm ơn bạn đã tin dùng phần mềm!".center(width))
            break