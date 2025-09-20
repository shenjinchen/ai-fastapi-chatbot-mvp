"""
LLM 服务使用示例

此文件展示了如何使用 LLMService 类来调用各种大语言模型功能，包括生成响应、文本摘要、翻译和问答等。
"""
from com.jason.core.ai import get_llm_model
# 添加LangChain相关导入
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

def generate_text_example():
    """生成文本响应示例"""
    try:
        # 获取 LLM 服务实例
        llm_service = get_llm_model()
    
        
    except Exception as e:
        print(f"发生错误: {str(e)}")


if __name__ == "__main__":
    print("LLM 服务使用示例\n")

    print("*"*200)

    """生成文本响应示例（使用LangChain）"""
    try:
        # 获取 LLM 服务实例（假设返回LangChain兼容的LLM对象）
        llm_service = get_llm_model()

        # 使用LangChain定义提示模板
        prompt_template = PromptTemplate(
            input_variables=["question"],
            template="请用简单的语言解释: {question}，并举例说明其应用场景。"
        )

        # 创建LangChain的LLMChain
        llm_chain = prompt_template | llm_service
        # llm_chain = LLMChain(llm=llm_service, prompt=prompt_template)

        # 定义输入问题
        question = "什么是机器学习"
        print(f"[LangChain测试] 发送问题: {question}")

        # 运行链获取结果
        response = llm_chain.invoke({"question":question})

        # 打印大模型返回的结果
        print(f"[LangChain测试] 大模型响应:\n{response}\n")

    except Exception as e:
        print(f"发生错误: {str(e)}")
