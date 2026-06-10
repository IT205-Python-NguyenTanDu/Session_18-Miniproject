# =============================================================================
# File     : feature_3.py
# Chức năng: Cập nhật trạng thái thanh toán
# Hàm chính: update_payment_status(orders_list)
#
# Không có logic lặp lại → không tách hàm phụ.
# =============================================================================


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

    # --- linear search ---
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
