"tìm khung giờ cao điểm đặt hàng của shoppe"
def parse_hour(text):
    if not isinstance(text, str):
        return None
    cleaned = text.strip()
    # ktra độ dài và dấu ':' trước khi gọi int() để tránh lỗi định dạng và ký tự lạ
    if len(cleaned) != 5 or cleaned[2] != ":":
        return None
    hour_part = cleaned[:2]
    minute_part = cleaned[3:]
    if not (
        len(hour_part) == 2
        and len(minute_part) == 2
        and all("0" <= ch <= "9" for ch in hour_part)
        and all("0" <= ch <= "9" for ch in minute_part)
    ):
        return None
    hour = int(hour_part)
    minute = int(minute_part)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None


def count_by_hour(times):
    # bộ nhớ phụ O(1): chỉ dùng mảng 24 ô cố định, không lưu từng đơn nên không tăng theo n
    counts = [0] * 24
    invalid = 0
    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(times):
    counts, invalid = count_by_hour(times)
    best_hour = -1
    best_count = 0
    # chỉ cập nhật khi '>' (k dùng '>=') để giữ giờ sớm hơn khi số đơn bằng nhau
    for hour in range(24):
        if counts[hour] > best_count:
            best_count = counts[hour]
            best_hour = hour
    if best_hour == -1 or best_count == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid} dòng lỗi."
    return f"Giờ cao điểm: {best_hour:02d}:00 - {best_hour:02d}:59 ({best_count} đơn). Bỏ qua {invalid} dòng lỗi."


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))