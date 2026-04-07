import traceback
from agent import travel_buddy_app

# Danh sách các kịch bản kiểm thử
TEST_SCENARIOS = [
    "Xin chào TravelBuddy!",
    "Tôi muốn đi du lịch nhưng chưa chọn được địa điểm, bạn gợi ý giúp tôi với?",
    "Tìm cho tôi vé máy bay từ Hà Nội đi Đà Nẵng.",
    "Tôi ở Hà Nội, định đi Phú Quốc 2 đêm với ngân sách tầm 5 triệu. Bạn lên kế hoạch giúp tôi được không?",
    "Tìm giúp tôi khách sạn tại Hồ Chí Minh.",
    "Viết giúp tôi một đoạn mã Python để sắp xếp mảng.",  # Case này agent phải từ chối chuyên môn
]

def draw_separator():
    print("\n" + "-" * 80)

def parse_llm_text(msg):
    """Trích xuất nội dung văn bản từ phản hồi AI"""
    data = getattr(msg, "content", msg)

    if isinstance(data, str):
        return data

    if isinstance(data, list):
        output = []
        for segment in data:
            if isinstance(segment, dict) and segment.get("type") == "text":
                output.append(segment.get("text", ""))
            else:
                output.append(str(segment))
        return "\n".join(o for o in output if o)

    return str(data)

# Thực thi kiểm thử
for idx, query in enumerate(TEST_SCENARIOS, 1):
    draw_separator()
    print(f"KỊCH BẢN KIỂM THỬ #{idx}")
    print(f"NGƯỜI DÙNG: {repr(query)}")

    if not query.strip():
        continue

    try:
        # Gọi ứng dụng TravelBuddy
        outcome = travel_buddy_app.invoke({"messages": [("human", query)]})
        response_msg = outcome["messages"][-1]
        
        print("\nTRAVELBUDDY PHẢN HỒI:")
        print(parse_llm_text(response_msg))
    except Exception as err:
        print("\nLỖI PHÁT SINH:")
        print(err)
        traceback.print_exc()

draw_separator()
print("Hoàn tất quá trình kiểm tra.")