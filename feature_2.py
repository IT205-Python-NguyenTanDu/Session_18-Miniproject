# =============================================================================
# File     : feature_2.py
# Chức năng: Tạo mới đơn hàng đại lý
# Hàm chính: create_order(orders_list)
# =============================================================================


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
