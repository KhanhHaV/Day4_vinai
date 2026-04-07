from __future__ import annotations

import logging
import os
from typing import Annotated, Any, List, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

from tools import compute_travel_budget, search_flights, search_hotels

# Tải biến môi trường
load_dotenv()

# Cấu hình log
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("travelbuddy")


# Đọc prompt hệ thống
with open("system_prompt.txt", "r", encoding="utf-8") as file:
    system_instructions: str = file.read()


class AgentState(TypedDict):
    """Trạng thái của AI Agent"""
    messages: Annotated[List[BaseMessage], add_messages]


# Danh sách công cụ hỗ trợ
travel_tools = [search_flights, search_hotels, compute_travel_budget]

# Khởi tạo mô hình AI
gemini_model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

# Ràng buộc công cụ vào mô hình
model_with_tools = gemini_model.bind_tools(travel_tools)


def format_response_text(message: Any) -> str:
    """Trích xuất văn bản từ phản hồi của LLM"""
    content: Any = getattr(message, "content", message)

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts: list[str] = []
        for item in content:
            if isinstance(item, dict) and item.get("type") == "text":
                text_parts.append(str(item.get("text", "")))
            else:
                text_parts.append(str(item))
        return "\n".join(p for p in text_parts if p)

    return str(content)


def process_agent_step(state: AgentState) -> dict[str, list[Any]]:
    """Xử lý logic tại node agent"""
    history: list[BaseMessage] = state["messages"]
    full_prompt: list[BaseMessage] = [SystemMessage(content=system_instructions)] + history

    logger.info("Đang xử lý yêu cầu với %d tin nhắn", len(full_prompt))
    ai_response: Any = model_with_tools.invoke(full_prompt)

    tool_calls: list[dict[str, Any]] = getattr(ai_response, "tool_calls", []) or []
    if tool_calls:
        for call in tool_calls:
            logger.info("Công cụ được gọi: %s | Tham số: %s", call.get("name"), call.get("args"))
    else:
        logger.info("Đã có phản hồi trực tiếp")

    return {"messages": [ai_response]}


# Thiết kế luồng xử lý (Graph)
workflow_builder = StateGraph(AgentState)
workflow_builder.add_node("agent", process_agent_step)
workflow_builder.add_node("tool", ToolNode(travel_tools))

workflow_builder.add_edge(START, "agent")
workflow_builder.add_conditional_edges(
    "agent",
    tools_condition,
    {
        "tools": "tool",
        "__end__": END,
    },
)
workflow_builder.add_edge("tool", "agent")

# Biên dịch ứng dụng
travel_buddy_app = workflow_builder.compile()


if __name__ == "__main__":
    print("*" * 50)
    print("CHÀO MỪNG ĐẾN VỚI TRAVELBUDDY - TRỢ LÝ DU LỊCH AI")
    print("Nhập 'thoát' hoặc 'exit' để dừng cuộc trò chuyện.")
    print("*" * 50)

    interaction_history: list[BaseMessage] = []

    while True:
        try:
            user_msg: str = input("\nBạn: ").strip()
        except KeyboardInterrupt:
            print("\nĐang tắt ứng dụng. Tạm biệt!")
            break

        if user_msg.lower() in ("thoát", "exit", "quit", "q"):
            print("Cảm ơn bạn đã sử dụng TravelBuddy!")
            break

        if not user_msg:
            continue

        logger.info("Người dùng nhập: %s", user_msg)
        print("TravelBuddy đang xử lý yêu cầu của bạn...")

        interaction_history.append(HumanMessage(content=user_msg))

        app_output: dict[str, list[Any]] = travel_buddy_app.invoke(
            {"messages": interaction_history},
            config={"recursion_limit": 10},
        )

        reply_message: Any = app_output["messages"][-1]
        reply_text: str = format_response_text(reply_message)

        logger.info("Phản hồi đã sẵn sàng")
        print(f"\nTravelBuddy: {reply_text}\n")

        interaction_history = app_output["messages"]