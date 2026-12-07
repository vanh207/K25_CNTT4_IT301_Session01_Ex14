"""Bảng xếp hạng sản phẩm bán chạy của gian hàng Shopee."""

def top_k_v1(sales, k):
    """Cách 1: sao danh sách bằng sorted với khóa bán giảm dần."""
    if k <= 0 or len(sales) == 0:
        return []

    # Python sort giữ thứ tự ban đầu của các phần tử có cùng số lượng bán.
    # Phân tích độ phức tạp: O(n log n) thời gian, O(n) bộ nhớ phụ.
    ranked = sorted(sales, key=lambda product: -product["sold"])
    return [(product["code"], product["sold"]) for product in ranked[:k]]


def top_k_v2(sales, k):
    """Cách 2: tìm lần lượt k sản phẩm bán cao nhất bằng vòng lặp."""
    if k <= 0 or len(sales) == 0:
        return []

    selected_indexes = []
    # Mỗi vòng tìm một sản phẩm tốt nhất trong những sản phẩm chưa chọn.
    # Phân tích độ phức tạp: O(n * k) thời gian, O(k) bộ nhớ phụ.
    for i in range(min(k, len(sales))):
        best_index = -1
        for index, product in enumerate(sales):
            if index in selected_indexes:
                continue

            if best_index == -1:
                best_index = index
                continue

            best = sales[best_index]
            if product["sold"] > best["sold"]:
                best_index = index
            elif product["sold"] == best["sold"] and index < best_index:
                best_index = index

        selected_indexes.append(best_index)

    return [
        (sales[index]["code"], sales[index]["sold"])
        for index in selected_indexes
    ]


def top_message(sales, k):
    """Tạo thông báo bằng giải pháp tìm từng sản phẩm đứng đầu."""
    if k <= 0:
        return "Số sản phẩm cần xếp hạng phải lớn hơn 0."
    if len(sales) == 0:
        return "Gian hàng chưa bán được sản phẩm nào."

    ranked = top_k_v2(sales, k)
    actual_count = len(ranked)
    details = ", ".join(
        f"{code} ({sold})" for code, sold in ranked
    )
    return f"Top {actual_count} bán chạy: {details}"


if __name__ == "__main__":
    sales = [
        {"code": "SP01", "sold": 95},
        {"code": "SP02", "sold": 40},
        {"code": "SP03", "sold": 120},
        {"code": "SP04", "sold": 7},
        {"code": "SP05", "sold": 95},
        {"code": "SP06", "sold": 60},
    ]
    print("Top 3 (cách 1):", top_k_v1(sales, 3))
    print("Top 3 (cách 2):", top_k_v2(sales, 3))
    print(top_message(sales, 3))
    print(top_message(sales, 10))
    print(top_message(sales, 0))
    print(top_message([], 3))
    print("Thứ tự gốc giữ nguyên:", [s["code"] for s in sales])
