from langchain_core.tools import tool


# Cơ sở dữ liệu giả lập cho chuyến bay
flights_data = {
    ("Hà Nội", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1_450_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2_800_000, "class": "business"},
        {"airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1_200_000, "class": "economy"},
    ],

    ("Hà Nội", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1_350_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1_100_000, "class": "economy"},
    ],

    ("Hà Nội", "Hồ Chí Minh"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1_600_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1_300_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3_200_000, "class": "business"},
    ],

    ("Hồ Chí Minh", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1_300_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780_000, "class": "economy"},
    ],

    ("Hồ Chí Minh", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650_000, "class": "economy"},
    ],
}

# Cơ sở dữ liệu giả lập cho khách sạn
hotels_data = {
    "Đà Nẵng": [
        {"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1_800_000, "area": "Mỹ Khê", "rating": 4.5},
        {"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1_200_000, "area": "Mỹ Khê", "rating": 4.3},
        {"name": "Fivitel Danang", "stars": 3, "price_per_night": 650_000, "area": "Sơn Trà", "rating": 4.1},
        {"name": "Memory Hostel", "stars": 2, "price_per_night": 250_000, "area": "Hải Châu", "rating": 4.6},
        {"name": "Christina's Homestay", "stars": 2, "price_per_night": 350_000, "area": "An Thượng", "rating": 4.7},
    ],

    "Phú Quốc": [
        {"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3_500_000, "area": "Bãi Dài", "rating": 4.4},
        {"name": "Sol by Meliá", "stars": 4, "price_per_night": 1_500_000, "area": "Bãi Trường", "rating": 4.2},
        {"name": "Lahana Resort", "stars": 3, "price_per_night": 800_000, "area": "Dương Đông", "rating": 4.0},
        {"name": "9Station Hostel", "stars": 2, "price_per_night": 200_000, "area": "Dương Đông", "rating": 4.5},
    ],

    "Hồ Chí Minh": [
        {"name": "Rex Hotel", "stars": 5, "price_per_night": 2_800_000, "area": "Quận 1", "rating": 4.3},
        {"name": "Liberty Central", "stars": 4, "price_per_night": 1_400_000, "area": "Quận 1", "rating": 4.1},
        {"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550_000, "area": "Quận 3", "rating": 4.4},
        {"name": "The Common Room", "stars": 2, "price_per_night": 180_000, "area": "Quận 1", "rating": 4.6},
    ],
}


@tool
def search_flights(origin: str, destination: str) -> str:
    """
    Tìm kiếm các chuyến bay hiện có giữa hai địa điểm.

    Tham số:
    - origin: Điểm khởi hành (ví dụ: "Hà Nội")
    - destination: Điểm đến (ví dụ: "Đà Nẵng")

    Kết quả:
    - Chuỗi mô tả các lựa chọn bay (hãng, thời gian, giá, hạng ghế).
    """
    key = (origin, destination)

    if key in flights_data:
        flights = flights_data[key]
    elif (destination, origin) in flights_data:
        flights = flights_data[(destination, origin)]
    else:
        return f"Rất tiếc, chưa tìm thấy chuyến bay nào từ {origin} đến {destination}."
    
    flights.sort(key=lambda x: x["price"])
    # Chỉ lấy 3 lựa chọn hàng đầu
    selected_flights = flights[:3]

    output = []
    for f in selected_flights:
        price_fmt = f"{f['price']:,}".replace(",", ".") + "đ"
        output.append(
            f"{f['airline']} | {f['departure']} - {f['arrival']} | {price_fmt} | {f['class']}"
        )

    return "\n".join(output)

@tool
def search_hotels(city: str, max_price_per_night: int = 99_999_999, sort_by: str = "rating") -> str:
    """
    Tìm kiếm thông tin khách sạn tại một thành phố nhất định.

    Tham số:
    - city: Tên thành phố (ví dụ: "Phú Quốc")
    - max_price_per_night: Ngân sách tối đa cho một đêm.
    - sort_by: Tiêu chí lọc ("rating" hoặc "price").
    """
    if city not in hotels_data:
        return f"Hiện chưa có dữ liệu khách sạn tại {city}."

    matched_hotels = [
        h for h in hotels_data[city]
        if h["price_per_night"] <= max_price_per_night
    ]

    if not matched_hotels:
        return f"Không tìm thấy khách sạn phù hợp tại {city} với mức giá dưới {max_price_per_night:,}đ."

    # Sắp xếp kết quả
    if sort_by == "price":
        matched_hotels.sort(key=lambda x: x["price_per_night"])
    else:  # Mặc định theo rating
        matched_hotels.sort(key=lambda x: x["rating"], reverse=True)

    results = []
    for h in matched_hotels:
        price_fmt = f"{h['price_per_night']:,}".replace(",", ".") + "đ"
        results.append(
            f"{h['name']} | {h['stars']}⭐ | {price_fmt}/đêm | {h['area']} | Rating: {h['rating']}"
        )

    return "\n".join(results)

@tool
def compute_travel_budget(total_budget: int, expenses: str) -> str:
    """
    Tính toán và tóm tắt ngân sách chuyến đi dựa trên các khoản chi dự kiến.

    Tham số:
    - total_budget: Tổng số tiền dự kiến chi.
    - expenses: Danh sách chi phí (vd: "vé_máy_bay:1000000,khách_sạn:2000000").
    """
    try:
        items = expenses.split(",")
        parsed_costs = {}

        for item in items:
            name, value = item.split(":")
            parsed_costs[name.strip()] = int(value.strip())

        spent = sum(parsed_costs.values())
        balance = total_budget - spent

        def money_fmt(val):
            return f"{val:,}".replace(",", ".") + "đ"

        summary = ["Báo cáo ngân sách:"]
        for label, val in parsed_costs.items():
            summary.append(f"- {label.replace('_', ' ')}: {money_fmt(val)}")

        summary.append("---")
        summary.append(f"Tổng đã chi: {money_fmt(spent)}")
        summary.append(f"Ngân sách gốc: {money_fmt(total_budget)}")
        summary.append(f"Số dư còn lại: {money_fmt(balance)}")

        if balance < 0:
            summary.append(f"⚠️ Chú ý: Đang vượt ngân sách {money_fmt(abs(balance))}!")

        return "\n".join(summary)

    except:
        return "Lỗi định dạng chi phí. Hãy dùng theo mẫu: vé_máy_bay:900000,khách_sạn:650000"

