from typing import List, Type
from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field  # 여기서 에러나면 버전 문제

# 스케줄 등록하는 리스트
# 1. 스케줄 등록 도구
# 2. 스케줄 확인 도구
dol_schedule: List[str] = []


# 1-1. 스케줄 스키마 설정
class AddToDoInput(BaseModel):
    item: str = Field(description="오늘 할 돌마리 스케줄 항목")


# 1-2. 스케줄 등록 도구 설정
class AddToDoTool(BaseTool):
    name: str = "add_todo"
    description: str = "돌마리 스케줄에 새 항목을 추가합니다"
    args_schema: Type[BaseModel] = AddToDoInput

    def _run(self, item: str) -> str:
        dol_schedule.append(item)
        return f"{item}이 돌마리 할 일 스케줄에 등록 되었습니다"


# 2-1. 스케줄 확인 스키마
# 2-2. 스케줄 확인 도구 설정
class ViewToDoTool(BaseTool):
    name: str = "view_todos"
    description: str = "현재 돌마리 스케줄 전체 목록을 보여줍니다"

    def _run(self):

        if not dol_schedule:
            return "할일이 없어요"
        all_schedule = "\n".join(dol_schedule)
        return f"할일 목록은 : {all_schedule}\n 입니다"


# 3-1. 스케줄 삭제 스키마
class DeleteToDoInput(BaseModel):
    index: int = Field(..., description="삭제할 항목의 순번 (1부터 시작)", ge=1)


# 3-2. 스케줄 삭제 도구 설정
class DeleteToDoTool(BaseTool):
    name: str = "delete_todos"
    description: str = "돌마리 스케줄에서 지정된 순번의 항목을 삭제합니다"
    args_schema: Type[BaseModel] = DeleteToDoInput

    def _run(self, index: int) -> str:
        # dol_schedule은 모듈 수준 리스트로 정의되어 있어야 합니다.
        if not dol_schedule:
            return "삭제할 항목이 없습니다."

        if index < 1 or index > len(dol_schedule):
            return f"유효하지 않은 인덱스입니다. 현재 항목은 총 {len(dol_schedule)}개 입니다."

        removed = dol_schedule.pop(index - 1)
        return f"{removed} 항목을 스케줄에서 삭제했습니다. 현재 남은 항목 수: {len(dol_schedule)}"


# 4-1 스케줄 완료 도구 설정
class CompleteToDoTool(BaseTool):
    name: str = "complete_todos"
    description: str = "모든 돌마리 스케줄을 완료 처리하고 완료되었음을 알려줍니다"

    def _run(self) -> str:
        if not dol_schedule:
            return "모든 일정이 이미 완료되어 있습니다."
        count = len(dol_schedule)
        dol_schedule.clear()
        return f"총 {count}개의 일정을 완료 처리했습니다. 모든 일정이 완료되었습니다."
