# =============================================================================
# File     : feature_1.py
# Chức năng: Xem danh sách đơn hàng hiện có
# Hàm chính: show_orders(orders_list)
#
# Không có logic lặp lại → không tách hàm phụ.
# =============================================================================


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

    # column widths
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
