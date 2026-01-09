from typing import List, Dict
from langchain_core.tools import BaseTool  # 버전 에러가 뜰 수 있음
from langchain.agents.agent_toolkits.base import BaseToolkit

# 여기에 만들 툴들을 등록
# 새로운 도구 추가
from .tools import AddToDoTool, ViewToDoTool, CompleteToDoTool, DeleteToDoTool


class DolmaryScheduleToolkit(BaseToolkit):
    """돌마리 운동회 스케줄 관리를 위한 툴킷 입니다"""

    def get_tools(self):
        return [AddToDoTool(), ViewToDoTool(), CompleteToDoTool(), DeleteToDoTool()]
