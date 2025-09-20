"""
LLM 服务使用示例

此文件展示了如何使用 LLMService 类来调用各种大语言模型功能，包括生成响应、文本摘要、翻译和问答等。
"""
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory, RunnablePassthrough

from com.jason.core.ai import get_llm_model
# 添加LangChain相关导入
from langchain.prompts import ChatPromptTemplate
from langchain.chains import LLMChain
from com.jason.utils.log_utils import log
from langchain_community.chat_message_histories import SQLChatMessageHistory
from com.jason.core.config import common_config
from sqlalchemy import create_engine

llm = get_llm_model()

engine_cache = {}
# 2、存储聊天记录： （内存，关系型数据库或者redis数据库）
# langchain所有消息类型： SystemMessage, HumanMessage, AIMessage, ToolMessage
def get_session_history(session_id: str):
    """从关系型数据库的历史消息列表中 返回当前会话 的所有历史消息"""
    if session_id not in engine_cache:
        # 创建数据库连接
        engine = create_engine(
            common_config.DATABASE_URL, connect_args={"check_same_thread": False}
        )
        engine_cache[session_id] = engine
    return SQLChatMessageHistory(
        session_id=session_id,
        connection=engine_cache[session_id]
    )

# 4、剪辑和摘要上下午，历史记录。 ： 保留最近的前2条消息， 把之前的所有消息形成摘要
def summarize_messages(current_input):
    """剪辑和摘要上下午，历史记录"""
    session_id = current_input['config']["configurable"]["session_id"]
    if not session_id:
        raise ValueError("必须通过config参数提供session_id")

    # 获取当前会话ID的所有历史聊天记录
    chat_history = get_session_history(session_id)
    stored_messages = chat_history.messages

    if len(stored_messages) <= 2:  # 保留最近2条消息的阈值
        return {"original_messages": stored_messages, "summary": None}  # 不满足摘要条件时返回原始消息

    # 剪辑消息列表
    last_two_messages = stored_messages[-2:]  # 保留的2条消息
    messages_to_summarize = stored_messages[:-2]  # 需要进行摘要的消息列表

    summarization_prompt = ChatPromptTemplate.from_messages([
        ("system", "请将以下对话历史压缩为一条保留关键信息的摘要消息。"),
        ("placeholder", "{chat_history}"),
        ("human", "请生成包含上述对话核心内容的摘要，保留重要事实和决策。")
    ])
    summarization_chain = summarization_prompt | llm
    # 生成摘要(AIMessage)
    summary_message = summarization_chain.invoke({'chat_history': messages_to_summarize})

    # 返回结构化结果（不调用chat_history.clear()）
    return {
        "original_messages": last_two_messages,  # 保留的原始消息
        "summary": summary_message  # 生成的摘要
    }

def generate_chain(system_message):
    # 使用LangChain定义提示模板
    prompt_template = ChatPromptTemplate.from_messages(
        [
            ('system', "{system_message}"),
            # MessagesPlaceholder(variable_name="messages"),
            MessagesPlaceholder(variable_name='chat_history', optional=True),# 代表：历史消息。 让大模型可以理解上下文语义
            ('human', '{input}')
        ]
    )
    try:
        # 获取 LLM 服务实例
        llm_service = get_llm_model()
        # 创建LangChain的LLMChain
        llm_chain = prompt_template | llm_service
        # 3、创建带历史记录功能的处理链
        chain_with_message_history = RunnableWithMessageHistory(
            llm_chain,
            get_session_history,
            input_messages_key='input',
            history_messages_key='chat_history',
        )
        # 最终的链
        # 1、 {input: 原来的，messages_summarized=summarize_messages函数执行后的返回值}
        # 2、 {input: 原来的， chat_history: messages_summarized['original_messages'], system_message: messages_summarized['summary_message']}
        final_chain: RunnablePassthrough = (
                RunnablePassthrough.assign(messages_summarized=summarize_messages) |
                RunnablePassthrough.assign(
                    input=lambda x: x['input'],
                    chat_history=lambda x: x['messages_summarized']['original_messages'],
                    system_message=lambda
                        x: f"{system_message} 摘要：{x['messages_summarized']['summary'].content}" if x['messages_summarized'].get("summary") else "无摘要"
                ) |
                chain_with_message_history
        )
        return final_chain
    except Exception as e:
        log.error(f"发生错误: {str(e)}")


def get_response(input: str, llm_chain: RunnablePassthrough, config):
    log.info(f'*** get_response, input: {input}, config: {config} start ***')
    session_id = config["configurable"]["session_id"]
    response = llm_chain.invoke({"input": input, "config": config}, config=config)

    result = {
        "response": response.content,
        "session_id": session_id
    }
    return result

def get_last_user_after_assistant(history):
    """反向遍历找到最后一个assistant的位置,并返回后面的所有user消息"""
    if not history:
        return None
    if history[-1]["role"] == "assistant":
        return None

    last_assistant_idx = -1
    for i in range(len(history) - 1, -1, -1):
        if history[i]["role"] == "assistant":
            last_assistant_idx = i
            break

    # 如果没有找到assistant
    if last_assistant_idx == -1:
        return history
    else:
        # 从assistant位置向后查找第一个user
        return history[last_assistant_idx + 1:]

common_chain = generate_chain('你是一个乐于助人的智能体，请尽量回答我的问题')

if __name__ == "__main__":
    print("LLM 服务使用示例\n")

    print("*"*200)
    result = get_response('我的名字叫什么?', common_chain, {"configurable": {"session_id": "user123"}})
    # result2 = generate_chain('你是一个乐于助人的智能体，请尽量回答我的问题').invoke({'input': '我的名字叫什么?', "config": {"configurable": {"session_id": "user123"}}},
    #                                             config={"configurable": {"session_id": "user123"}})
    log.info(result)
