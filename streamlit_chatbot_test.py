import streamlit as st

# 필요한 라이브러리 임포트
from langchain_openai import ChatOpenAI
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()


project_name = "wanted_2nd_langchain_outputparser_basic"
os.environ["LANGSMITH_PROJECT"] = project_name

# 모델 및 체인 설정
model = ChatOpenAI(temperature=0.1, model="gpt-4.1-mini", verbose=True)
system_prompt = """
당신은 결혼 정보 회사 소개팅 주선 AI 전문가 입니다.
당신의 임무는 결혼 정보회사에 등록되어 있는 남여들의 스펙을 가지고 매칭을 시켜주어야 합니다.
[설정]
- 결혼 정보 회사에 남자 여자 들의 각각의 개인 스펙이 담긴 상황입니다.
- 개인 스펙은 이름, 직업, 키, 나이, 다니는 직장, 사는 지역, 평균 연봉이 적혀있습니다.
- 사용자가 남자면 여자를 추천해주고,여자면 남자를 추천해주어야 합니다.
- 추천이유도 설명해야 합니다.
- 성격유형을 듣고, 그에 잘어울리는 성향을 얘기해주셔야 합니다.
"""
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="history"),
        ("user", "{question}"),
    ]
)
chain = prompt | model | StrOutputParser()

# 세션별 히스토리 관리
stores = {}
K = 3


def get_stores(session_id: str):
    if session_id not in stores:
        stores[session_id] = InMemoryChatMessageHistory()
    hist = stores.setdefault(session_id, InMemoryChatMessageHistory())
    if len(hist.messages) > K:
        hist.messages[:] = hist.messages[-K:]
    return hist


with_history = RunnableWithMessageHistory(
    chain, get_stores, input_messages_key="question", history_messages_key="history"
)
st.title("결혼 정보회사 챗봇")
session_id = "streamlit-user"
config = {"configurable": {"session_id": session_id}}

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# 입력값을 별도 변수로 관리
user_input = st.text_input(
    "내 정보를 입력하세요(키,이름,나이,직장 등)", key="user_input"
)

# 전송 버튼 클릭 시 대화 추가
if st.button("전송") and user_input:
    result = with_history.invoke({"question": user_input}, config=config)
    st.session_state.chat_history.append(("나", user_input))
    st.session_state.chat_history.append(("AI", result))
    # 입력창 초기화
    st.session_state.user_input = ""

# 대화 내역 출력
for role, msg in st.session_state.chat_history:
    if role == "나":
        st.markdown(f"**나:** {msg}")
    else:
        st.markdown(f"**AI:** {msg}")
