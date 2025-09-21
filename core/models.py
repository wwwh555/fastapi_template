from openai import OpenAI
from zhipuai import ZhipuAI
from langchain_openai import ChatOpenAI
from langchain_community.embeddings import ZhipuAIEmbeddings

from core.config import settings

# LLM Models
llm_GLM = ChatOpenAI(
    temperature=0.5,
    model="GLM-4-FlashX",
    openai_api_key=settings.ZHIPUAI_API_KEY,
    openai_api_base="https://open.bigmodel.cn/api/paas/v4/",
    streaming=True
)  # langchain使用

client = OpenAI(  # ZhipuAI兼容了OpenAI的API SDK
    api_key=settings.ZHIPUAI_API_KEY,
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)  # 也能Stream

client_zhipuai = ZhipuAI(api_key=settings.ZHIPUAI_API_KEY)

# Embedding Model
embedding_model = ZhipuAIEmbeddings(
    model="Embedding-3",
    api_key=settings.ZHIPUAI_API_KEY
)

# 图像生成模型
image_generation_model = "cogview-3-flash"

# 图像理解模型
image_understanding_model = "glm-4v-flash"
