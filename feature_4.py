# =============================================================================
# File     : feature_4.py
# Chức năng: Tính tổng doanh thu & chiết khấu doanh nghiệp
# Hàm chính: calculate_financials(orders_list)
#
# Không có logic lặp lại → không tách hàm phụ.
#
# Quy tắc chiết khấu:
#   Tổng doanh thu >= 100,000,000 VND  →  5%
#   Tổng doanh thu <  100,000,000 VND  →  0%
# =============================================================================


def calculate_financials(orders_list):
    """
    Sum total_amount of all 'Paid' orders, apply discount rule, print report.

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
