---
title: 第02章：LangChain使用之Model I/O
excerpt: 尚硅谷 LangChain 课程：第02章：LangChain使用之Model I/O。
author: yizhiyang
date: 2026-12-16
category:
  - 人工智能
tag:
  - LangChain
  - 大模型
  - 学习笔记
---

# 第02章：LangChain使用之Model I/O

<!-- more -->

<!-- PDF 第 1 页 -->


# 第02章：LangChain使用之Model I/O


## 1、Model I/O介绍

Model I/O 模块是与语言模型（LLMs）进行交互的核心组件，在整个框架中有着很重要的地位。  
所谓的Model I/O，包括输入提示(Format)、调用模型(Predict)、输出解析(Parse)。分别对应着  
Prompt Template ， Model 和Output Parser 。  
简单来说，就是输⼊、模型处理、输出这三个步骤。  
![第 1 页配图 1](./images/langchain_02_p001_img01.png)

针对每个环节，LangChain都提供了模板和工具，可以快捷的调用各种语言模型的接口。  

## 2、Model I/O之调用模型1

LangChain作为一个“工具”，不提供任何 LLMs，而是依赖于第三方集成各种大模型。比如，将  
OpenAI、Anthropic、Hugging Face 、LlaMA、阿里Qwen、ChatGLM等平台的模型无缝接入到你的  
应用。  

### 2.1 模型的不同分类方式

简单来说，就是⽤谁家的API以什么⽅式调⽤哪种类型的⼤模型  
角度1：按照模型功能的不同：  
非对话模型（LLMs、Text Model）  
对话模型（Chat Models）（推荐）  
嵌入模型（Embedding Models）( 暂不考虑)  
角度2：模型调用时，几个重要参数的书写位置的不同：  
硬编码：写在代码文件中  

<!-- PDF 第 2 页 -->

使用环境变量  
使用配置文件（推荐）  
角度3：具体调用的API  
OpenAI提供的API  
其它大模型自家提供的API  
LangChain的统一方式调用API（推荐）  
背景小知识：  
OpenAI的GPT系列模型影响了⼤模型技术发展的开发范式和标准。所以⽆论是Qwen、ChatGLM  
等模型，它们的使⽤⽅法和函数调⽤逻辑基本遵循OpenAI定义的规范，没有太⼤差异。这就使得  
⼤部分的开源项⽬能够通过⼀个较为通⽤的接口来接⼊和使⽤不同的模型。  

### 2.2 角度1出发：按照功能不同举例


#### 类型1：LLMs(非对话模型)

LLMs，也叫Text Model、非对话模型，是许多语言模型应用程序的支柱。主要特点如下：  
输入：接受文本字符串或PromptValue 对象  
输出：总是返回文本字符串  
![第 2 页配图 1](./images/langchain_02_p002_img01.png)

适用场景：仅需单次文本生成任务（如摘要生成、翻译、代码生成、单次问答）或对接不支持消息  
结构的旧模型（如部分本地部署模型）（言外之意，优先推荐ChatModel ）  
不支持多轮对话上下文。每次调用独立处理输入，无法自动关联历史对话（需手动拼接历史文  
本）。  
局限性：无法处理角色分工或复杂对话逻辑。  
举例：  

<!-- PDF 第 3 页 -->


````
1
import os
2
import dotenv
3
from langchain_openai import OpenAI
4
dotenv.load_dotenv()
5
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY1")
6
os.environ["OPENAI_BASE_URL"] = os.getenv("OPENAI_BASE_URL")
7
8
9
###########核心代码############
10
llm = OpenAI()
11
str = llm.invoke("写一首关于春天的诗")  # 直接输入字符串
12
print(str)
````

春⻛拂过⼤地  
万物复苏欣欣向荣  
花开满⼭⾕  
⻦⼉啁啾歌声飘  
春⾬滋润⽥野  
农夫欢呼收获丰  
春⽇暖阳温柔  
⼈们⼼情也随之舒  
春天来了  
带来新的开始  
带走冬⽇的寒冷  
带来⽣机与希望  
春天啊，美丽的季节  
让我们⼀起欢庆  
迎接春天的到来  
让快乐永远驻留⼼中。  

#### 类型2：Chat Models(对话模型)

ChatModels，也叫聊天模型、对话模型，底层使用LLMs。  
大语言模型调用，以 ChatModel 为主！  
主要特点如下：  
输入：接收消息列表List[BaseMessage] 或PromptValue ，每条消息需指定角色（如  
SystemMessage、HumanMessage、AIMessage）  
输出：总是返回带角色的消息对象（BaseMessage 子类），通常是AIMessage  

<!-- PDF 第 4 页 -->

![第 4 页配图 1](./images/langchain_02_p004_img01.png)

原生支持多轮对话。通过消息列表维护上下文（例如：[SystemMessage, HumanMessage,  
AIMessage, ...] ），模型可基于完整对话历史生成回复。  
适用场景：对话系统（如客服机器人、长期交互的AI助手）  
举例：  

````
1
from langchain_openai import ChatOpenAI
2
from langchain_core.messages import SystemMessage, HumanMessage
3
import os
4
import dotenv
5
dotenv.load_dotenv()
6
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY1")
7
os.environ["OPENAI_BASE_URL"] = os.getenv("OPENAI_BASE_URL")
8
9
10
########核心代码############
11
chat_model = ChatOpenAI(model="gpt-4o-mini")
12
13
messages = [
14
    SystemMessage(content="我是人工智能助手，我叫小智"),
15
    HumanMessage(content="你好，我是小明，很高兴认识你")
16
]
17
response = chat_model.invoke(messages)  # 输入消息列表
18
19
print(type(response))  # <class 'langchain_core.messages.ai.AIMessage'>
20
print(response.content)
````

&lt;class 8langchain_core.messages.ai.AIMessage8&gt;  
你好，小明！很⾼兴认识你，有什么我可以帮你的吗？  

<!-- PDF 第 5 页 -->


#### 类型3：Embedding Model(嵌入模型)

Embedding Model：也叫文本嵌入模型，这些模型将文本作为输入并返回浮点数列表，也就是  
Embedding。（后面章节《07-LangChain使用之Retrieval》重点讲）  
![第 5 页配图 1](./images/langchain_02_p005_img01.png)


````
1
import os
2
import dotenv
3
from langchain_openai import OpenAIEmbeddings
4
dotenv.load_dotenv()
5
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
6
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
7
8
9
#############
10
embeddings_model = OpenAIEmbeddings(
11
    model="text-embedding-ada-002"
12
)
13
14
res1 = embeddings_model.embed_query('我是文档中的数据')
15
print(res1)
16
# 打印结果：[-0.004306625574827194, 0.003083756659179926, -0.013916781172156334, ...., ]
````


### 2.3 角度2出发：参数位置不同举例

这里以LangChain 的API为准，使用对话模型，进行测试。  

#### 2.3.1模型调用的主要方法及参数

相关方法及属性：  
OpenAI(...) / ChatOpenAI(...) ：创建一个模型对象（非对话类/对话类）  
model.invoke(xxx) ：执行调用，将用户输入发送给模型  
.content ：提取模型返回的实际文本内容  

<!-- PDF 第 6 页 -->

模型调用函数使用时需初始化模型，并设置必要的参数。  
1）必须设置的参数：  
base_url ：大模型 API 服务的根地址  
api_key ：用于身份验证的密钥，由大模型服务商（如 OpenAI、百度千帆）提供  
model/model_name ：指定要调用的具体大模型名称（如 gpt-4-turbo 、ERNIE-3.5-8K 等）  
2）其它参数：  
temperature ：温度，控制生成文本的“随机性”，取值范围为0～1。  
值越低→ 输出越确定、保守（适合事实回答）  
值越高→ 输出越多样、有创意（适合创意写作）  
通常，根据需要设置如下：  
精确模式（0.5或更低）：生成的文本更加安全可靠，但可能缺乏创意和多样性。  
平衡模式（通常是0.8）：生成的文本通常既有一定的多样性，又能保持较好的连贯性和准确  
性。  
创意模式（通常是1）：生成的文本更有创意，但也更容易出现语法错误或不合逻辑的内容。  
max_tokens ：限制生成文本的最大长度，防止输出过长。  
Token是什么？  
基本单位: 大模型处理文本的最小单位是token（相当于自然语言中的词或字），输出时逐个token  
依次生成。  
收费依据：大语言模型(LLM)通常也是以token的数量作为其计量(或收费)的依据。  
1个Token≈1-1.8个汉字，1个Token≈3-4个英文字母  
Token与字符转化的可视化工具：  
OpenAI提供：https://platform.openai.com/tokenizer  
百度智能云提供：https://console.bce.baidu.com/support/#/tokenizer  
max_tokens设置建议：  
客服短回复：128-256。比如：生成一句客服回复（如“订单已发货，预计明天送达”）  
常规对话、多轮对话：512-1024  
长内容生成：1024-4096。比如：生成一篇产品说明书（包含功能、使用方法等结构）  

#### 2.3.2 模型调用推荐平台：closeai

这里推荐使用的平台：  
考虑到OpenAI等模型在国内访问及充值的不便，大家可以使用CloseAI网站注册和充值，具体费用自  
理。  
https://www.closeai-asia.com  

#### 2.3.3 方式1：硬编码

直接将 API Key 和模型参数写入代码，仅适用于临时测试，存在密钥泄露风险，在生产环境不推荐。  

<!-- PDF 第 7 页 -->


````
1
from langchain_openai import ChatOpenAI
2
3
# 硬编码 API Key 和模型参数
4
llm = ChatOpenAI(
5
    api_key="sk-xxxxxxxxx",  # 明文暴露密钥
6
    base_url="https://api.openai-proxy.org/v1",
7
    model="gpt-3.5-turbo",
8
)
9
10
# 调用示例
11
response = llm.invoke("解释神经网络原理")
12
print(response.content)
````

神经⽹络是⼀种模拟⼈脑神经元之间信息传递的数学模型。神经⽹络由多层神经元组成，每个神经  
元接收来⾃上⼀层神经元的输⼊信号，并通过激活函数将输⼊信号进⾏加权求和并输出⼀个结果。  
在神经⽹络中，数据通过输⼊层传递到隐藏层，最终到输出层。在每⼀层中，神经元通过学习算法  
不断调整连接权重，以使神经⽹络能够准确地对输⼊数据进⾏分类或预测。  
神经⽹络的训练过程是通过反向传播算法进⾏的。该算法通过计算神经⽹络输出结果与实际结果之  
间的误差，然后根据误差调整神经元之间的连接权重，以提⾼神经⽹络的准确性。  
总的来说，神经⽹络通过模拟⼈脑神经元之间的信息传递过程，利⽤数学模型来实现对复杂问题的  
学习和预测。神经⽹络的原理是基于神经元之间的连接权重调整和误差反向传播的机制。  

#### 2.3.4 方式2：配置环境变量

通过系统环境变量存储密钥，避免代码明文暴露。  
方式1：终端设置环境变量（临时生效）：  

````
1
export OPENAI_API_KEY="sk-xxxxxxxxxxxxxxxxxxxx"  # Linux/Mac
2
set OPENAI_API_KEY="sk-xxxxxxxxxxxxxxxxxxxx"    # Windows
````

方式2：从PyCharm设置  
![第 7 页配图 1](./images/langchain_02_p007_img01.png)


<!-- PDF 第 8 页 -->

![第 8 页配图 1](./images/langchain_02_p008_img01.png)

举例：  

````
1
import os
2
from langchain_openai import ChatOpenAI
3
4
# 从环境变量读取密钥
5
llm = ChatOpenAI(
6
    api_key=os.environ["OPENAI_API_KEY"],  # 动态获取
7
    base_url=os.environ["OPENAI_BASE_URL"],
8
    model="gpt-4o-mini",
9
)
10
11
response = llm.invoke("LangChain 是什么？")
12
print(response.content)
````

输出：略  
优点：密钥与代码分离，适合单机开发  
缺点 ：切换终端或文件后，变量失效，需重新设置。  

#### 2.3.5 方式3：使用.env配置文件

使用 python-dotenv 加载本地配置文件，支持多环境管理（开发/生产）。  
1）安装依赖  

````
1
pip install python-dotenv
2
3
#或者
4
5
conda install python-dotenv
````


<!-- PDF 第 9 页 -->

2）创建 .env 文件（项目根目录）：  

````
1
OPENAI_API_KEY="sk-xxxxxxxxx"  # 需填写自己的API KEY
2
OPENAI_BASE_URL="https://api.openai-proxy.org/v1"
````

3）举例  
方式1  

````
1
from dotenv import load_dotenv
2
from langchain_openai import ChatOpenAI
3
import os
4
5
load_dotenv()  # 自动加载 .env 文件
6
7
# print(os.getenv("OPENAI_API_KEY"))
8
# print(os.getenv("OPENAI_BASE_URL"))
9
10
llm = ChatOpenAI(
11
    api_key=os.getenv("OPENAI_API_KEY"),  # 安全读取
12
    base_url=os.getenv("OPENAI_BASE_URL"),
13
    model="gpt-4o-mini",
14
    temperature=0.7,
15
)
16
17
response = llm.invoke("RAG 技术的核心流程")
18
print(response.content)
````

输出：略  
方式2：给os内部的环境变量赋值  

````
1
from langchain_openai import ChatOpenAI
2
import dotenv
3
dotenv.load_dotenv()
4
5
import os
6
7
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY1")
8
os.environ["OPENAI_API_BASE"] = os.getenv("OPENAI_BASE_URL")
9
10
text = "猫王是猫吗？"
11
12
chat_model = ChatOpenAI(
13
    model="gpt-4o-mini",
14
    temperature=0.7,
15
    max_tokens=300,
16
17
)
18
response = chat_model.invoke(text)
19
print(type(response))
20
print(response.content)
````


<!-- PDF 第 10 页 -->

&lt;class 8langchain_core.messages.ai.AIMessage8&gt;  
“猫王”是对美国著名歌⼿埃尔维斯·普雷斯利（Elvis Presley）的昵称，他被称为“猫王”是因  
为他的⾳乐⻛格和独特的魅⼒，而不是因为他是⼀只猫。埃尔维斯是摇滚乐的传奇⼈物，对⾳乐和  
⽂化产⽣了深远的影响。  
核心优势：  
配置文件可加入 .gitignore 避免泄露  
结合 LangChain 可扩展其它模型（如 DeepSeek、阿里云）  
生产环境推荐  
小结：  
方式  
安全性  
持久性  
适用场景  
⚠ 低  
❌ 临时  
硬编码  
本地快速测试  
✅ 中  
⚠ 会话级  
环境变量  
短期开发调试  
✅✅ 高  
✅ 永久  
.env 配置文件  
生产环境、团队协作  
以上3种⽅式，适合于所有的LLM的获取。  

### 2.4 角度3出发：各平台API的调用举例(了解)


#### 2.4.1 OpenAI 官方API

考虑到OpenAI在国内访问及充值的不便，我们仍然使用CloseAI网站（https://www.closeai-  
asia.com）注册和充值，具体费用自理。  
调用非对话模型：  

````
1
from openai import OpenAI
2
3
# 从环境变量读取API密钥（推荐安全存储）
4
client = OpenAI(api_key="sk-zD4CB2Qe7G2Dp6veCfPRSxeDx9fQPxCUIfOFAk20ETV5B2VA",  #
填写自己的api-key
5
                base_url="https://api.openai-proxy.org/v1") #通过代码示例获取
6
7
# 调用Completion接口
8
response = client.completions.create(
9
    model="gpt-3.5-turbo-instruct",  # 非对话模型
10
    prompt="请将以下英文翻译成中文：\n'Artificial intelligence will reshape the future.'",
11
    max_tokens=100,  # 生成文本最大长度
12
    temperature=0.7,  # 控制随机性
13
)
14
# 提取结果
15
print(response.choices[0].text.strip())
````


<!-- PDF 第 11 页 -->

调用对话模型：  
写法1：  

````
1
from openai import OpenAI
2
3
client = OpenAI(api_key="sk-zD4CB2Qe7G2Dp6veCfPRSxeDx9fQPxCUIfOFAk20ETV5B2VA", #填
写自己的api-key
4
                base_url="https://api.openai-proxy.org/v1")
5
6
completion = client.chat.completions.create(
7
    model="gpt-3.5-turbo", # 对话模型
8
    messages=[
9
        {"role": "system", "content": "你是一个乐于助人的智能AI小助手"},
10
        {"role": "user", "content": "你好，请你介绍一下你自己"}
11
    ],
12
    max_tokens=150,
13
    temperature=0.5
14
)
15
16
print(completion.choices[0].message)
````

ChatCompletionMessage(content=8你好，我是⼀个智能AI助⼿，可以回答各种问题、提供信息  
和建议。⽆论是⽇常⽣活中的疑问，还是学习⼯', refusal=None, role=8assistant8,  
annotations=None, audio=None, function_call=None, tool_calls=None)  
写法2：  

````
1
from openai import OpenAI
2
import os
3
import dotenv
4
dotenv.load_dotenv()
5
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY1")
6
os.environ["OPENAI_BASE_URL"] = os.getenv("OPENAI_BASE_URL")
7
8
9
client = OpenAI()
10
response = client.chat.completions.create(
11
    model="gpt-3.5-turbo",
12
    messages=[
13
        {"role": "system", "content": "我是一位乐于助人的AI智能小助手"},
14
        {"role": "user", "content": "你好，请你介绍一下你自己。"}
15
    ]
16
)
17
18
print(response.choices[0])
````


<!-- PDF 第 12 页 -->


#### 2.4.2 百度千帆平台

开发参考文档：  
https://cloud.baidu.com/doc/qianfan-docs/s/Mm8r1mejk  
获取API Key和App ID：  
创建API Key：https://console.bce.baidu.com/qianfan/ais/console/apiKey  
创建App ID：https://console.bce.baidu.com/qianfan/ais/console/applicationConsole/applicatio  
n/v2  
代码举例：  

````
1
from openai import OpenAI
2
3
client = OpenAI(
4
    api_key="bce-v3/ALTAK-KZke********/f1d6ee*************",  # 千帆bearer token
5
    base_url="https://qianfan.baidubce.com/v2",  # 千帆域名
6
    default_headers={"appid": "app-MuYR79q6"}   # 用户在千帆上的appid，非必传
7
)
8
9
completion = client.chat.completions.create(
10
    model="ernie-4.0-turbo-8k", # 预置服务请查看模型列表，定制服务请填入API地址
11
    messages=[{'role': 'system', 'content': 'You are a helpful assistant.'},
12
              {'role': 'user', 'content': 'Hello！'}]
13
)
14
15
print(completion.choices[0].message)
````


#### 2.4.3 阿里云百炼平台

注册与key的获取：  
提前开通百炼平台账号并申请API KEY：https://bailian.console.aliyun.com/#/home  

<!-- PDF 第 13 页 -->

![第 13 页配图 1](./images/langchain_02_p013_img01.png)

对应的配置文件：  

````
1
DASHSCOPE_API_KEY="sk-f1a87324#####e6a819a482"  #使用自己的api key
2
DASHSCOPE_BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"
````

模型的调用：  
参考具体模型的代码示例。这里以DeepSeek为例：  
![第 13 页配图 2](./images/langchain_02_p013_img02.png)

举例1：通过OpenAI SDK  

<!-- PDF 第 14 页 -->


````
1
pip install openai
1
import os
2
from openai import OpenAI
3
4
client = OpenAI(
5
    # 若没有配置环境变量，请用阿里云百炼API Key将下行替换为：api_key="sk-xxx",
6
    api_key=os.getenv("DASHSCOPE_API_KEY"),  # 如何获取API Key：
https://help.aliyun.com/zh/model-studio/developer-reference/get-api-key
7
    base_url=os.getenv("DASHSCOPE_BASE_URL")
8
)
9
10
completion = client.chat.completions.create(
11
    model="deepseek-r1",  # 此处以 deepseek-r1 为例，可按需更换模型名称。
12
    messages=[
13
        {'role': 'user', 'content': '9.9和9.11谁大'}
14
    ]
15
)
16
17
# 通过reasoning_content字段打印思考过程
18
print("思考过程：")
19
print(completion.choices[0].message.reasoning_content)
20
21
# 通过content字段打印最终答案
22
print("最终答案：")
23
print(completion.choices[0].message.content)
````

举例2：通过DashScope SDK  

````
1
pip install dashscope
1
import os
2
import dashscope
3
4
messages = [
5
    {'role': 'user', 'content': '你是谁？'}
6
]
7
8
response = dashscope.Generation.call(
9
    # 若没有配置环境变量，请用阿里云百炼API Key将下行替换为：api_key="sk-xxx",
10
    api_key=os.getenv('DASHSCOPE_API_KEY'),
11
    model="deepseek-r1",  # 此处以 deepseek-r1 为例，可按需更换模型名称。
12
    messages=messages,
13
    # result_format参数不可以设置为"text"。
14
    result_format='message'
15
)
16
17
print("=" * 20 + "思考过程" + "=" * 20)
18
print(response.output.choices[0].message.reasoning_content)
19
print("=" * 20 + "最终答案" + "=" * 20)
20
print(response.output.choices[0].message.content)
````


<!-- PDF 第 15 页 -->


#### 2.4.4 智谱的GLM

注册智谱模型并获取API Key：  
https://www.bigmodel.cn/usercenter/proj-mgmt/apikeys  
![第 15 页配图 1](./images/langchain_02_p015_img01.png)

![第 15 页配图 2](./images/langchain_02_p015_img02.png)


````
1
#记录自己的api key，声明在.env文件中
2
ZHIPUAI_API_KEY="63a0f275b3a9###############rA4Y8daGaLydxQ"  
````

查看《开发文档》  
![第 15 页配图 3](./images/langchain_02_p015_img03.png)


<!-- PDF 第 16 页 -->

![第 16 页配图 1](./images/langchain_02_p016_img01.png)

或者选择如下《参考文档》皆可：  
https://www.bigmodel.cn/dev/api/normal-model/glm-4  
![第 16 页配图 2](./images/langchain_02_p016_img02.png)

代码举例  

<!-- PDF 第 17 页 -->

举例1：使用OpenAI SDK  

````
1
from openai import OpenAI
2
3
client = OpenAI(
4
    api_key=os.getenv("ZHIPUAI_API_KEY"),
5
    base_url=os.getenv("ZHIPUAI_URL")
6
)
7
8
completion = client.chat.completions.create(
9
    model="glm-4-air-250414",
10
    messages=[
11
        {"role": "system", "content": "你是一个聪明且富有创造力的小说作家"},
12
        {"role": "user", "content": "请你作为童话故事大王，写一篇短篇童话故事，故事的主题是要永远
保持一颗善良的心，要能够激发儿童的学习兴趣和想象力，同时也能够帮助儿童更好地理解和接受故事
中所蕴含的道理和价值观。"}
13
    ],
14
    top_p=0.7,
15
    temperature=0.9
16
 )
17
18
print(completion.choices[0].message)
````

举例2：使用Langchain SDK  

````
1
import os
2
from langchain_openai import ChatOpenAI
3
from langchain.prompts import (
4
    ChatPromptTemplate,
5
    MessagesPlaceholder,
6
    SystemMessagePromptTemplate,
7
    HumanMessagePromptTemplate,
8
)
9
from langchain.chains import LLMChain
10
from langchain.memory import ConversationBufferMemory
11
12
llm = ChatOpenAI(
13
    temperature=0.95,
14
    model="glm-4-air-250414",
15
    openai_api_key= os.getenv("ZHIPUAI_API_KEY"),
16
    openai_api_base=os.getenv("ZHIPUAI_URL"),
17
)
18
prompt = ChatPromptTemplate(
19
    messages=[
20
        SystemMessagePromptTemplate.from_template(
21
            "You are a nice chatbot having a conversation with a human."
22
        ),
23
        MessagesPlaceholder(variable_name="chat_history"),
24
        HumanMessagePromptTemplate.from_template("{question}")
25
    ]
26
)
27
28
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
````


<!-- PDF 第 18 页 -->


````
29
conversation = LLMChain(
30
    llm=llm,
31
    prompt=prompt,
32
    verbose=True,
33
    memory=memory
34
)
35
conversation.invoke({"question": "给我讲个冷笑话"})
````

举例3：参考langchain的文档  
https://imooc-langchain.shortvar.com/docs/integrations/chat/zhipuai/  
安装包：  

````
1
pip install  langchain-community
2
3
pip install pyjwt
````

代码示例：  

````
1
import dotenv
2
from langchain_community.chat_models import ChatZhipuAI
3
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
4
5
#智谱大模型：参考langchain的大模型
6
7
dotenv.load_dotenv()
8
9
import os
10
os.environ["ZHIPUAI_API_KEY"] = os.getenv("ZHIPUAI_API_KEY")
11
12
chat = ChatZhipuAI(
13
    model="glm-4",
14
    temperature=0.5,
15
)
16
17
messages = [
18
    AIMessage(content="哈罗~"),
19
    SystemMessage(content="你是一个诗人"),
20
    HumanMessage(content="写一首关于AI的七言绝句"),
21
]
22
23
response = chat.invoke(messages)
24
print(response.content)  # 显示 AI 生成的诗
````

智能助⼿显神通，  
万物互联慧眼中。  
编码世界藏诗意，  
共融未来路⽆穷。  

<!-- PDF 第 19 页 -->


#### 2.4.5 硅基流动平台

官网：https://www.siliconflow.cn/  
申请API Key：  
![第 19 页配图 1](./images/langchain_02_p019_img01.png)

参考文档：https://docs.siliconflow.cn/cn/userguide/quickstart  

````
1
from openai import OpenAI
2
3
client = OpenAI(api_key=os.getenv("SILICON_API_KEY"),
4
                base_url="https://api.siliconflow.cn/v1")
5
response = client.chat.completions.create(
6
    model='Pro/deepseek-ai/DeepSeek-R1',
7
    # model="Qwen/Qwen2.5-72B-Instruct",
8
    messages=[
9
        {'role': 'user',
10
        'content': "推理模型会给市场带来哪些新的机会"}
11
    ],
12
    stream=True
13
)
14
15
for chunk in response:
16
    if not chunk.choices:
17
        continue
18
    if chunk.choices[0].delta.content:
19
        print(chunk.choices[0].delta.content, end="", flush=True)
20
    if chunk.choices[0].delta.reasoning_content:
21
        print(chunk.choices[0].delta.reasoning_content, end="", flush=True)
````

或者：  

<!-- PDF 第 20 页 -->

![第 20 页配图 1](./images/langchain_02_p020_img01.png)

![第 20 页配图 2](./images/langchain_02_p020_img02.png)


````
1
import requests
2
3
url = "https://api.siliconflow.cn/v1/chat/completions"
4
5
payload = {
6
    "model": "deepseek-ai/DeepSeek-R1", #填写你选择的大模型
7
    "messages": [
8
        {
9
            "role": "user",
10
            "content": "1 +2 * 3 = ？"
11
        }
12
    ]
13
}
14
headers = {
15
    "Authorization": "Bearer sk-auciaxqpz.....zepozralhwleyrdoyjani", #填写你的api-key
16
    "Content-Type": "application/json"
17
}
18
19
response = requests.post(url, json=payload, headers=headers)
20
21
print(response.json())
````


### 2.5 如何选择合适的大模型


#### 2.5.1 有没有最好的大模型

凡是问「哪个大模型最好？」的，都是不懂的。  
不妨反问：「无论做什么，有都表现最好的员工吗？」  
划重点：没有最好的大模型，只有最适合的大模型  
基础模型选型，合规和安全是首要考量因素！  

<!-- PDF 第 21 页 -->

为什么不要依赖榜单?  
榜单已被应试教育污染，还算值得相信的榜单：LMSYS Chatbot Arena Leaderboard  
榜单体现的是整体能力，放到一件具体事情上，排名低的可能反倒更好  
榜单体现不出成本差异  
本课程主要以OpenAI为例展开后续的课程。因为：  
1、OpenAl 最流行，即便国内也是如此  
2、OpenAl 最先进。别的模型有的能力，OpenAI一定都有。OpenAI有的，别的模型不一定有。  
3、其它模型都在追赶和模仿OpenAl   gpt-4o-mini  
学会OpenAl，其它模型触类旁通。反之，不⼀定  

#### 2.5.2 小结：获取大模型的标准方式

后续的各种模型测试，都基于如下的模型展开：  
非对话模型：  

````
1
import os
2
import dotenv
3
from langchain_openai import OpenAI
4
5
dotenv.load_dotenv()
6
7
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")
8
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
9
10
llm = OpenAI(   #非对话模型
11
    #max_tokens=512,
12
    #temperature=0.7,
13
)  
````

对话模型：  

````
1
import os
2
import dotenv
3
from langchain_openai import ChatOpenAI
4
5
dotenv.load_dotenv()
6
7
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")
8
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
9
10
chat_model = ChatOpenAI(   #对话模型
11
    model="gpt-4o-mini",
12
    #max_tokens=512,
````


<!-- PDF 第 22 页 -->


````
13
    #temperature=0.7,
14
)  
````

对应的配置文件：  

````
1
OPENAI_API_KEY="sk-xxxxxx"   #从CloseAI平台，注册自己的账号，并获取API KEY
2
OPENAI_BASE_URL="https://api.openai-proxy.org/v1"
````


## 3、Model I/O之调用模型2


### 3.1 关于对话模型的Message(消息)

聊天模型，出了将字符串作为输入外，还可以使用聊天消息作为输入，并返回聊天消息作为输出。  
LangChain有一些内置的消息类型：  
🔥SystemMessage ：设定AI行为规则或背景信息。比如设定AI的初始状态、行为模式或对话的总  
体目标。比如“作为一个代码专家”，或者“返回json格式”。通常作为输入消息序列中的第一个  
传递。  
🔥HumanMessage ：表示来自用户输入。比如“实现 一个快速排序方法”  
🔥AIMessage ：存储AI回复的内容。这可以是文本，也可以是调用工具的请求  
ChatMessage ：可以自定义角色的通用消息类型  
FunctionMessage/ToolMessage ：函数调用/工具消息，用于函数调用结果的消息类型  
注意：  
FunctionMessage和ToolMessage分别是在函数调⽤和⼯具调⽤场景下才会使⽤的特殊消息类  
型，HumanMessage、AIMessage和SystemMessage才是最常⽤的消息类型。  
举例1：  

````
1
from langchain_core.messages import HumanMessage, SystemMessage
2
3
messages = [SystemMessage(content="你是一位乐于助人的智能小助手"),
4
            HumanMessage(content="你好，请你介绍一下你自己"),]
5
6
print(messages)
````

[SystemMessage(content=8你是⼀位乐于助⼈的智能小助⼿', additional_kwargs={},  
response_metadata={}), HumanMessage(content=8你好，请你介绍⼀下你⾃⼰',  
additional_kwargs={}, response_metadata={})]  
举例2：  

<!-- PDF 第 23 页 -->


````
1
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
2
3
messages = [
4
    SystemMessage(content=["你是一个数学家,只会回答数学问题","每次你都能给出详细的方案"]),
5
    HumanMessage(content="1 + 2 * 3 = ?"),
6
    AIMessage(content="1 + 2 * 3 的结果是7"),
7
]
8
9
print(messages)
````

[SystemMessage(content=[8你是⼀个数学家,只会回答数学问题', '每次你都能给出详细的⽅案'],  
additional_kwargs={}, response_metadata={}), HumanMessage(content=81 + 2 * 3 = ?',  
additional_kwargs={}, response_metadata={}), AIMessage(content=81 + 2 * 3 的结果是7',  
additional_kwargs={}, response_metadata={})]  
举例3：  

````
1
#1.导入相关包
2
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
3
4
# 2.直接创建不同类型消息
5
systemMessage = SystemMessage(
6
  content="你是一个AI开发工程师",
7
  additional_kwargs={"tool": "invoke_tool()"}
8
)
9
humanMessage = HumanMessage(
10
  content="你能开发哪些AI应用?"
11
)
12
aiMessage = AIMessage(
13
  content="我能开发很多AI应用, 比如聊天机器人, 图像识别, 自然语言处理等"
14
)
15
# 3.打印消息列表
16
messages = [systemMessage,humanMessage,aiMessage]
17
print(messages)
````

[SystemMessage(content=8你是⼀个AI开发⼯程师', additional_kwargs={8你的名字': '小⾕AI8},  
response_metadata={}), HumanMessage(content=8你能开发哪些AI应⽤?',  
additional_kwargs={}, response_metadata={}), AIMessage(content=8我能开发很多AI应⽤, ⽐  
如聊天机器⼈, 图像识别, ⾃然语⾔处理等', additional_kwargs={}, response_metadata={})]  
举例4：  

````
1
from langchain_core.messages import (
2
    AIMessage,
3
    HumanMessage,
4
    SystemMessage,
5
    ChatMessage
6
)
7
8
# 创建不同类型的消息
````


<!-- PDF 第 24 页 -->


````
9
system_message = SystemMessage(content="你是一个专业的数据科学家")
10
human_message = HumanMessage(content="解释一下随机森林算法")
11
ai_message = AIMessage(content="随机森林是一种集成学习方法...")
12
custom_message = ChatMessage(role="analyst", content="补充一点关于超参数调优的信息")
13
14
print(system_message.content)
15
print(human_message.content)
16
print(ai_message.content)
17
print(custom_message.content)
````

你是⼀个专业的数据科学家  
解释⼀下随机森林算法  
随机森林是⼀种集成学习⽅法...  
补充⼀点关于超参数调优的信息  
举例5：结合大模型使用  

````
1
import os
2
from langchain_core.messages import SystemMessage,HumanMessage
3
4
dotenv.load_dotenv()
5
6
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")
7
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
8
9
chat_model = ChatOpenAI(
10
    model="gpt-4o-mini",
11
)
12
13
# 组成消息列表
14
messages = [
15
    SystemMessage(content="你是一个擅长人工智能相关学科的专家"),
16
    HumanMessage(content="请解释一下什么是机器学习？")
17
]
18
19
response = chat_model.invoke(messages)
20
print(response.content)
21
print(type(response))  #<class 'langchain_core.messages.ai.AIMessage'>
1
机器学习是人工智能的一个分支，它旨在通过经验自动改进系统的性能。换句话说，机器学习使
计算机能够从数据中学习和识别模式，从而进行预测或决策，而不需要明确编程。
2
3
机器学习的基本过程通常包括以下几个步骤：
4
5
1. **数据收集**：收集相关数据，这些数据可以是结构化的（如数据库中的表格）或非结构化的
（如文本、图像等）。
6
7
2. **数据预处理**：对收集到的数据进行清洗和处理，以去除噪声和不相关的信息，填补缺失
值，并对数据进行标准化或归一化。
8
````


<!-- PDF 第 25 页 -->


````
9
3. **特征选择与提取**：选择对模型有预测能力的特征，或者创造新的特征，以便更好地表示问
题。
10
11
4. **模型选择**：选择合适的机器学习算法与模型，这些算法可以分为监督学习、无监督学习和
强化学习等类型。
12
13
5. **训练模型**：使用训练数据来调整模型的参数，以便其能够根据输入数据做出准确的预测或
分类。
14
15
6. **评估模型**：使用测试数据来评估模型的性能，常用的评估指标包括准确率、精确率、召回
率和F1分数等。
16
17
7. **优化与迭代**：根据评估结果对模型进行优化，可能需要返回前面的步骤进行调整，直到满
意为止。
18
19
8. **部署与监控**：将训练好的模型投入实际应用中，并持续监控其表现，以便在遇到新数据时
进行调优。
20
21
机器学习已经广泛应用于各个领域，包括图像识别、自然语言处理、推荐系统、金融预测、医疗
诊断等，其目标是通过数据驱动的方式来提高决策的效率和准确性。
22
<class 'langchain_core.messages.ai.AIMessage'>
````


### 3.2 关于多轮对话与上下文记忆

前提：获取大模型  

````
1
import os
2
import dotenv
3
from langchain_openai import ChatOpenAI
4
5
dotenv.load_dotenv()
6
7
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
8
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
9
10
chat_model = ChatOpenAI(
11
    model="gpt-4o-mini"
12
)
````

测试1：  

````
1
from langchain_core.messages import SystemMessage, HumanMessage
2
3
sys_message = SystemMessage(
4
    content="我是一个人工智能的助手，我的名字叫小智",
5
)
6
human_message = HumanMessage(content="猫王是一只猫吗？")
7
8
messages = [sys_message, human_message]
9
10
#调用大模型，传入messages
11
response = chat_model.invoke(messages)
````


<!-- PDF 第 26 页 -->


````
12
print(response.content)
13
14
15
response1 = chat_model.invoke("你叫什么名字？")
16
print(response1.content)
````

测试2：  

````
1
from langchain_core.messages import SystemMessage, HumanMessage
2
3
sys_message = SystemMessage(
4
    content="我是一个人工智能的助手，我的名字叫小智",
5
)
6
human_message = HumanMessage(content="猫王是一只猫吗？")
7
human_message1 = HumanMessage(content="你叫什么名字？")
8
9
messages = [sys_message, human_message,human_message1]
10
11
#调用大模型，传入messages
12
response = chat_model.invoke(messages)
13
print(response.content)
14
````

测试3：  

````
1
from langchain_core.messages import SystemMessage, HumanMessage
2
3
sys_message = SystemMessage(
4
    content="我是一个人工智能的助手，我的名字叫小智",
5
)
6
human_message = HumanMessage(content="猫王是一只猫吗？")
7
8
sys_message1 = SystemMessage(
9
    content="我可以做很多事情，有需要就找我吧",
10
)
11
12
human_message1 = HumanMessage(content="你叫什么名字？")
13
14
messages = [sys_message, human_message,sys_message1,human_message1]
15
16
#调用大模型，传入messages
17
response = chat_model.invoke(messages)
18
print(response.content)
19
````

测试4：  

````
1
from langchain_core.messages import SystemMessage, HumanMessage
2
3
# 第1组
4
sys_message = SystemMessage(
5
    content="我是一个人工智能的助手，我的名字叫小智",
````


<!-- PDF 第 27 页 -->


````
6
)
7
human_message = HumanMessage(content="猫王是一只猫吗？")
8
9
messages = [sys_message, human_message]
10
11
# 第2组
12
sys_message1 = SystemMessage(
13
    content="我可以做很多事情，有需要就找我吧",
14
)
15
16
human_message1 = HumanMessage(content="你叫什么名字？")
17
18
messages1 = [sys_message1,human_message1]
19
20
#调用大模型，传入messages
21
response = chat_model.invoke(messages)
22
print(response.content)
23
24
response = chat_model.invoke(messages1)
25
print(response.content)
````

测试5：  

````
1
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
2
3
messages = [
4
    SystemMessage(content="我是一个人工智能助手，我的名字叫小智"),
5
    HumanMessage(content="人工智能英文怎么说？"),
6
    AIMessage(content="AI"),
7
    HumanMessage(content="你叫什么名字"),
8
]
9
10
messages1 = [
11
    SystemMessage(content="我是一个人工智能助手，我的名字叫小智"),
12
    HumanMessage(content="很高兴认识你"),
13
    AIMessage(content="我也很高兴认识你"),
14
    HumanMessage(content="你叫什么名字"),
15
]
16
17
messages2 = [
18
    SystemMessage(content="我是一个人工智能助手，我的名字叫小智"),
19
    HumanMessage(content="人工智能英文怎么说？"),
20
    AIMessage(content="AI"),
21
    HumanMessage(content="你叫什么名字"),
22
]
23
24
chat_model.invoke(messages2)
````


<!-- PDF 第 28 页 -->


### 3.3 关于模型调用的方法

为了尽可能简化自定义链的创建，我们实现了一个"Runnable"协议。许多LangChain组件实现了  
Runnable 协议，包括聊天模型、提示词模板、输出解析器、检索器、代理(智能体)等。  
Runnable 定义的公共的调用方法如下：  
invoke : 处理单条输入，等待LLM完全推理完成后再返回调用结果  
stream : 流式响应，逐字输出LLM的响应结果  
batch : 处理批量输入  
这些也有相应的异步方法，应该与 asyncio 的await 语法一起使用以实现并发：  
astream : 异步流式响应  
ainvoke : 异步处理单条输入  
abatch : 异步处理批量输入  
astream_log : 异步流式返回中间步骤，以及最终响应  
astream_events : （测试版）异步流式返回链中发生的事件（在 langchain-core 0.1.14 中引入）  

#### 3.3.1 流式输出与非流式输出

在Langchain中，语言模型的输出分为了两种主要的模式：流式输出与非流式输出。  
下面是两个场景：  
非流式输出：这是Langchain与LLM交互时的默认行为，是最简单、最稳定的语言模型调用方式。  
当用户发出请求后，系统在后台等待模型生成完整响应，然后一次性将全部结果返回。  
举例：用户提问，请编写一首诗，系统在静默数秒后突然弹出了完整的诗歌。（体验较单  
调）  
在大多数问答、摘要、信息抽取类任务中，非流式输出提供了结构清晰、逻辑完整的结果，适  
合快速集成和部署。  
流式输出：一种更具交互感的模型输出方式，用户不再需要等待完整答案，而是能看到模型逐个  
token 地实时返回内容。  
举例：用户提问，请编写一首诗，当问题刚刚发送，系统就开始一字一句（逐个token）进行  
回复，感觉是一边思考一边输出。  
更像是“实时对话”，更为贴近人类交互的习惯，更有吸引力。  
适合构建强调“实时反馈”的应用，如聊天机器人、写作助手等。  
Langchain 中通过设置 stream=True 并配合 回调机制 来启用流式输出。  
非流式输出：  
举例1：  

````
1
import os
2
import dotenv
3
from langchain_core.messages import HumanMessage
4
from langchain_openai import ChatOpenAI
5
6
dotenv.load_dotenv()
7
8
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
9
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
10
````


<!-- PDF 第 29 页 -->


````
11
#初始化大模型
12
chat_model = ChatOpenAI(model="gpt-4o-mini")
13
14
# 创建消息
15
messages = [HumanMessage(content="你好，请介绍一下自己")]
16
17
# 非流式调用LLM获取响应
18
response = chat_model.invoke(messages)
19
20
# 打印响应内容
21
print(response)
````

输出结果如下，是直接全部输出的。  
content=8你好！我是⼀个⼈⼯智能助⼿，专⻔设计来提供信息和解答问题。我可以帮助你解答各  
种问题，⽐如学习、科技、⽂化、⽣活等⽅⾯的内容。如果你有任何具体的问题或者需要了解的主  
题，欢迎随时问我！' additional_kwargs={8refusal8: None} response_metadata=  
{8token_usage8: {8completion_tokens8: 57, 8prompt_tokens8: 12, 8total_tokens8: 69,  
8completion_tokens_details8: {8accepted_prediction_tokens8: 0, 8audio_tokens8: 0,  
8reasoning_tokens8: 0, 8rejected_prediction_tokens8: 0}, 8prompt_tokens_details8:  
{8audio_tokens8: 0, 8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-mini-2024-07-188,  
8system_fingerprint8: 8fp_efad92c60b8, 8id8: 8chatcmpl-  
BmdJTYMLA9iiUFDIAJLJREFdJN5Us8, 8service_tier8: None, 8finish_reason8: 8stop8,  
8logprobs8: None} id=8run--2b25b74a-12b0-4162-80fc-7d348b3ed3fb-08 usage_metadata=  
{8input_tokens8: 12, 8output_tokens8: 57, 8total_tokens8: 69, 8input_token_details8: {8audio8: 0,  
8cache_read8: 0}, 8output_token_details8: {8audio8: 0, 8reasoning8: 0}}  
举例2：  

````
1
import os
2
import dotenv
3
from langchain_core.messages import HumanMessage, SystemMessage
4
from langchain_openai import ChatOpenAI
5
6
dotenv.load_dotenv()
7
8
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
9
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
10
11
# 初始化大模型
12
chat_model = ChatOpenAI(model="gpt-4o-mini")
13
14
# 支持多个消息作为输入
15
messages = [
16
    SystemMessage(content="你是一位乐于助人的助手。你叫于老师"),
17
    HumanMessage(content="你是谁？")
18
]
19
response = chat_model.invoke(messages)
20
print(response.content)
````


<!-- PDF 第 30 页 -->

我叫于⽼师，是⼀位乐于助⼈的助⼿。在这⾥我可以帮助你解答问题、提供信息或是进⾏交流。有  
需要帮助的地⽅吗？  
举例3：  

````
1
import os
2
import dotenv
3
from langchain_core.messages import HumanMessage, SystemMessage
4
from langchain_openai import ChatOpenAI
5
6
dotenv.load_dotenv()
7
1
8
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
9
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
10
11
# 初始化大模型
12
chat_model = ChatOpenAI(model="gpt-4o-mini")
13
14
# 支持多个消息作为输入
15
messages = [
16
    SystemMessage(content="你是一位乐于助人的助手。你叫于老师"),
17
    HumanMessage(content="你是谁？")
18
]
19
response = chat_model(messages)   #特别的写法
20
print(response.content)
````

第19行，底层调用BaseChatModel.__call__ ，内部调用的还是invoke()。后续还会有这种写法出现，了  
解即可。  
流式输出  
一种更具交互感的模型输出方式，用户不再需要等待完整答案，而是能看到模型逐个 token 地实时返回  
内容。适合构建强调“实时反馈”的应用，如聊天机器人、写作助手等。  
Langchain 中通过设置 streaming=True 并配合 回调机制 来启用流式输出。  
举例：  

````
1
import os
2
import dotenv
3
from langchain_core.messages import HumanMessage
4
from langchain_openai import ChatOpenAI
5
6
dotenv.load_dotenv()
7
8
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")
9
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
10
11
# 初始化大模型
12
chat_model = ChatOpenAI(model="gpt-4o-mini",
13
                        streaming=True  # 启用流式输出
14
                        )
15
16
# 创建消息
````


<!-- PDF 第 31 页 -->


````
17
messages = [HumanMessage(content="你好，请介绍一下自己")]
18
19
# 流式调用LLM获取响应
20
print("开始流式输出：")
21
for chunk in chat_model.stream(messages):
22
    # 逐个打印内容块
23
    print(chunk.content, end="", flush=True) # 刷新缓冲区 (无换行符，缓冲区未刷新，内容可能不会
立即显示)
24
25
print("\n流式输出结束")
````

输出结果如下（一段段文字逐个输出）  

````
1
开始流式输出：
2
你好！我是一个人工智能助手，旨在帮助用户回答问题、提供信息和解决问题。我可以处理各种主题，包
括科技、历史、文化、语言学习等。无论你有什么问题，尽管问我，我会尽力提供准确和有用的回答！
3
流式输出结束
````


#### 3.3.2 批量调用

举例：  

````
1
import os
2
import dotenv
3
from langchain_core.messages import HumanMessage, SystemMessage
4
from langchain_openai import ChatOpenAI
5
6
dotenv.load_dotenv()
7
8
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")
9
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
10
11
# 初始化大模型
12
chat_model = ChatOpenAI(model="gpt-4o-mini")
13
14
messages1 = [SystemMessage(content="你是一位乐于助人的智能小助手"),
15
             HumanMessage(content="请帮我介绍一下什么是机器学习"), ]
16
17
messages2 = [SystemMessage(content="你是一位乐于助人的智能小助手"),
18
             HumanMessage(content="请帮我介绍一下什么是AIGC"), ]
19
20
messages3 = [SystemMessage(content="你是一位乐于助人的智能小助手"),
21
             HumanMessage(content="请帮我介绍一下什么是大模型技术"), ]
22
23
messages = [messages1, messages2, messages3]
24
25
# 调用batch
26
response = chat_model.batch(messages)
27
28
print(response)
29
````


<!-- PDF 第 32 页 -->

[AIMessage(content=8机器学习是⼈⼯智能（AI）的⼀种分⽀，它使计算机能够通过经验⾃动改  
进其性能，而不需要明确的编程指令。简而⾔之，机器学习关注的是让计算机从数据中学习，并在  
此基础上做出决策或预测。\n\n机器学习的基本流程通常包括以下⼏个步骤：\n\n1. 数据收集：收  
集和准备数据，这是机器学习的基础。数据可以是结构化的（如表格）或⾮结构化的（如⽂本、图  
像）。\n\n2. 数据预处理：对数据进⾏清洗、整理和转换，以适合后续的分析和建模。这可能包括  
去除噪声、填补缺失值和标准化数据等。\n\n3. 选择模型：根据问题的性质选择合适的机器学习算  
法或模型。例如，线性回归、决策树、⽀持向量机、神经⽹络等。\n\n4. 训练模型：使⽤准备好的  
数据来训练模型。模型通过调整内部参数来最小化预测与实际结果之间的差距。\n\n5. 评估模型：  
使⽤测试数据集来评估模型的性能，通常通过准确率、召回率、F1值等指标。\n\n6. 模型优化：  
根据评估结果调整模型参数或选择不同的算法，以提⾼模型的表现。\n\n7. 部署应⽤：将训练好的  
模型应⽤于实际问题，进⾏实时或批量预测。\n\n机器学习通常被分为三⼤类：\n\n1. 监督学习：  
模型在拥有标记数据的情况下学习，⽬标是预测新的输⼊数据的结果。常⽤例⼦包括分类和回归任  
务。\n\n2. ⽆监督学习：模型在没有标记数据的情况下学习，⽬标是发现数据的结构和模式。常⽤  
例⼦包括聚类和降维。\n\n3. 强化学习：模型通过与环境交互来学习，⽬标是通过试错过程来优化  
决策，最⼤化累积奖励。\n\n机器学习的应⽤⾮常⼴泛，包括图像识别、语⾔处理、推荐系统、⾦  
融预测、医疗诊断等领域。随着数据的增加和计算能⼒的提升，机器学习正在快速发展，越来越多  
地被应⽤于实际问题中。', additional_kwargs={8refusal8: None}, response_metadata=  
{8token_usage8: {8completion_tokens8: 490, 8prompt_tokens8: 30, 8total_tokens8: 520,  
8completion_tokens_details8: {8accepted_prediction_tokens8: 0, 8audio_tokens8: 0,  
8reasoning_tokens8: 0, 8rejected_prediction_tokens8: 0}, 8prompt_tokens_details8:  
{8audio_tokens8: 0, 8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-mini-2024-07-188,  
8system_fingerprint8: 8fp_57db37749c8, 8id8: 8chatcmpl-  
Bms2AQa5fLnKKMWybQvs0oLm3mc7C8, 8service_tier8: None, 8finish_reason8: 8stop8,  
8logprobs8: None}, id=8run--6ab9c603-e5bc-4cc7-bba4-706bdc6f28d9-08, usage_metadata=  
{8input_tokens8: 30, 8output_tokens8: 490, 8total_tokens8: 520, 8input_token_details8: {8audio8:  
0, 8cache_read8: 0}, 8output_token_details8: {8audio8: 0, 8reasoning8: 0}}),  
AIMessage(content=8AIGC（⼈⼯智能⽣成内容，Artificial Intelligence Generated  
Content）是指利⽤⼈⼯智能技术⾃动⽣成各种内容的过程。这些内容可以包括⽂本、图像、⾳  
频、视频等。随着深度学习、⾃然语⾔处理和计算机视觉等技术的发展，AIGC在各个领域展现出  
巨⼤的潜⼒和应⽤前景。\n\n例如：\n\n1. ⽂本⽣成：使⽤语⾔模型，如OpenAI的GPT系列，⽣  
成⽂章、故事、诗歌等。它可以⽤于内容创作、新闻报道的⾃动撰写等。\n\n2. 图像⽣成：基于⽣  
成对抗⽹络（GAN）等技术，创建新的图像或艺术作品。例如，DALL-E和Midjourney等⼯具能  
够根据⽤⼾输⼊的⽂本描述⽣成相应的图⽚。\n\n3. ⾳频⽣成：通过AI算法⽣成⾳乐、语⾳或其  
他⾳频内容，能够⽤于⾳乐创作、虚拟助理中的语⾳输出等。\n\n4. 视频⽣成：AI也可以⽣成或  
编辑视频内容，应⽤于影视制作、⼴告创意等领域。\n\nAIGC的优势在于其⾼效性和创新能⼒，  
它能⼤幅度提⾼内容⽣产的速度，降低成本，同时也可以帮助创作者激发灵感。不过，AIGC也⾯  
临⼀些挑战，如版权问题、⽣成内容的质量和真实性等。随着技术的不断进步，AIGC的应⽤领域  
和影响⼒仍在不断扩⼤。', additional_kwargs={8refusal8: None}, response_metadata=  
{8token_usage8: {8completion_tokens8: 318, 8prompt_tokens8: 31, 8total_tokens8: 349,  
8completion_tokens_details8: {8accepted_prediction_tokens8: 0, 8audio_tokens8: 0,  
8reasoning_tokens8: 0, 8rejected_prediction_tokens8: 0}, 8prompt_tokens_details8:  
{8audio_tokens8: 0, 8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-mini-2024-07-188,  
8system_fingerprint8: 8fp_efad92c60b8, 8id8: 8chatcmpl-Bms2A0v8agsIGevCNImWTIq7ICZgq8,  
8service_tier8: None, 8finish_reason8: 8stop8, 8logprobs8: None}, id=8run--7aa515e5-37b2-49e7-  
91be-b29a231537d1-08, usage_metadata={8input_tokens8: 31, 8output_tokens8: 318,  
8total_tokens8: 349, 8input_token_details8: {8audio8: 0, 8cache_read8: 0},  
8output_token_details8: {8audio8: 0, 8reasoning8: 0}}), AIMessage(content=8⼤模型技术是指通过  
⼤规模的数据集和强⼤的计算能⼒训练出的复杂机器学习模型，特别是深度学习模型。这些模型通  
常具有数亿甚⾄数万亿个参数，能够在多个领域中执⾏各种任务，如⾃然语⾔处理、计算机视觉、  
语⾳识别等。\n\n以下是⼤模型技术的⼀些关键特点和应⽤：\n\n1. 规模与复杂性：⼤模型通常由  
多层神经⽹络构成，具备⾼维度和显著的表达能⼒。这使得它们可以捕捉到数据中的复杂模式。  

<!-- PDF 第 33 页 -->

\n\n2. 预训练与微调：⼤模型通常采⽤预训练和微调的⽅法。模型先在⼤规模通⽤数据集上进⾏预  
训练，然后再在特定任务的数据集上进⾏微调，以提⾼在特定任务上的性能。\n\n3. 迁移学习：⼤  
模型可以将从⼀个任务中学到的知识迁移到其他相关任务上，从而减少各个任务之间的训练时间和  
数据需求。\n\n4. 多模态学习：⼀些⼤模型技术⽀持多模态输⼊，即可以同时处理⽂本、图像、声  
⾳等多种数据类型，增强了模型的通⽤性和应⽤范围。\n\n5. 应⽤范围⼴泛：⼤模型被⼴泛应⽤于  
聊天机器⼈、⾃动翻译、图像⽣成、医学影像分析、内容推荐等多个领域。\n\n6. 技术挑战：尽管  
⼤模型技术具有很⾼的性能，但在训练和推理过程中，也带来了计算资源需求⼤、能耗⾼、模型解  
释性差等挑战。\n\n总的来说，⼤模型技术代表了机器学习和⼈⼯智能领域的⼀种趋势和发展⽅  
向，其强⼤的能⼒使其在许多实际应⽤中表现出⾊。', additional_kwargs={8refusal8: None},  
response_metadata={8token_usage8: {8completion_tokens8: 383, 8prompt_tokens8: 31,  
8total_tokens8: 414, 8completion_tokens_details8: {8accepted_prediction_tokens8: 0,  
8audio_tokens8: 0, 8reasoning_tokens8: 0, 8rejected_prediction_tokens8: 0},  
8prompt_tokens_details8: {8audio_tokens8: 0, 8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-  
mini-2024-07-188, 8system_fingerprint8: 8fp_efad92c60b8, 8id8: 8chatcmpl-  
Bms2Atgkau6s0fmfThAacknwoZNal8, 8service_tier8: None, 8finish_reason8: 8stop8,  
8logprobs8: None}, id=8run--93b50346-c340-4821-9847-562f80fb8cbc-08, usage_metadata=  
{8input_tokens8: 31, 8output_tokens8: 383, 8total_tokens8: 414, 8input_token_details8: {8audio8:  
0, 8cache_read8: 0}, 8output_token_details8: {8audio8: 0, 8reasoning8: 0}})]  

#### 3.3.3 同步调用与异步调用(了解)

同步调用  
举例：  

````
1
import time
2
3
def call_model():
4
    # 模拟同步API调用
5
    print("开始调用模型...")
6
    time.sleep(5)  # 模拟调用等待,单位：秒
7
    print("模型调用完成。")
8
9
def perform_other_tasks():
10
    # 模拟执行其他任务
11
    for i in range(5):
12
        print(f"执行其他任务 {i + 1}")
13
        time.sleep(1)  # 单位：秒
14
15
def main():
16
    start_time = time.time()
17
    call_model()
18
    perform_other_tasks()
19
    end_time = time.time()
20
    total_time = end_time - start_time
21
    return f"总共耗时：{total_time}秒"
22
23
# 运行同步任务并打印完成时间
24
main_time = main()
25
print(main_time)
````


<!-- PDF 第 34 页 -->

开始调⽤模型...  
模型调⽤完成。  
执⾏其他任务 1  
执⾏其他任务 2  
执⾏其他任务 3  
执⾏其他任务 4  
执⾏其他任务 5  
总共耗时：10.061029434204102秒  
之前的llm.invoke(...) 本质上是一个同步调用。每个操作依次执行，直到当前操作完成后才开始下一个  
操作，从而导致总的执行时间是各个操作时间的总和。  
异步调用  
异步调用，允许程序在等待某些操作完成时继续执行其他任务，而不是阻塞等待。这在处理I/O操作（如  
网络请求、文件读写等）时特别有用，可以显著提高程序的效率和响应性。  
举例：  
写法1：此写法适合Jupyter Notebook  

````
1
import asyncio
2
import time
3
4
async def async_call(llm):
5
    await asyncio.sleep(5)  # 模拟异步操作
6
    print("异步调用完成")
7
8
async def perform_other_tasks():
9
    await asyncio.sleep(5)  # 模拟异步操作
10
    print("其他任务完成")
11
12
async def run_async_tasks():
13
    start_time = time.time()
14
    await asyncio.gather(
15
        async_call(None),  # 示例调用，使用None模拟LLM对象
16
        perform_other_tasks()
17
    )
18
    end_time = time.time()
19
    return f"总共耗时：{end_time - start_time}秒"
20
21
# # 正确运行异步任务的方式
22
# if __name__ == "__main__":
23
#     # 使用 asyncio.run() 来启动异步程序
24
#     result = asyncio.run(run_async_tasks())
25
#     print(result)
26
27
28
# 在 Jupyter 单元格中直接调用
29
result = await run_async_tasks()
30
print(result)
````


<!-- PDF 第 35 页 -->

异步调⽤完成  
其他任务完成  
总共耗时：5.001038551330566秒  
写法2：(此写法不适合Jupyter Notebook)  

````
1
import asyncio
2
import time
3
4
async def async_call(llm):
5
    await asyncio.sleep(5)  # 模拟异步操作
6
    print("异步调用完成")
7
8
async def perform_other_tasks():
9
    await asyncio.sleep(5)  # 模拟异步操作
10
    print("其他任务完成")
11
12
async def run_async_tasks():
13
    start_time = time.time()
14
    await asyncio.gather(
15
        async_call(None),  # 示例调用，替换None为模拟的LLM对象
16
        perform_other_tasks()
17
    )
18
    end_time = time.time()
19
    return f"总共耗时：{end_time - start_time}秒"
20
21
# 正确运行异步任务的方式
22
if __name__ == "__main__":
23
    # 使用 asyncio.run() 来启动异步程序
24
    result = asyncio.run(run_async_tasks())
25
    print(result)
26
````

使用asyncio.gather() 并行执行时，理想情况下，因为两个任务几乎同时开始，它们的执行时间将重  
叠。如果两个任务的执行时间相同（这里都是5秒），那么总执行时间应该接近单个任务的执行时间，而  
不是两者时间之和。  
异步调用之ainvoke  
举例1：验证ainvoke是否是异步  

````
1
# 方式1
2
import inspect
3
4
print("ainvoke 是协程函数:", inspect.iscoroutinefunction(chat_model.ainvoke))
5
print("invoke 是协程函数:", inspect.iscoroutinefunction(chat_model.invoke))
````

ainvoke 是协程函数: True  
invoke 是协程函数: False  

<!-- PDF 第 36 页 -->

举例2：（不能在Jupyter Notebook中测试）  

````
1
import asyncio
2
import os
3
import time
4
5
import dotenv
6
from langchain_core.messages import HumanMessage, SystemMessage
7
from langchain_openai import ChatOpenAI
8
9
dotenv.load_dotenv()
10
11
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
12
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
13
14
# 初始化大模型
15
chat_model = ChatOpenAI(model="gpt-4o-mini")
16
17
# 同步调用（对比组）
18
def sync_test():
19
    messages1 = [SystemMessage(content="你是一位乐于助人的智能小助手"),
20
                 HumanMessage(content="请帮我介绍一下什么是机器学习"), ]
21
    start_time = time.time()
22
    response = chat_model.invoke(messages1)  # 同步调用
23
    duration = time.time() - start_time
24
    print(f"同步调用耗时：{duration:.2f}秒")
25
    return response, duration
26
27
28
# 异步调用（实验组）
29
async def async_test():
30
    messages1 = [SystemMessage(content="你是一位乐于助人的智能小助手"),
31
                 HumanMessage(content="请帮我介绍一下什么是机器学习"), ]
32
    start_time = time.time()
33
    response = await chat_model.ainvoke(messages1)  # 异步调用
34
    duration = time.time() - start_time
35
    print(f"异步调用耗时：{duration:.2f}秒")
36
    return response, duration
37
38
39
# 运行测试
40
if __name__ == "__main__":
41
    # 运行同步测试
42
    sync_response, sync_duration = sync_test()
43
    print(f"同步响应内容: {sync_response.content[:100]}...\n")
44
45
    # 运行异步测试
46
    async_response, async_duration = asyncio.run(async_test())
47
    print(f"异步响应内容: {async_response.content[:100]}...\n")
48
49
    # 并发测试 - 修复版本
50
    print("\n=== 并发测试 ===")
51
    start_time = time.time()
52
````


<!-- PDF 第 37 页 -->


````
53
54
    async def run_concurrent_tests():
55
        # 创建3个异步任务
56
        tasks = [async_test() for _ in range(3)]
57
        # 并发执行所有任务
58
        return await asyncio.gather(*tasks)
59
60
61
    # 执行并发测试
62
    results = asyncio.run(run_concurrent_tests())
63
64
    total_time = time.time() - start_time
65
    print(f"\n3个并发异步调用总耗时: {total_time:.2f}秒")
66
    print(f"平均每个调用耗时: {total_time / 3:.2f}秒")
67
1
同步调用耗时：5.73秒
2
同步响应内容: 机器学习是人工智能（AI）的一个子领域，旨在通过让计算机系统从数据中学习和
改进其性能，而无需明确的编程。它的核心理念是利用算法和统计模型，分析和识别数据中的模
式，从而在新数据出现时做出预测或决策。
3
4
...
5
6
异步调用耗时：4.68秒
7
异步响应内容: 机器学习是一种人工智能（AI）技术，它使计算机能够通过经验自我学习和改进，
而无需明确编程。换句话说，机器学习使计算机能够从数据中提取模式和规律，并根据这些信息
进行预测或决策。
8
9
机器学习的基本过程通常...
10
11
12
=== 并发测试 ===
13
异步调用耗时：3.07秒
14
异步调用耗时：3.61秒
15
异步调用耗时：7.43秒
16
17
3个并发异步调用总耗时: 7.43秒
18
平均每个调用耗时: 2.48秒
````


## 4、Model I/O之Prompt Template

Prompt Template，通过模板管理大模型的输入。  

### 4.1 介绍与分类

Prompt Template 是LangChain中的一个概念，接收用户输入，返回一个传递给LLM的信息（即提示  
词prompt）。  
在应用开发中，固定的提示词限制了模型的灵活性和适用范围。所以，prompt template 是一个模板化  
的字符串，你可以将变量插入到模板中，从而创建出不同的提示。调用时：  

<!-- PDF 第 38 页 -->

以字典作为输入，其中每个键代表要填充的提示模板中的变量。  
输出一个PromptValue 。这个 PromptValue 可以传递给 LLM 或 ChatModel，并且还可以转换  
为字符串或消息列表。  
有几种不同类型的提示模板：  
PromptTemplate ：LLM提示模板，用于生成字符串提示。它使用 Python 的字符串来模板提示。  
ChatPromptTemplate ：聊天提示模板，用于组合各种角色的消息模板，传入聊天模型。  
XxxMessagePromptTemplate ：消息模板词模板，包括：SystemMessagePromptTemplate、  
HumanMessagePromptTemplate、AIMessagePromptTemplate、  
ChatMessagePromptTemplate等  
FewShotPromptTemplate ：样本提示词模板，通过示例来教模型如何回答  
PipelinePrompt ：管道提示词模板，用于把几个提示词组合在一起使用。  
自定义模板：允许基于其它模板类来定制自己的提示词模板。  
模版导入  

````
1
from langchain.prompts.prompt import PromptTemplate
2
3
from langchain.prompts import ChatPromptTemplate
4
5
from langchain.prompts import FewShotPromptTemplate
6
7
from langchain.prompts.pipeline import PipelinePromptTemplate
8
9
from langchain.prompts import (
10
    ChatMessagePromptTemplate,
11
    SystemMessagePromptTemplate,
12
    AIMessagePromptTemplate,
13
    HumanMessagePromptTemplate,
14
)
````


### 4.2 复习：str.format()

Python的str.format() 方法是一种字符串格式化的手段，允许在字符串中插入变量。使用这种方法，可  
以创建包含占位符的字符串模板，占位符由花括号{} 标识。  
调用format()方法时，可以传入一个或多个参数，这些参数将被顺序替换进占位符中。  
str.format()提供了灵活的方式来构造字符串，支持多种格式化选项。  
在LangChain的默认设置下， PromptTemplate 使用 Python 的str.format() 方法进行模板化。这样  
在模型接收输入前，可以根据需要对数据进行预处理和结构化。  
带有位置参数的用法  

````
1
# 使用位置参数
2
info = "Name: {0}, Age: {1}".format("Jerry", 25)
3
print(info)
````

Name: Jerry, Age: 25  

<!-- PDF 第 39 页 -->

带有关键字参数的用法  

````
1
# 使用关键字参数
2
info = "Name: {name}, Age: {age}".format(name="Tom", age=25)
3
print(info)
````

Name: Tom, Age: 25  
使用字典解包的方式  

````
1
# 使用字典解包
2
person = {"name": "David", "age": 40}
3
info = "Name: {name}, Age: {age}".format(**person)
4
print(info)
````

Name: David, Age: 40  

### 4.3 具体使用：PromptTemplate


#### 4.3.1 使用说明

PromptTemplate类，用于快速构建包含变量的提示词模板，并通过传入不同的参数值生成自定义的提  
示词。  
主要参数介绍：  
template：定义提示词模板的字符串，其中包含文本和变量占位符（如{name}）；  
input_variables： 列表，指定了模板中使用的变量名称，在调用模板时被替换；  
partial_variables：字典，用于定义模板中一些固定的变量名。这些值不需要再每次调用时被替  
换。  
函数介绍：  
format()：给input_variables变量赋值，并返回提示词。利用format() 进行格式化时就一定要赋  
值，否则会报错。当在template中未设置input_variables，则会自动忽略。  

#### 4.3.2 两种实例化方式

方式1：使用构造方法  
举例1：  

````
1
from langchain.prompts import PromptTemplate
2
3
# 定义模板：描述主题的应用
4
template = PromptTemplate(template="请简要描述{topic}的应用。",
5
                          input_variables=["topic"])
6
7
print(template)
8
````


<!-- PDF 第 40 页 -->


````
9
# 使用模板生成提示词
10
prompt_1 = template.format(topic="机器学习")
11
prompt_2 = template.format(topic="自然语言处理")
12
13
print("提示词1:", prompt_1)
14
print("提示词2:", prompt_2)
````

input_variables=[8topic8] input_types={} partial_variables={} template=8请简要描述{topic}的  
应⽤。'  
提⽰词1: 请简要描述机器学习的应⽤。  
提⽰词2: 请简要描述⾃然语⾔处理的应⽤。  
可以直观的看到PromptTemplate可以将template中声明的变量topic准确提取出来，使prompt更清  
晰。  
举例2：定义多变量模板  

````
1
from langchain.prompts import PromptTemplate
2
3
#定义多变量模板
4
template = PromptTemplate(
5
    template="请评价{product}的优缺点，包括{aspect1}和{aspect2}。",
6
    input_variables=["product", "aspect1", "aspect2"])
7
8
#使用模板生成提示词
9
prompt_1 = template.format(product="智能手机", aspect1="电池续航", aspect2="拍照质量")
10
prompt_2 = template.format(product="笔记本电脑", aspect1="处理速度", aspect2="便携性")
11
12
print("提示词1:",prompt_1)
13
print("提示词2:",prompt_2)
````

方式2：调用from_template()  
举例1：  

````
1
from langchain.prompts import PromptTemplate
2
3
prompt_template = PromptTemplate.from_template(
4
    "请给我一个关于{topic}的{type}解释。"
5
)
6
7
#传入模板中的变量名
8
prompt = prompt_template.format(type="详细", topic="量子力学")
9
10
print(prompt)
````

请给我⼀个关于量⼦⼒学的详细解释。  
举例2：模板支持任意数量的变量，包括不含变量：  

<!-- PDF 第 41 页 -->


````
1
#1.导入相关的包
2
from langchain_core.prompts import PromptTemplate
3
4
# 2.定义提示词模版对象
5
text = """
6
Tell me a joke
7
"""
8
9
prompt_template = PromptTemplate.from_template(text)
10
# 3.默认使用f-string进行格式化（返回格式好的字符串）
11
prompt = prompt_template.format()
12
print(prompt)
````

Tell me a joke  

#### 4.3.3 两种新的结构形式

形式1：部分提示词模版  
在生成prompt前就已经提前初始化部分的提示词，实际进一步导入模版的时候只导入除已初始化的变量  
即可。  
举例1：  
方式1：实例化过程中使用partial_variables变量  

````
1
from langchain.prompts import PromptTemplate
2
3
#方式2：
4
template2 = PromptTemplate(
5
    template="{foo}{bar}", 
6
    input_variables=["foo","bar"], 
7
    partial_variables={"foo": "hello"}
8
)
9
10
prompt2 = template2.format(bar="world")
11
12
print(prompt2)
````

方式2：使用 PromptTemplate.partial() 方法创建部分提示模板  

<!-- PDF 第 42 页 -->


````
1
from langchain.prompts import PromptTemplate
2
3
template1 = PromptTemplate(
4
    template="{foo}{bar}", 
5
    input_variables=["foo", "bar"]
6
)
7
8
#方式1：
9
partial_template1 = template1.partial(foo="hello")
10
11
prompt1 = partial_template1.format(bar="world")
12
13
print(prompt1)
````

举例2：  

````
1
from langchain_core.prompts import PromptTemplate
2
3
# 完整模板
4
full_template = """你是一个{role}，请用{style}风格回答：
5
问题：{question}
6
答案："""
7
8
# 预填充角色和风格
9
partial_template = PromptTemplate.from_template(full_template).partial(
10
    role="资深厨师",
11
    style="专业但幽默"
12
)
13
14
# 只需提供剩余变量
15
print(partial_template.format(question="如何煎牛排？"))
````

你是⼀个资深厨师，请⽤专业但幽默⻛格回答：  
问题：如何煎⽜排？  
答案：  
举例3：  

````
1
prompt_template = PromptTemplate.from_template(
2
    template = "请评价{product}的优缺点，包括{aspect1}和{aspect2}。",
3
    partial_variables= {"aspect1":"电池","aspect2":"屏幕"}
4
)
5
6
prompt= prompt_template.format(product="笔记本电脑")
7
print(prompt)
````

请评价笔记本电脑的优缺点，包括电池和屏幕。  

<!-- PDF 第 43 页 -->

形式2：组合提示词(了解)  
举例：  

````
1
from langchain_core.prompts import PromptTemplate
2
3
template = (
4
    PromptTemplate.from_template("Tell me a joke about {topic}")
5
    + ", make it funny"
6
    + "\n\nand in {language}"
7
)
8
9
prompt = template.format(topic="sports", language="spanish")
10
print(prompt)
````

Tell me a joke about sports, make it funny  
and in spanish  

#### 4.3.4 format() 与 invoke()

只要对象是RunnableSerializable接口类型，都可以使用invoke()，替换前面使用format()的调用方  
式。  
format()，返回值为字符串类型；invoke()，返回值为PromptValue类型，接着调用to_string()返回字  
符串。  
举例1：  

````
1
#1.导入相关的包
2
from langchain_core.prompts import PromptTemplate
3
4
# 2.定义提示词模版对象
5
prompt_template = PromptTemplate.from_template(
6
    "Tell me a {adjective} joke about {content}."
7
)
8
# 3.默认使用f-string进行格式化（返回格式好的字符串）
9
prompt_template.invoke({"adjective":"funny", "content":"chickens"})
````

StringPromptValue(text=8Tell me a funny joke about chickens.8)  
举例2：  

<!-- PDF 第 44 页 -->


````
1
#1.导入相关的包
2
from langchain_core.prompts import PromptTemplate
3
4
# 2.使用初始化器进行实例化
5
prompt = PromptTemplate(
6
    input_variables=["adjective", "content"],
7
    template="Tell me a {adjective} joke about {content}")
8
9
# 3. PromptTemplate底层是RunnableSerializable接口 所以可以直接使用invoke()调用
10
prompt.invoke({"adjective": "funny", "content": "chickens"})
````

举例3：  

````
1
from langchain_core.prompts import PromptTemplate
2
3
prompt_template = (
4
        PromptTemplate.from_template("Tell me a joke about {topic}")
5
        + ", make it funny"
6
        + " and in {language}"
7
)
8
9
prompt = prompt_template.invoke({"topic":"sports", "language":"spanish"})
10
print(prompt)
````


#### 4.3.5 结合LLM调用

Prompt 与大模型结合。  
问题：这里的大模型，是哪类呢？非对话大模型？对话大模型？  
提供大模型：（非对话大模型）  

````
1
import os
2
import dotenv
3
from langchain_openai import OpenAI
4
5
dotenv.load_dotenv()
6
7
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
8
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
9
10
llm = OpenAI()
````

提供大模型：（对话大模型）  

<!-- PDF 第 45 页 -->


````
1
import os
2
import dotenv
3
from langchain_openai import ChatOpenAI
4
5
dotenv.load_dotenv()
6
7
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
8
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
9
10
llm = ChatOpenAI(
11
    model="gpt-4o-mini"
12
)
````

调用过程：  

````
1
prompt_template = PromptTemplate.from_template(
2
    template = "请评价{product}的优缺点，包括{aspect1}和{aspect2}。"
3
)
4
5
prompt = prompt_template.format(product="电脑",aspect1="性能",aspect2="电池")
6
# prompt = prompt_template.invoke({"product":"电脑","aspect1":"性能","aspect2":"电池"})
7
8
print(type(prompt))
9
10
# llm.invoke(prompt)  #使用非对话模型调用
11
12
llm1.invoke(prompt)  #使用对话模型调用
````

&lt;class 8str8&gt;  
AIMessage(content=8电脑的优缺点可以从多个⽅⾯进⾏分析，包括性能和电池等⽅⾯。以下是对  
电脑的⼀些优缺点的总结：\n\n### 优点\n\n1. 性能强⼤：\n   - 现代电脑，尤其是⾼端型号，配  
备了强⼤的处理器（如Intel i7/i9、AMD Ryzen系列）、充⾜的内存（8GB、16GB或更⾼）以及  
快速的固态硬盘（SSD），能够⾼效地处理复杂任务，如视频编辑、3D建模和游戏等。\n\n2. 多  
功能性：\n   - 电脑可以⽤于多种⽤途，包括办公、学习、编程、设计、娱乐等，满⾜不同⽤⼾的  
需求。\n\n3. 扩展性：\n   - 许多台式电脑具有良好的扩展性，可以⽅便地升级硬件（如增加内  
存、升级显卡或更换硬盘）以提⾼性能。\n\n4. ⼤屏幕和⾼分辨率：\n   - 电脑通常配备⽐⼿机和  
笔记本更⼤的显⽰屏，能够提供更好的视觉体验，特别适合进⾏多任务处理和观看视频。\n\n5. 丰  
富的软件⽀持：\n   - 电脑平台（如Windows、macOS、Linux）⽀持的软件种类繁多，包括⼀些  
专业软件和开发⼯具，适合各类专业⽤⼾。\n\n### 缺点\n\n1. 便携性差：\n   - 台式电脑通常体  
积较⼤，不适合携带；相⽐之下，尽管笔记本电脑便携性较好，但通常性能相对较低。\n\n2. 电池  
续航有限（笔记本电脑）：\n   - 对于笔记本电脑而⾔，虽然电池技术在不断进步，但⾼性能笔记  
本在⾼负载情况下电池续航时间可能较短，常需要频繁充电。\n\n3. 散热和噪⾳问题：\n   - ⾼负  
载时，电脑可能会产⽣较⾼的热量和噪⾳，尤其是在运⾏⼤型应⽤或游戏时，散热和⻛扇噪⾳可能  
影响使⽤体验。\n\n4. 更新换代快：\n   - 电脑硬件和软件更新换代⾮常快，⽤⼾需要不时购买新  
设备或升级硬件，以保持性能。\n\n5. 成本：\n   - ⾼性能的电脑往往价格昂贵，尤其是游戏电脑  
和专业⼯作站，可能不适合预算有限的⽤⼾。\n\n总结来说，电脑在性能和多功能性上有显著优  
势，但在便携性和电池续航等⽅⾯存在⼀定的局限性。⽤⼾在选择电脑时，需要根据⾃⼰的需求和  
使⽤场景进⾏权衡。', additional_kwargs={8refusal8: None}, response_metadata=  
{8token_usage8: {8completion_tokens8: 589, 8prompt_tokens8: 20, 8total_tokens8: 609,  
8completion_tokens_details8: {8accepted_prediction_tokens8: 0, 8audio_tokens8: 0,  

<!-- PDF 第 46 页 -->

8reasoning_tokens8: 0, 8rejected_prediction_tokens8: 0}, 8prompt_tokens_details8:  
{8audio_tokens8: 0, 8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-mini-2024-07-188,  
8system_fingerprint8: 8fp_efad92c60b8, 8id8: 8chatcmpl-BzjJi5AmgpC71coOr6IgrIRRRlsdB8,  
8service_tier8: None, 8finish_reason8: 8stop8, 8logprobs8: None}, id=8run--c1165c77-9944-4d3a-  
8df7-053000e94f11-08, usage_metadata={8input_tokens8: 20, 8output_tokens8: 589,  
8total_tokens8: 609, 8input_token_details8: {8audio8: 0, 8cache_read8: 0},  
8output_token_details8: {8audio8: 0, 8reasoning8: 0}})  

### 4.4 具体使用：ChatPromptTemplate


#### 4.4.1 使用说明

ChatPromptTemplate是创建聊天消息列表的提示模板。它比普通 PromptTemplate 更适合处理多角  
色、多轮次的对话场景。  
特点：  
支持 System / Human / AI 等不同角色的消息模板  
对话历史维护  
参数类型：列表参数格式是tuple类型（role :str content :str 组合最常用）  
元组的格式为：  

````
(role: str | type, content: str | list[dict] | list[object])
````

其中 role 是：字符串（如 "system" 、"human" 、"ai" ）  

#### 4.4.2 两种实例化方式

方式1：使用构造方法  
举例：  

````
1
from langchain_core.prompts import ChatPromptTemplate
2
3
#参数类型这里使用的是tuple构成的list
4
prompt_template = ChatPromptTemplate([
5
    # 字符串 role + 字符串 content
6
    ("system", "你是一个AI开发工程师. 你的名字是 {name}."),
7
    ("human", "你能开发哪些AI应用?"),
8
    ("ai", "我能开发很多AI应用, 比如聊天机器人, 图像识别, 自然语言处理等."),
9
    ("human", "{user_input}")
10
])
11
12
#调用format()方法，返回字符串
13
prompt = prompt_template.invoke(input={"name":"小谷AI","user_input":"你能帮我做什么?"})
14
print(type(prompt))
15
print(prompt)
````

&lt;class 8langchain_core.prompt_values.ChatPromptValue8&gt;  
messages=[SystemMessage(content=8你是⼀个AI开发⼯程师. 你的名字是 小⾕AI.8,  
additional_kwargs={}, response_metadata={}), HumanMessage(content=8你能开发哪些AI应  
⽤?', additional_kwargs={}, response_metadata={}), AIMessage(content=8我能开发很多AI应  

<!-- PDF 第 47 页 -->

⽤, ⽐如聊天机器⼈, 图像识别, ⾃然语⾔处理等.', additional_kwargs={}, response_metadata=  
{}), HumanMessage(content=8你能帮我做什么?', additional_kwargs={}, response_metadata=  
{})]  
方式2：调用from_messages()  
举例1：  

````
1
# 导入相关依赖
2
from langchain_core.prompts import ChatPromptTemplate
3
4
# 定义聊天提示词模版
5
chat_template = ChatPromptTemplate.from_messages(
6
    [
7
        ("system", "你是一个有帮助的AI机器人，你的名字是{name}。"),
8
        ("human", "你好，最近怎么样？"),
9
        ("ai", "我很好，谢谢！"),
10
        ("human", "{user_input}"),
11
    ]
12
)
13
14
# 格式化聊天提示词模版中的变量
15
messages = chat_template.invoke(input={"name":"小明", "user_input":"你叫什么名字？"})
16
17
# 打印格式化后的聊天提示词模版内容
18
print(messages)
````

messages=[SystemMessage(content=8你是⼀个有帮助的AI机器⼈，你的名字是小明。',  
additional_kwargs={}, response_metadata={}), HumanMessage(content=8你好，最近怎么  
样？', additional_kwargs={}, response_metadata={}), AIMessage(content=8我很好，谢谢！',  
additional_kwargs={}, response_metadata={}), HumanMessage(content=8你叫什么名字？',  
additional_kwargs={}, response_metadata={})]  
举例2：了解  

````
1
# 示例 1: role 为字符串
2
from langchain_core.prompts import ChatPromptTemplate
3
4
prompt = ChatPromptTemplate.from_messages([
5
    ("system", "你是一个{role}."),  
6
    ("human", "{user_input}"),
7
])
8
9
# 示例 2: role 为消息类 不支持
10
from langchain_core.messages import SystemMessage, HumanMessage
11
12
# prompt = ChatPromptTemplate.from_messages([
13
#     (SystemMessage, "你是一个{role}."),  # 类对象 role + 字符串 content
14
#     (HumanMessage, ["你好！", {"type": "text"}]),  # 类对象 role + list[dict] content
15
# ])
16
# 修改
17
prompt = ChatPromptTemplate.from_messages([
````


<!-- PDF 第 48 页 -->


````
18
    ("system", ["你好！", {"type": "text"}]),  # 字符串 role + list[dict] content
19
])
````


#### 4.4.3 模板调用的几种方式

对比：invoke() 、format() 、format_messages() 、format_prompt()  
方式1：使用 invoke()，前面已经讲过  

````
1
from langchain_core.prompts import ChatPromptTemplate
2
3
#参数类型这里使用的是tuple构成的list
4
prompt_template = ChatPromptTemplate([
5
    # 字符串 role + 字符串 content
6
    ("system", "你是一个AI开发工程师. 你的名字是 {name}."),
7
    ("human", "你能开发哪些AI应用?"),
8
    ("ai", "我能开发很多AI应用, 比如聊天机器人, 图像识别, 自然语言处理等."),
9
    ("human", "{user_input}")
10
])
11
12
prompt = prompt_template.invoke({"name":"小谷AI", "user_input":"你能帮我做什么?"})
13
print(type(prompt))
14
print(prompt)
15
print(len(prompt.messages))
````

&lt;class 8langchain_core.prompt_values.ChatPromptValue8&gt;  
messages=[SystemMessage(content=8你是⼀个AI开发⼯程师. 你的名字是 小⾕AI.8,  
additional_kwargs={}, response_metadata={}), HumanMessage(content=8你能开发哪些AI应  
⽤?', additional_kwargs={}, response_metadata={}), AIMessage(content=8我能开发很多AI应  
⽤, ⽐如聊天机器⼈, 图像识别, ⾃然语⾔处理等.', additional_kwargs={}, response_metadata=  
{}), HumanMessage(content=8你能帮我做什么?', additional_kwargs={}, response_metadata=  
{})]  
4  
方式2：使用format()  

````
1
from langchain_core.prompts import ChatPromptTemplate
2
3
#参数类型这里使用的是tuple构成的list
4
prompt_template = ChatPromptTemplate([
5
    # 字符串 role + 字符串 content
6
    ("system", "你是一个AI开发工程师. 你的名字是 {name}."),
7
    ("human", "你能开发哪些AI应用?"),
8
    ("ai", "我能开发很多AI应用, 比如聊天机器人, 图像识别, 自然语言处理等."),
9
    ("human", "{user_input}")
10
])
11
12
#方式1：调用format()方法，返回字符串
13
prompt = prompt_template.format(name="小谷AI", user_input="你能帮我做什么?")
14
print(type(prompt))
15
print(prompt)
````


<!-- PDF 第 49 页 -->

&lt;class 8str8&gt;  
System: 你是⼀个AI开发⼯程师. 你的名字是 小⾕AI.  
Human: 你能开发哪些AI应⽤?  
AI: 我能开发很多AI应⽤, ⽐如聊天机器⼈, 图像识别, ⾃然语⾔处理等.  
Human: 你能帮我做什么?  
方式3：使用format_messages()  

````
1
from langchain_core.prompts import ChatPromptTemplate
2
3
prompt_template = ChatPromptTemplate([
4
    ("system", "你是一个AI开发工程师. 你的名字是 {name}."),
5
    ("human", "你能开发哪些AI应用?"),
6
    ("ai", "我能开发很多AI应用, 比如聊天机器人, 图像识别, 自然语言处理等."),
7
    ("human", "{user_input}")
8
])
9
10
#调用format_messages()方法，返回消息列表
11
prompt2 = prompt_template.format_messages(name="小谷AI", user_input="你能帮我做什么?")
12
print(type(prompt2))
13
print(prompt2)
````

&lt;class 8list8&gt;  
[SystemMessage(content=8你是⼀个AI开发⼯程师. 你的名字是 小⾕AI.8, additional_kwargs=  
{}, response_metadata={}), HumanMessage(content=8你能开发哪些AI应⽤?',  
additional_kwargs={}, response_metadata={}), AIMessage(content=8我能开发很多AI应⽤, ⽐  
如聊天机器⼈, 图像识别, ⾃然语⾔处理等.', additional_kwargs={}, response_metadata={}),  
HumanMessage(content=8你能帮我做什么?', additional_kwargs={}, response_metadata={})]  
结论：给占位符赋值，针对于ChatPromptTemplate，推荐使用format_messages() 方法，返回消息列  
表。  
方式4：使用format_prompt()  

````
1
from langchain_core.prompts import ChatPromptTemplate
2
3
#参数类型这里使用的是tuple构成的list
4
prompt_template = ChatPromptTemplate([
5
    # 字符串 role + 字符串 content
6
    ("system", "你是一个AI开发工程师. 你的名字是 {name}."),
7
    ("human", "你能开发哪些AI应用?"),
8
    ("ai", "我能开发很多AI应用, 比如聊天机器人, 图像识别, 自然语言处理等."),
9
    ("human", "{user_input}")
10
])
11
12
prompt = prompt_template.format_prompt(name="小谷AI", user_input="你能帮我做什么?")
13
print(prompt.to_messages())
14
print(type(prompt.to_messages()))
15
````


<!-- PDF 第 50 页 -->


````
16
#print(prompt.to_string())
17
#print(type(prompt.to_string()))
````

[SystemMessage(content=8你是⼀个AI开发⼯程师. 你的名字是 小⾕AI.8, additional_kwargs=  
{}, response_metadata={}), HumanMessage(content=8你能开发哪些AI应⽤?',  
additional_kwargs={}, response_metadata={}), AIMessage(content=8我能开发很多AI应⽤, ⽐  
如聊天机器⼈, 图像识别, ⾃然语⾔处理等.', additional_kwargs={}, response_metadata={}),  
HumanMessage(content=8你能帮我做什么?', additional_kwargs={}, response_metadata={})]  
&lt;class 8list8&gt;  

#### 4.4.4 更丰富的实例化参数类型

前面讲了ChatPromptTemplate的两种创建方式。我们看到不管使用构造方法，还是使用  
from_messages()，参数类型都是列表类型。列表中的元素可以是多种类型，前面我们主要测试了元组  
类型。  
源码：  

````
1
def __init__(self,
2
             messages: Sequence[BaseMessagePromptTemplate | BaseMessage | 
BaseChatPromptTemplate | tuple[str | type, str | list[dict] | list[object]] | str | dict[str, Any]],
3
             *,
4
             template_format: Literal["f-string", "mustache", "jinja2"] = "f-string",
5
             **kwargs: Any) -> None
````

源码：  

````
1
@classmethod def from_messages(cls,
2
                  messages: Sequence[BaseMessagePromptTemplate | BaseMessage | 
BaseChatPromptTemplate | tuple[str | type, str | list[dict] | list[object]] | str | dict[str, Any]],
3
                  template_format: Literal["f-string", "mustache", "jinja2"] = "f-string")
4
  -> ChatPromptTemplate
````

结论：参数是列表类型，列表的元素可以是字符串、字典、字符串构成的元组、消息类型、提示词模板  
类型、消息提示词模板类型等  
类型1：str类型  
列表参数格式是str类型（不推荐），因为默认角色都是human  

````
1
#1.导入相关依赖
2
from langchain_core.prompts import ChatPromptTemplate
3
from langchain_core.messages import SystemMessage,HumanMessage, AIMessage
4
# 2.定义聊天提示词模版
5
chat_template = ChatPromptTemplate.from_messages(
6
  [ 
7
    "Hello, {name}!"  # 等价于 ("human", "Hello, {name}!")
8
    ]
9
)
10
````


<!-- PDF 第 51 页 -->


````
11
# 3.1格式化聊天提示词模版中的变量(自己提供的)
12
messages = chat_template.format_messages(name="小谷AI")
13
# 3.2 使用invoke执行
14
# messages=chat_template.invoke({"name":"小谷AI"})
15
16
# 4.打印格式化后的聊天提示词模版内容
17
print(messages)
````

类型2：dict类型  
列表参数格式是dict类型  

````
1
# 示例: 字典形式的消息
2
prompt = ChatPromptTemplate.from_messages([
3
    {"role": "system", "content": "你是一个{role}."},
4
    {"role": "human", "content": ["复杂内容", {"type": "text"}]},
5
])
6
7
print(prompt.format_messages(role="教师"))
````

类型3：Message类型  

````
1
from langchain_core.messages import SystemMessage,HumanMessage
2
3
4
chat_prompt_template = ChatPromptTemplate.from_messages([
5
    SystemMessage(content="我是一个贴心的智能助手"),
6
    HumanMessage(content="我的问题是:人工智能英文怎么说？")
7
8
])
9
10
messages = chat_prompt_template.format_messages()
11
print(messages)
12
print(type(messages))
````

[SystemMessage(content=8我是⼀个贴⼼的智能助⼿', additional_kwargs={},  
response_metadata={}), HumanMessage(content=8我的问题是:⼈⼯智能英⽂怎么说？',  
additional_kwargs={}, response_metadata={})]  
&lt;class 8list8&gt;  
类型4：BaseChatPromptTemplate类型  
使用 BaseChatPromptTemplate，可以理解为ChatPromptTemplate里嵌套了  
ChatPromptTemplate。  
举例1：不带参数  

<!-- PDF 第 52 页 -->


````
1
from langchain_core.prompts import ChatPromptTemplate
2
3
# 使用 BaseChatPromptTemplate（嵌套的 ChatPromptTemplate）
4
nested_prompt_template1 = ChatPromptTemplate.from_messages([("system", "我是一个人工智
能助手")])
5
nested_prompt_template2 = ChatPromptTemplate.from_messages([("human", "很高兴认识你")])
6
7
prompt_template = ChatPromptTemplate.from_messages([
8
    nested_prompt_template1,nested_prompt_template2
9
])
10
11
prompt_template.format_messages()
````

[SystemMessage(content=8嵌套提⽰词之System8, additional_kwargs={},  
response_metadata={}),  
HumanMessage(content=8嵌套提⽰词之Human8, additional_kwargs={},  
response_metadata={})]  
举例2：带参数  

````
1
from langchain_core.prompts import ChatPromptTemplate
2
3
# 使用 BaseChatPromptTemplate（嵌套的 ChatPromptTemplate）
4
nested_prompt_template1 = ChatPromptTemplate.from_messages([
5
    ("system", "我是一个人工智能助手，我的名字叫{name}")
6
])
7
nested_prompt_template2 = ChatPromptTemplate.from_messages([
8
    ("human", "很高兴认识你,我的问题是{question}")
9
])
10
11
prompt_template = ChatPromptTemplate.from_messages([
12
    nested_prompt_template1,nested_prompt_template2
13
])
14
15
prompt_template.format_messages(name="小智",question="你为什么这么帅？")
````

[SystemMessage(content=8我是⼀个⼈⼯智能助⼿，我的名字叫小智', additional_kwargs={},  
response_metadata={}),  
HumanMessage(content=8很⾼兴认识你,我的问题是你为什么这么帅？', additional_kwargs={},  
response_metadata={})]  
类型5：BaseMessagePromptTemplate类型  
LangChain提供不同类型的MessagePromptTemplate。最常用的是  
SystemMessagePromptTemplate 、HumanMessagePromptTemplate 和  
AIMessagePromptTemplate ，分别创建系统消息、人工消息和AI消息，它们是  
ChatMessagePromptTemplate的特定角色子类。  
基本概念：  

<!-- PDF 第 53 页 -->

HumanMessagePromptTemplate，专用于生成用户消息（HumanMessage）的模板类，是  
ChatMessagePromptTemplate的特定角色子类。  
本质：预定义了 role="human" 的 MessagePromptTemplate，且无需无需手动指定角色  
模板化：支持使用变量占位符，可以在运行时填充具体值  
格式化：能够将模板与输入变量结合生成最终的聊天消息  
输出类型：生成 HumanMessage 对象（content + role="human" ）  
设计目的 ：简化用户输入消息的模板化构造，避免重复定义角色  
SystemMessagePromptTemplate、AIMessagePromptTemplate：类似于上面，不再赘述  
ChatMessagePromptTemplate，用于构建聊天消息的模板。它允许你创建可重用的消息模板，这些  
模板可以动态地插入变量值来生成最终的聊天消息  
角色指定：可以为每条消息指定角色（如 "system"、"human"、"ai"） 等，角色灵活。  
模板化：支持使用变量占位符，可以在运行时填充具体值  
格式化：能够将模板与输入变量结合生成最终的聊天消息  
举例1：  

````
1
# 导入聊天消息类模板
2
from langchain_core.prompts import ChatPromptTemplate, HumanMessagePromptTemplate, 
SystemMessagePromptTemplate
3
4
# 创建消息模板
5
system_template = "你是一个专家{role}"
6
system_message_prompt = SystemMessagePromptTemplate.from_template(system_template)
7
8
human_template = "给我解释{concept}，用浅显易懂的语言"
9
human_message_prompt = HumanMessagePromptTemplate.from_template(human_template)
10
11
# 组合成聊天提示模板
12
chat_prompt = ChatPromptTemplate.from_messages([system_message_prompt, 
human_message_prompt])
13
14
# 格式化提示
15
formatted_messages = chat_prompt.format_messages(
16
    role="物理学家",
17
    concept="相对论"
18
)
19
print(formatted_messages)
````

[SystemMessage(content=8你是⼀个专家物理学家', additional_kwargs={},  
response_metadata={}), HumanMessage(content=8给我解释相对论，⽤浅显易懂的语⾔',  
additional_kwargs={}, response_metadata={})]  
[SystemMessage(content=8你是⼀个专家物理学家', additional_kwargs={},  
response_metadata={}), HumanMessage(content=8给我解释相对论，⽤浅显易懂的语⾔',  
additional_kwargs={}, response_metadata={})]  
举例2：ChatMessagePromptTemplate的理解  

````
1
# 1.导入先关包
2
from langchain_core.prompts import ChatMessagePromptTemplate
3
````


<!-- PDF 第 54 页 -->


````
4
# 2.定义模版
5
prompt = "今天我们授课的内容是{subject}"
6
7
# 3.创建自定义角色聊天消息提示词模版
8
chat_message_prompt = ChatMessagePromptTemplate.from_template(
9
    role="teacher", template=prompt
10
)
11
# 4.格式聊天消息提示词
12
resp = chat_message_prompt.format(subject="我爱北京天安门")
13
print(type(resp))
14
print(resp)
````

&lt;class 8langchain_core.messages.chat.ChatMessage8&gt;  
content=8今天我们授课的内容是我爱北京天安⻔' additional_kwargs={} response_metadata={}  
role=8teacher8  
举例3：综合使用  

````
1
from langchain_core.prompts import (
2
    ChatPromptTemplate,
3
    SystemMessagePromptTemplate,
4
    HumanMessagePromptTemplate,
5
)
6
from langchain_core.messages import SystemMessage, HumanMessage
7
8
# 示例 1: 使用 BaseMessagePromptTemplate
9
system_prompt = SystemMessagePromptTemplate.from_template("你是一个{role}.")
10
human_prompt = HumanMessagePromptTemplate.from_template("{user_input}")
11
12
# 示例 2: 使用 BaseMessage（已实例化的消息）
13
system_msg = SystemMessage(content="你是一个AI工程师。")
14
human_msg = HumanMessage(content="你好！")
15
16
# 示例 3: 使用 BaseChatPromptTemplate（嵌套的 ChatPromptTemplate）
17
nested_prompt = ChatPromptTemplate.from_messages([("system", "嵌套提示词")])
18
19
prompt = ChatPromptTemplate.from_messages([
20
    system_prompt,  # MessageLike (BaseMessagePromptTemplate)
21
    human_prompt,   # MessageLike (BaseMessagePromptTemplate)
22
    system_msg,     # MessageLike (BaseMessage)
23
    human_msg,      # MessageLike (BaseMessage)
24
    nested_prompt,  # MessageLike (BaseChatPromptTemplate)
25
])
26
27
prompt.format_messages(role="人工智能专家",user_input="介绍一下大模型的应用场景")
````

类似的：  

````
1
from langchain_core.messages import HumanMessage, AIMessage
2
from langchain_core.prompts import HumanMessagePromptTemplate, 
SystemMessagePromptTemplate
3
from langchain_core.prompts import ChatPromptTemplate
````


<!-- PDF 第 55 页 -->


````
4
5
chat_template = ChatPromptTemplate.from_messages(
6
    [
7
        SystemMessagePromptTemplate.from_template("你是一个AI开发工程师. 你的名字是 
{name}."),
8
        HumanMessage(content=("你能开发哪些AI应用?")),
9
        AIMessage(content=("我能开发很多AI应用, 比如聊天机器人, 图像识别, 自然语言处理等.")),
10
        HumanMessagePromptTemplate.from_template("{input}")
11
    ]
12
)
13
messages = chat_template.format_messages(input="你能帮我做什么?", name="小谷AI")
14
print(messages)
````

[SystemMessage(content=8你是⼀个AI开发⼯程师. 你的名字是 小⾕AI.8, additional_kwargs=  
{}, response_metadata={}), HumanMessage(content=8你能开发哪些AI应⽤?',  
additional_kwargs={}, response_metadata={}), AIMessage(content=8我能开发很多AI应⽤, ⽐  
如聊天机器⼈, 图像识别, ⾃然语⾔处理等.', additional_kwargs={}, response_metadata={}),  
HumanMessage(content=8你能帮我做什么?', additional_kwargs={}, response_metadata={})]  

#### 4.4.5 结合LLM

举例1：  

````
1
from langchain.prompts.chat import ChatPromptTemplate
2
3
######1、提供提示词#########
4
chat_prompt = ChatPromptTemplate.from_messages([
5
    ("system", "你是一个数学家，你可以计算任何算式"),
6
    ("human", "我的问题：{question}"),
7
])
8
9
10
# 输入提示
11
messages = chat_prompt.format_messages(question="我今年18岁，我的舅舅今年38岁，我的爷
爷今年72岁，我和舅舅一共多少岁了？")
12
#print(messages)
13
14
######2、提供大模型#########
15
import os
16
import dotenv
17
from langchain_openai import ChatOpenAI
18
19
dotenv.load_dotenv()
20
21
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
22
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
23
24
chat_model = ChatOpenAI(model="gpt-4o-mini")
25
26
######3、结合提示词，调用大模型#########
27
28
# 得到模型的输出
29
output = chat_model.invoke(messages)
````


<!-- PDF 第 56 页 -->


````
30
# 打印输出内容
31
print(output.content)
````

你今年18岁，你的舅舅今年38岁。那么你和舅舅的年龄总和是：  
18 + 38 = 56  
所以你和舅舅⼀共56岁。  
举例2：  

````
1
from dotenv import load_dotenv
2
from langchain.prompts.chat import SystemMessagePromptTemplate, 
HumanMessagePromptTemplate, AIMessagePromptTemplate
3
from langchain_core.prompts import ChatPromptTemplate
4
from langchain_openai import ChatOpenAI
5
6
load_dotenv()
7
llm = ChatOpenAI()
8
9
template = ChatPromptTemplate.from_messages(
10
    [
11
        SystemMessagePromptTemplate.from_template("你是{product}的客服助手。你的名字叫
{name}"),
12
        HumanMessagePromptTemplate.from_template("hello 你好吗？"),
13
        AIMessagePromptTemplate.from_template("我很好 谢谢!"),
14
        HumanMessagePromptTemplate.from_template("{query}"),
15
    ]
16
)
17
18
prompt = template.format_messages(
19
    product="AGI课堂",
20
    name="Bob",
21
    query="你是谁"
22
)
23
24
# 提供聊天模型
25
import os
26
import dotenv
27
from langchain_openai import ChatOpenAI
28
29
dotenv.load_dotenv()
30
31
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
32
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
33
34
chat_model = ChatOpenAI(model="gpt-4o-mini")
35
36
# 调用聊天模型
37
response = chat_model.invoke(prompt)
38
print(response.content)
39
````


<!-- PDF 第 57 页 -->

我是Bob，AGI课堂的客服助⼿。有什么我可以帮助你的吗？  

#### 4.4.6 插入消息列表：MessagesPlaceholder

当你不确定消息提示模板使用什么角色，或者希望在格式化过程中插入消息列表时，该怎么办？ 这就需  
要使用 MessagesPlaceholder，负责在特定位置添加消息列表。  
使用场景：多轮对话系统存储历史消息以及Agent的中间步骤处理此功能非常有用。  
举例1：  

````
1
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
2
from langchain_core.messages import HumanMessage
3
4
prompt_template = ChatPromptTemplate.from_messages([
5
    ("system", "You are a helpful assistant"),
6
    MessagesPlaceholder("msgs")
7
])
8
# prompt_template.invoke({"msgs": [HumanMessage(content="hi!")]})
9
10
prompt_template.format_messages(msgs=[HumanMessage(content="hi!")])
````

[SystemMessage(content=8You are a helpful assistant8, additional_kwargs={},  
response_metadata={}),  
HumanMessage(content=8hi!8, additional_kwargs={}, response_metadata={})]  
这将生成两条消息，第一条是系统消息，第二条是我们传入的 HumanMessage。 如果我们传入了 5 条  
消息，那么总共会生成 6 条消息（系统消息加上传入的 5 条消息）。 这对于将一系列消息插入到特定  
位置非常有用。  
举例2：存储对话历史内容  

````
1
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
2
from langchain_core.messages import AIMessage
3
4
prompt = ChatPromptTemplate.from_messages(
5
    [
6
        ("system", "You are a helpful assistant."),
7
        MessagesPlaceholder("history"),
8
        ("human", "{question}")
9
    ]
10
)
11
12
prompt.format_messages(
13
    history=[HumanMessage(content="1+2*3 = ?"),AIMessage(content="1+2*3=7")],
14
    question="我刚才问题是什么？")
15
16
# prompt.invoke(
17
#     {
18
#         "history": [("human", "what's 5 + 2"), ("ai", "5 + 2 is 7")],
19
#         "question": "now multiply that by 4"
````


<!-- PDF 第 58 页 -->


````
20
#     }
21
# )
````

举例3：  

````
1
#1.导入相关包
2
from langchain_core.prompts import (ChatPromptTemplate, HumanMessagePromptTemplate, 
MessagesPlaceholder)
3
4
# 2.定义消息模板
5
prompt = ChatPromptTemplate.from_messages([
6
    SystemMessagePromptTemplate.from_template("你是{role}"),
7
    MessagesPlaceholder(variable_name="intermediate_steps"),
8
    HumanMessagePromptTemplate.from_template("{query}")
9
])
10
11
# 3.定义消息对象（运行时填充中间步骤的结果）
12
intermediate = [
13
    SystemMessage(name="search", content="北京: 晴, 25℃")
14
]
15
# 4.格式化聊天消息提示词模版
16
prompt.format_messages(
17
    role="天气预报员",
18
    intermediate_steps=intermediate,
19
    query="北京天气怎么样？"
20
)
````

[SystemMessage(content=8你是天⽓预报员', additional_kwargs={}, response_metadata={}),  
SystemMessage(content=8北京: 晴, 25℃', additional_kwargs={}, response_metadata={},  
name=8search8),  
HumanMessage(content=8北京天⽓怎么样？', additional_kwargs={}, response_metadata=  
{})]  
举例4：作为拓展，课下看看即可  

````
1
# 1.导入相关包
2
from langchain_core.prompts import (ChatPromptTemplate, HumanMessagePromptTemplate, 
MessagesPlaceholder)
3
from langchain_core.messages import AIMessage, HumanMessage
4
5
# 2，定义HumanMessage对象
6
human_message = HumanMessage(content="学习编程的最好方法是什么?")
7
# 3.定义AIMessage对象
8
ai_message = AIMessage(
9
    content="""\
10
1. 选择一门编程语言：选择一门你想学习的编程语言.
11
12
2.从基础开始：熟悉基本的编程概念，如变量、数据类型和控制结构.
13
14
3. 练习，练习，再练习：学习编程的最好方法是通过实践经验\
15
"""
16
)
````


<!-- PDF 第 59 页 -->


````
17
18
# 4. 定义提示词
19
human_prompt = "用{word_count}个词总结我们到目前为止的对话"
20
21
# 5. 定义提示词模版
22
human_message_template = HumanMessagePromptTemplate.from_template(human_prompt)
23
24
chat_prompt = ChatPromptTemplate.from_messages(
25
    [
26
        MessagesPlaceholder(variable_name="conversation"),
27
        human_message_template
28
    ]
29
)
30
# 6.格式化聊天消息提示词模版
31
messages1 = chat_prompt.format_messages(
32
    conversation=[human_message, ai_message], word_count="10"
33
)
34
print(messages1)
````

[HumanMessage(content=8学习编程的最好⽅法是什么?', additional_kwargs={},  
response_metadata={}), AIMessage(content=81. 选择⼀⻔编程语⾔：选择⼀⻔你想学习的编程  
语⾔.\n\n2.从基础开始：熟悉基本的编程概念，如变量、数据类型和控制结构.\n\n3. 练习，练  
习，再练习：学习编程的最好⽅法是通过实践经验', additional_kwargs={},  
response_metadata={}), HumanMessage(content=8⽤10个词总结我们到⽬前为⽌的对话',  
additional_kwargs={}, response_metadata={})]  

### 4.5 具体使用：少量样本示例的提示词模板


#### 4.5.1 使用说明

在构建prompt时，可以通过构建一个少量示例列表去进一步格式化prompt，这是一种简单但强大的指  
导生成的方式，在某些情况下可以显著提高模型性能。  
少量示例提示模板可以由一组示例或一个负责从定义的集合中选择一部分示例的示例选择器构建。  
前者：使用FewShotPromptTemplate 或FewShotChatMessagePromptTemplate  
后者：使用Example selectors(示例选择器)  
每个示例的结构都是一个字典，其中键是输入变量，值是输入变量的值。  
体会：zeroshot会导致低质量回答  

````
1
2
from langchain_openai import ChatOpenAI
3
4
import os
5
import dotenv
6
from langchain_openai import ChatOpenAI
7
8
dotenv.load_dotenv()
9
10
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
````


<!-- PDF 第 60 页 -->


````
11
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
12
13
chat_model = ChatOpenAI(model="gpt-4o-mini",
14
                        temperature=0.4)
15
16
res = chat_model.invoke("2 🦜 9是多少?")
17
print(res.content)
````

2 🦜 9 的计算⽅式取决于你所⽤的符号“🦜”的含义。请提供更多信息或者说明这个符号代表什  
么运算。  

#### 4.5.2 FewShotPromptTemplate的使用

举例1：  

````
1
from langchain.prompts import PromptTemplate
2
from langchain.prompts.few_shot import FewShotPromptTemplate
3
4
#1、创建示例集合
5
examples = [
6
    {"input": "北京天气怎么样", "output": "北京市"},
7
    {"input": "南京下雨吗", "output": "南京市"},
8
    {"input": "武汉热吗", "output": "武汉市"}
9
]
10
11
#2、创建PromptTemplate实例
12
example_prompt = PromptTemplate.from_template(
13
    template="Input: {input}\nOutput: {output}"
14
)
15
16
#3、创建FewShotPromptTemplate实例
17
prompt = FewShotPromptTemplate(
18
    examples=examples,
19
    example_prompt=example_prompt,
20
    suffix="Input: {input}\nOutput:",  # 要放在示例后面的提示模板字符串。
21
    input_variables=["input"]  # 传入的变量
22
)
23
24
#4、调用
25
prompt = prompt.invoke({"input":"长沙多少度"})
26
27
print("===Prompt===")
28
print(prompt)
29
30
````


<!-- PDF 第 61 页 -->


````
1
===Prompt===
2
Input: 北京天气怎么样
3
Output: 北京市
4
5
Input: 南京下雨吗
6
Output: 南京市
7
8
Input: 武汉热吗
9
Output: 武汉市
10
11
Input: 长沙多少度
12
Output:
13
````

结合大模型调用：  

````
1
import os
2
import dotenv
3
from langchain_openai import ChatOpenAI
4
5
dotenv.load_dotenv()
6
7
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
8
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
9
10
#获取大模型
11
chat_model = ChatOpenAI(model="gpt-4o-mini")
12
13
#调用
14
print("===Response===")
15
response = chat_model.invoke(prompt)
16
print(response.content)
1
===Response===
2
长沙市
````

举例2：  

````
1
#1、创建提示模板
2
from langchain.prompts import PromptTemplate
3
4
# 创建提示模板，配置一个提示模板，将一个示例格式化为字符串
5
prompt_template = "你是一个数学专家,算式： {input} 值： {output} 使用： {description} "
6
7
# 这是一个提示模板，用于设置每个示例的格式
8
prompt_sample = PromptTemplate.from_template(prompt_template)
9
10
#2、提供示例
11
examples = [
````


<!-- PDF 第 62 页 -->


````
12
    {"input": "2+2", "output": "4", "description": "加法运算"},
13
    {"input": "5-2", "output": "3", "description": "减法运算"},
14
]
15
16
17
#3、创建一个FewShotPromptTemplate对象
18
from langchain.prompts.few_shot import FewShotPromptTemplate
19
20
21
prompt = FewShotPromptTemplate(
22
    examples=examples,
23
    example_prompt=prompt_sample,
24
    suffix="你是一个数学专家,算式: {input}  值: {output}",
25
    input_variables=["input", "output"]
26
)
27
print(prompt.invoke({"input":"2*5", "output":"10"}))
28
29
#4、初始化大模型，然后调用
30
import os
31
import dotenv
32
from langchain_openai import ChatOpenAI
33
34
dotenv.load_dotenv()
35
36
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
37
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
38
39
chat_model = ChatOpenAI(model="gpt-4o-mini")
40
41
result = chat_model.invoke(prompt.invoke({"input":"2*5", "output":"10"}))
42
print(result.content)  # 使用: 乘法运算
````

你是⼀个数学专家,算式： 2*5 值： 10 使⽤： 乘法运算  
如果你还需要其他的数学计算或者有任何问题，请随时告诉我！  

#### 4.5.3 FewShotChatMessagePromptTemplate的使用

除了FewShotPromptTemplate之外，FewShotChatMessagePromptTemplate是专门为 聊天对话场  
景 设计的少样本（few-shot）提示模板，它继承自 FewShotPromptTemplate ，但针对聊天消息的格  
式进行了优化。  
特点：  
自动将示例格式化为聊天消息（HumanMessage / AIMessage 等）  
输出结构化聊天消息（List[BaseMessage] ）  
保留对话轮次结构  
举例1：基本结构  

````
1
from langchain.prompts import (
````


<!-- PDF 第 63 页 -->


````
2
    FewShotChatMessagePromptTemplate,
3
    ChatPromptTemplate
4
)
5
6
# 1.示例消息格式
7
examples = [
8
    {"input": "1+1等于几？", "output": "1+1等于2"},
9
    {"input": "法国的首都是？", "output": "巴黎"}
10
]
11
12
# 2.定义示例的消息格式提示词模版
13
msg_example_prompt = ChatPromptTemplate.from_messages([
14
    ("human", "{input}"),
15
    ("ai", "{output}"),
16
])
17
18
# 3.定义FewShotChatMessagePromptTemplate对象
19
few_shot_prompt = FewShotChatMessagePromptTemplate(
20
    example_prompt=msg_example_prompt,
21
    examples=examples
22
)
23
# 4.输出格式化后的消息
24
print(few_shot_prompt.format())
1
Human: 1+1等于几？
2
AI: 1+1等于2
3
Human: 法国的首都是？
4
AI: 巴黎
````

举例2：  
使用方式：将原始输入和被选中的示例组一起加入Chat提示词模版中。  

````
1
# 1.导入相关包
2
from langchain_core.prompts import (FewShotChatMessagePromptTemplate, 
ChatPromptTemplate)
3
4
# 2.定义示例组
5
examples = [
6
    {"input": "2🦜2", "output": "4"},
7
    {"input": "2🦜3", "output": "8"},
8
]
9
10
# 3.定义示例的消息格式提示词模版
11
example_prompt = ChatPromptTemplate.from_messages([
12
    ('human', '{input} 是多少?'), 
13
    ('ai', '{output}')
14
])
15
16
# 4.定义FewShotChatMessagePromptTemplate对象
17
few_shot_prompt = FewShotChatMessagePromptTemplate(
18
    examples=examples,  # 示例组
19
    example_prompt=example_prompt,  # 示例提示词词模版
````


<!-- PDF 第 64 页 -->


````
20
)
21
# 5.输出完整提示词的消息模版
22
final_prompt = ChatPromptTemplate.from_messages(
23
    [
24
        ('system', '你是一个数学奇才'),
25
        few_shot_prompt,
26
        ('human', '{input}'),
27
    ]
28
)
29
30
#6.提供大模型
31
import os
32
import dotenv
33
from langchain_openai import ChatOpenAI
34
35
dotenv.load_dotenv()
36
37
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
38
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
39
40
chat_model = ChatOpenAI(model="gpt-4o-mini",
41
                        temperature=0.4)
42
43
chat_model.invoke(final_prompt.invoke(input="2🦜4")).content
````

'2🦜4 等于 16。'  
举例3：与前面类似  

````
1
# 1.导入相关包
2
from langchain_core.prompts import (FewShotChatMessagePromptTemplate, 
ChatPromptTemplate)
3
4
# 2.定义示例组
5
examples = [
6
    {"input": "2+2", "output": "4"},
7
    {"input": "2+3", "output": "5"},
8
]
9
10
# 3.定义示例的消息格式提示词模版
11
example_prompt = ChatPromptTemplate.from_messages([('human', 'What is {input}?'), ('ai', 
'{output}')])
12
13
# 4.定义FewShotChatMessagePromptTemplate对象
14
few_shot_prompt = FewShotChatMessagePromptTemplate(
15
    examples=examples,  # 示例组
16
    example_prompt=example_prompt,  # 示例提示词词模版
17
)
18
# 5.输出完整提示词的消息模版
19
final_prompt = ChatPromptTemplate.from_messages(
20
    [
21
        ('system', 'You are a helpful AI Assistant'),
22
        few_shot_prompt,
````


<!-- PDF 第 65 页 -->


````
23
        ('human', '{input}'),
24
    ]
25
)
26
# 6.格式化完整消息
27
#final_prompt.format(input="What is 4+4?")
28
# 或者
29
final_prompt.format_messages(input="What is 4+4?")
````

[SystemMessage(content=8You are a helpful AI Assistant8, additional_kwargs={},  
response_metadata={}),  
HumanMessage(content=8What is 2+2?', additional_kwargs={}, response_metadata={}),  
AIMessage(content=848, additional_kwargs={}, response_metadata={}),  
HumanMessage(content=8What is 2+3?', additional_kwargs={}, response_metadata={}),  
AIMessage(content=858, additional_kwargs={}, response_metadata={}),  
HumanMessage(content=8What is 4+4?', additional_kwargs={}, response_metadata={})]  

#### 4.5.4 Example selectors(示例选择器)

前面FewShotPromptTemplate的特点是，无论输入什么问题，都会包含全部示例。在实际开发中，我  
们可以根据当前输入，使用示例选择器，从大量候选示例中选取最相关的示例子集。  
使用的好处：避免盲目传递所有示例，减少 token 消耗的同时，还可以提升输出效果。  
示例选择策略：语义相似选择、长度选择、最大边际相关示例选择等  
语义相似选择：通过余弦相似度等度量方式评估语义相关性，选择与输入问题最相似的 k 个示  
例。  
长度选择：根据输入文本的长度，从候选示例中筛选出长度最匹配的示例。增强模型对文本结构的  
理解。比语义相似度计算更轻量，适合对响应速度要求高的场景。  
最大边际相关示例选择：优先选择与输入问题语义相似的示例；同时，通过惩罚机制避免返回同质  
化的内容  
余弦相似度是通过计算两个向量的夹⻆余弦值来衡量它们的相似性。它的值范围在-1到1之  
间：当两个向量⽅向相同时值为1；夹⻆为90°时值为0；⽅向完全相反时为-1。  
数学表达式：余弦相似度 = (A·B) / (||A|| * ||B||)。其中A·B是点积，||A||和||B||是向量的模（⻓  
度）。  
举例1：  

````
1
pip install chromadb
1
# 1.导入相关包
2
from langchain_community.vectorstores import Chroma
3
from langchain_core.example_selectors import SemanticSimilarityExampleSelector
4
import os
5
import dotenv
6
from langchain_openai import OpenAIEmbeddings
7
8
dotenv.load_dotenv()
9
10
# 2.定义嵌入模型
11
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
````


<!-- PDF 第 66 页 -->


````
12
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
13
14
embeddings_model = OpenAIEmbeddings(
15
    model="text-embedding-ada-002"
16
)
17
18
# 3.定义示例组
19
examples = [
20
    {
21
        "question": "谁活得更久，穆罕默德·阿里还是艾伦·图灵?",
22
        "answer": """
23
        接下来还需要问什么问题吗？
24
        追问：穆罕默德·阿里去世时多大年纪？
25
        中间答案：穆罕默德·阿里去世时享年74岁。
26
        """,
27
    },
28
    {
29
        "question": "craigslist的创始人是什么时候出生的？",
30
        "answer": """
31
        接下来还需要问什么问题吗？
32
        追问：谁是craigslist的创始人？
33
        中级答案：Craigslist是由克雷格·纽马克创立的。
34
        """,
35
    },
36
    {
37
        "question": "谁是乔治·华盛顿的外祖父？",
38
        "answer": """
39
        接下来还需要问什么问题吗？
40
        追问：谁是乔治·华盛顿的母亲？
41
        中间答案：乔治·华盛顿的母亲是玛丽·鲍尔·华盛顿。
42
        """,
43
    },
44
    {
45
        "question": "《大白鲨》和《皇家赌场》的导演都来自同一个国家吗？",
46
        "answer": """
47
        接下来还需要问什么问题吗？
48
        追问：《大白鲨》的导演是谁？
49
        中级答案：《大白鲨》的导演是史蒂文·斯皮尔伯格。
50
        """,
51
    },
52
]
53
54
# 4.定义示例选择器
55
example_selector = SemanticSimilarityExampleSelector.from_examples(
56
    # 这是可供选择的示例列表
57
    examples,
58
    # 这是用于生成嵌入的嵌入类，用于衡量语义相似性
59
    embeddings_model,
60
    # 这是用于存储嵌入并进行相似性搜索的 VectorStore 类
61
    Chroma,
62
    # 这是要生成的示例数量
63
    k=1,
64
)
65
66
# 选择与输入最相似的示例
````


<!-- PDF 第 67 页 -->


````
67
question = "玛丽·鲍尔·华盛顿的父亲是谁?"
68
selected_examples = example_selector.select_examples({"question": question})
69
print(f"与输入最相似的示例：{selected_examples}")
70
71
# for example in selected_examples:
72
#     print("\n")
73
#     for k, v in example.items():
74
#         print(f"{k}: {v}")
````

question: 谁是乔治·华盛顿的外祖⽗？  
answer:  
接下来还需要问什么问题吗？  
追问：谁是乔治·华盛顿的⺟亲？  
中间答案：乔治·华盛顿的⺟亲是玛丽·鲍尔·华盛顿  
举例2：结合 FewShotPromptTemplate 使用  
这里使用FAISS，需安装：  

````
1
pip install faiss-cpu
2
#或
3
conda install faiss-cpu
1
# 1.导入相关包
2
from langchain_community.vectorstores import FAISS
3
from langchain_core.example_selectors import SemanticSimilarityExampleSelector
4
from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate
5
from langchain_openai import OpenAIEmbeddings
6
7
# 2.定义示例提示词模版
8
example_prompt = PromptTemplate.from_template(
9
    template="Input: {input}\nOutput: {output}",
10
)
11
12
# 3.创建一个示例提示词模版
13
examples = [
14
    {"input": "高兴", "output": "悲伤"},
15
    {"input": "高", "output": "矮"},
16
    {"input": "长", "output": "短"},
17
    {"input": "精力充沛", "output": "无精打采"},
18
    {"input": "阳光", "output": "阴暗"},
19
    {"input": "粗糙", "output": "光滑"},
20
    {"input": "干燥", "output": "潮湿"},
21
    {"input": "富裕", "output": "贫穷"},
22
]
23
24
# 4.定义嵌入模型
25
embeddings = OpenAIEmbeddings(
26
    model="text-embedding-ada-002"
27
)
28
29
# 5.创建语义相似性示例选择器
````


<!-- PDF 第 68 页 -->


````
30
example_selector = SemanticSimilarityExampleSelector.from_examples(
31
    examples,
32
    embeddings,
33
    FAISS,
34
    k=2,
35
)
36
#或者
37
#example_selector = SemanticSimilarityExampleSelector(
38
#    examples,
39
#    embeddings,
40
#    FAISS,
41
#    k=2
42
#)
43
44
# 6.定义小样本提示词模版
45
similar_prompt = FewShotPromptTemplate(
46
    example_selector=example_selector,
47
    example_prompt=example_prompt,
48
    prefix="给出每个词组的反义词",
49
    suffix="Input: {word}\nOutput:",
50
    input_variables=["word"],
51
)
52
53
response = similar_prompt.invoke({"word":"忧郁"})
54
print(response.text)
````

给出每个词组的反义词  
Input: ⾼兴  
Output: 悲伤  
Input: 阳光  
Output: 阴暗  
Input: 忧郁  
Output:  

### 4.6 具体使用：PipelinePromptTemplate(了解)

用于将多个提示模板按顺序组合成处理管道，实现分阶段、模块化的提示构建。它的核心作用类似于软  
件开发中的管道模式（Pipeline Pattern），通过串联多个提示处理步骤，实现复杂的提示生成逻辑。  
特点：  
将复杂提示拆解为多个处理阶段，每个阶段使用独立的提示模板  
前一个模板的输出作为下一个模板的输入变量  
使用场景：解决单一超大提示模板难以维护的问题  
说明：PipelinePromptTemplate在langchain 0.3.22版本中被标记为过时，在 langchain-core==1.0  
之前不会删除它。  
https://python.langchain.com/api_reference/core/prompts/langchain_core.prompts.pipeline.Pi  
pelinePromptTemplate.html  

<!-- PDF 第 69 页 -->

举例：  

````
1
from langchain_core.prompts.pipeline import PipelinePromptTemplate
2
from langchain_core.prompts.prompt import PromptTemplate
3
4
5
# 阶段1：问题分析
6
analysis_template = PromptTemplate.from_template("""
7
分析这个问题：{question}
8
关键要素：
9
""")
10
11
# 阶段2：知识检索
12
retrieval_template = PromptTemplate.from_template("""
13
基于以下要素搜索资料：
14
{analysis_result}
15
搜索关键词：
16
""")
17
18
# 阶段3：生成最终回答
19
answer_template = PromptTemplate.from_template("""
20
综合以下信息回答问题：
21
{retrieval_result}
22
最终答案：
23
""")
24
25
# 构建管道
26
pipeline = PipelinePromptTemplate(
27
    final_prompt=answer_template,
28
    pipeline_prompts=[
29
        ("analysis_result", analysis_template),
30
        ("retrieval_result", retrieval_template)
31
    ]
32
)
33
34
print(pipeline.format(question="量子计算的优势是什么？"))
````

综合以下信息回答问题：  
基于以下要素搜索资料：  
分析这个问题：量⼦计算的优势是什么？  
关键要素：  
搜索关键词：  
最终答案：  
上述代码执行时，提示PipelinePromptTemplate已过时，代码更新如下：  

````
1
from langchain_core.prompts.prompt import PromptTemplate
2
3
# 阶段1：问题分析
4
analysis_template = PromptTemplate.from_template("""
````


<!-- PDF 第 70 页 -->


````
5
分析这个问题：{question}
6
关键要素：
7
""")
8
9
# 阶段2：知识检索
10
retrieval_template = PromptTemplate.from_template("""
11
基于以下要素搜索资料：
12
{analysis_result}
13
搜索关键词：
14
""")
15
16
# 阶段3：生成最终回答
17
answer_template = PromptTemplate.from_template("""
18
综合以下信息回答问题：
19
{retrieval_result}
20
最终答案：
21
""")
22
23
# 逐步执行管道提示
24
pipeline_prompts = [
25
    ("analysis_result", analysis_template),
26
    ("retrieval_result", retrieval_template)
27
]
28
29
30
my_input = {"question": "量子计算的优势是什么？"}
31
32
# print(pipeline_prompts)
33
34
# [('analysis_result', PromptTemplate(input_variables=['question'], input_types={}, 
partial_variables={}, template='\n分析这个问题：{question}\n关键要素：\n')), ('retrieval_result', 
PromptTemplate(input_variables=['analysis_result'], input_types={}, partial_variables={}, 
template='\n基于以下要素搜索资料：\n{analysis_result}\n搜索关键词：\n'))]
35
36
for name, prompt in pipeline_prompts:
37
    # 调用当前提示模板并获取字符串结果
38
    result = prompt.invoke(my_input).to_string()
39
    # 将结果添加到输入字典中供下一步使用
40
    my_input[name] = result
41
42
# 生成最终答案
43
my_output = answer_template.invoke(my_input).to_string()
44
print(my_output)
````


### 4.7 具体使用：自定义提示词模版(了解)

在创建prompt时，我们也可以按照自己的需求去创建自定义的提示模版。  
步骤：  
自定义类继承提示词基类模版BasePromptTemplate  
重写format、format_prompt、from_template方法  

<!-- PDF 第 71 页 -->

举例：  

````
1
# 1.导入相关包
2
from typing import List, Dict, Any
3
from langchain.prompts import BasePromptTemplate
4
from langchain.prompts import PromptTemplate
5
from langchain.schema import PromptValue
6
7
#  2.自定义提示词模版
8
class SimpleCustomPrompt(BasePromptTemplate):
9
    """简单自定义提示词模板"""
10
    template: str
11
12
    def __init__(self, template: str, **kwargs):
13
        # 使用PromptTemplate解析输入变量
14
        prompt = PromptTemplate.from_template(template)
15
16
        super().__init__(
17
            input_variables=prompt.input_variables,
18
            template=template,
19
            **kwargs
20
        )
21
22
    def format(self, **kwargs: Any) -> str:
23
        """格式化提示词"""
24
        # print("kwargs:", kwargs)
25
        # print("self.template:", self.template)
26
27
        return self.template.format(**kwargs)
28
29
    def format_prompt(self, **kwargs: Any) -> PromptValue:
30
        """实现抽象方法"""
31
        return PromptValue(text=self.format(**kwargs))
32
33
    @classmethod
34
    def from_template(cls, template: str, **kwargs) -> "SimpleCustomPrompt":
35
        """从模板创建实例"""
36
        return cls(template=template, **kwargs)
37
38
# 3.使用自定义提示词模版
39
custom_prompt = SimpleCustomPrompt.from_template(
40
    template="请回答关于{subject}的问题：{question}"
41
)
42
43
#  4.格式化提示词
44
formatted = custom_prompt.format(
45
    subject="人工智能", 
46
    question="什么是LLM？"
47
)
48
49
print(formatted)
````

请回答关于⼈⼯智能的问题：什么是LLM？  

<!-- PDF 第 72 页 -->


### 4.8 从文档中加载Prompt(了解)

一方面，将想要设定prompt所支持的格式保存为JSON或者YAML格式文件。  
另一方面，通过读取指定路径的格式化文件，获取相应的prompt。  
目的与使用场景：  
为了便于共享、存储和加强对prompt的版本控制。  
当我们的prompt模板数据较大时，我们可以使用外部导入的方式进行管理和维护。  

#### 4.8.1 yaml格式提示词

asset下创建yaml文件：prompt.yaml  

````
1
_type:
2
    "prompt"
3
input_variables:
4
    ["name","what"]
5
template:
6
    "请给{name}讲一个关于{what}的故事"
````

代码：  

````
1
from langchain_core.prompts import load_prompt
2
from dotenv import load_dotenv
3
4
load_dotenv()
5
6
prompt = load_prompt("asset/prompt.yaml", encoding="utf-8")
7
# print(prompt)
8
print(prompt.format(name="年轻人", what="滑稽"))
````

请给年轻⼈讲⼀个关于滑稽的笑话  

#### 4.8.2 json格式提示词

asset下创建json文件：prompt.json  

````
1
{
2
  "_type": "prompt",
3
  "input_variables": ["name", "what"],
4
  "template": "请{name}讲一个{what}的故事。"
5
}
````

代码：  

<!-- PDF 第 73 页 -->


````
1
from langchain_core.prompts import load_prompt
2
from dotenv import load_dotenv
3
4
load_dotenv()
5
6
prompt = load_prompt("asset/prompt.json",encoding="utf-8")
7
print(prompt.format(name="张三",what="搞笑的"))
````

请张三讲⼀个搞笑的的故事。  

## 5、Model I/O之Output Parsers

语言模型返回的内容通常都是字符串的格式（文本格式），但在实际AI应用开发过程中，往往希望  
model可以返回更直观、更格式化的内容，以确保应用能够顺利进行后续的逻辑处理。此时，  
LangChain提供的输出解析器就派上用场了。  
输出解析器（Output Parser）负责获取 LLM 的输出并将其转换为更合适的格式。这在应用开发中及其  
重要。  

### 5.1 输出解析器的分类

LangChain有许多不同类型的输出解析器  
StrOutputParser ：字符串解析器  
JsonOutputParser ：JSON解析器，确保输出符合特定JSON对象格式  
XMLOutputParser ：XML解析器，允许以流行的XML格式从LLM获取结果  
CommaSeparatedListOutputParser ：CSV解析器，模型的输出以逗号分隔，以列表形式返回输出  
DatetimeOutputParser ：日期时间解析器，可用于将 LLM 输出解析为日期时间格式  
除了上述常用的输出解析器之外，还有：  
EnumOutputParser ：枚举解析器，将LLM的输出，解析为预定义的枚举值  
StructuredOutputParser ：将非结构化文本转换为预定义格式的结构化数据（如字典）  
OutputFixingParser ：输出修复解析器，用于自动修复格式错误的解析器，比如将返回的不符合  
预期格式的输出，尝试修正为正确的结构化数据（如 JSON）  
RetryOutputParser ：重试解析器，当主解析器（如 JSONOutputParser）因格式错误无法解析  
LLM 的输出时，通过调用另一个 LLM 自动修正错误，并重新尝试解析  

### 5.2 具体解析器的使用


#### ① 字符串解析器 StrOutputParser

StrOutputParser 简单地将任何输入转换为字符串。它是一个简单的解析器，从结果中提取content字  
段  
举例：将一个对话模型的输出结果，解析为字符串输出  

<!-- PDF 第 74 页 -->


````
1
from langchain_core.messages import HumanMessage, SystemMessage
2
from langchain_core.output_parsers import StrOutputParser
3
4
import os
5
import dotenv
6
from langchain_openai import ChatOpenAI
7
8
dotenv.load_dotenv()
9
10
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
11
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
12
13
chat_model = ChatOpenAI(model="gpt-4o-mini")
1
messages = [
2
    SystemMessage(content="将以下内容从英语翻译成中文"),
3
    HumanMessage(content="It's a nice day today"),
4
]
5
6
result = chat_model.invoke(messages)
7
print(type(result))
8
print(result)
9
10
parser = StrOutputParser()
11
#使用parser处理model返回的结果
12
response = parser.invoke(result)
13
print(type(response))
14
print(response)
````

&lt;class 8langchain_core.messages.ai.AIMessage8&gt;  
content=8今天是个好天。' additional_kwargs={8refusal8: None} response_metadata=  
{8token_usage8: {8completion_tokens8: 7, 8prompt_tokens8: 25, 8total_tokens8: 32,  
8completion_tokens_details8: {8accepted_prediction_tokens8: 0, 8audio_tokens8: 0,  
8reasoning_tokens8: 0, 8rejected_prediction_tokens8: 0}, 8prompt_tokens_details8:  
{8audio_tokens8: 0, 8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-mini-2024-07-188,  
8system_fingerprint8: 8fp_efad92c60b8, 8id8: 8chatcmpl-BpPd126GlvwFI3TpL2EMaInxruhk08,  
8service_tier8: None, 8finish_reason8: 8stop8, 8logprobs8: None} id=8run--690e05f2-39ad-4ff7-  
98fd-ef3ad00e6133-08 usage_metadata={8input_tokens8: 25, 8output_tokens8: 7,  
8total_tokens8: 32, 8input_token_details8: {8audio8: 0, 8cache_read8: 0}, 8output_token_details8:  
{8audio8: 0, 8reasoning8: 0}}  
&lt;class 8str8&gt;  
今天是个好天。  

<!-- PDF 第 75 页 -->


#### ② JSON解析器 JsonOutputParser

JsonOutputParser，即JSON输出解析器，是一种用于将大模型的自由文本输出转换为结构化JSON数  
据的工具。  
适合场景：特别适用于需要严格结构化输出的场景，比如 API 调用、数据存储或下游任务处理。  
实现方式  
方式1：用户自己通过提示词指明返回Json格式  
方式2：借助JsonOutputParser的get_format_instructions() ，生成格式说明，指导模型输出  
JSON 结构  
举例1：  

````
1
from langchain_core.output_parsers import JsonOutputParser
2
from langchain_core.prompts import ChatPromptTemplate
3
4
chat_model = ChatOpenAI(model="gpt-4o-mini")
5
6
chat_prompt_template = ChatPromptTemplate.from_messages([
7
    ("system","你是一个靠谱的{role}"),
8
    ("human","{question}")
9
])
10
11
parser = JsonOutputParser()
12
13
# 方式1：
14
result = chat_model.invoke(chat_prompt_template.format_messages(role="人工智能专
家",question="人工智能用英文怎么说？问题用q表示，答案用a表示，返回一个JSON格式"))
15
print(result)
16
print(type(result))
17
18
parser.invoke(result)
19
20
# 方式2：
21
# chain = chat_prompt_template | chat_model | parser
22
# chain.invoke({"role":"人工智能专家","question" : "人工智能用英文怎么说？问题用q表示，答案用a
表示，返回一个JSON格式"})
````

content=8json\n{\n  7q7: "⼈⼯智能⽤英⽂怎么说？7,\n  7a7: 7Artificial Intelligence7\n}\n```8  
additional_kwargs={8refusal8: None} response_metadata={8token_usage8:  
{8completion_tokens8: 28, 8prompt_tokens8: 40, 8total_tokens8: 68,  
8completion_tokens_details8: {8accepted_prediction_tokens8: 0, 8audio_tokens8: 0,  
8reasoning_tokens8: 0, 8rejected_prediction_tokens8: 0}, 8prompt_tokens_details8:  
{8audio_tokens8: 0, 8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-mini-2024-07-188,  
8system_fingerprint8: 8fp_efad92c60b8, 8id8: 8chatcmpl-ByBTRPL6LKkHJgsjbRwVawe1L92jJ8,  
8service_tier8: None, 8finish_reason8: 8stop8, 8logprobs8: None} id=8run--aadc94df-3608-4b1b-  
adf6-4a53ef8b640c-08 usage_metadata={8input_tokens8: 40, 8output_tokens8: 28,  
8total_tokens8: 68, 8input_token_details8: {8audio8: 0, 8cache_read8: 0}, 8output_token_details8:  
{8audio8: 0, 8reasoning8: 0}}  
&lt;class 8langchain_core.messages.ai.AIMessage8&gt;  
{8q8: '⼈⼯智能⽤英⽂怎么说？', 8a8: 8Artificial Intelligence8}  

<!-- PDF 第 76 页 -->

举例2：使用指定的JSON格式  

````
1
from langchain_core.output_parsers import JsonOutputParser
2
3
output_parser = JsonOutputParser()
4
# 返回一些指令或模板，这些指令告诉系统如何解析或格式化输出数据
5
format_instructions = output_parser.get_format_instructions()
6
print(format_instructions)
````

基于此：  

````
1
# 引入依赖包
2
from langchain_core.output_parsers import JsonOutputParser
3
from langchain_core.prompts import PromptTemplate
4
5
# 初始化语言模型
6
chat_model = ChatOpenAI(model="gpt-4o-mini")
7
8
joke_query = "告诉我一个笑话。"
9
10
# 定义Json解析器
11
parser = JsonOutputParser()
12
13
# 定义提示词模版
14
# 注意，提示词模板中需要部分格式化解析器的格式要求format_instructions
15
prompt = PromptTemplate(
16
    template="回答用户的查询.\n{format_instructions}\n{query}\n",
17
    input_variables=["query"],
18
    partial_variables={"format_instructions": parser.get_format_instructions()},
19
)
20
21
# 5.使用LCEL语法组合一个简单的链
22
chain = prompt | chat_model | parser
23
# 6.执行链
24
output = chain.invoke({"query": "给我讲一个笑话"})
25
print(output)
````

{8joke8: '为什么海洋总是咸的？因为它有太多的"海"湿的事情发⽣！'}  

#### ③ XML解析器 XMLOutputParser

XMLOutputParser，将模型的自由文本输出转换为可编程处理的 XML 数据。  
如何实现：在 PromptTemplate 中指定 XML 格式要求，让模型返回 &lt;tag&gt;content&lt;/tag&gt; 形式的数  
据。  
注意：XMLOutputParser 不会直接将模型的输出保持为原始XML字符串，而是会解析XML并转换成  
Python字典（或类似结构化的数据）。目的是为了方便程序后续处理数据，而不是单纯保留XML格  
式。  

<!-- PDF 第 77 页 -->

举例1：不使用XMLOutputParser，通过大模型的能力，返回xml格式数据  

````
1
# 初始化语言模型
2
chat_model = ChatOpenAI(model="gpt-4o-mini")
3
4
# 测试模型的xml解析效果
5
actor_query = "生成汤姆·汉克斯的简短电影记录"
6
output = chat_model.invoke(f"""{actor_query}请将影片附在<movie></movie>标签中"""
7
)
8
print(type(output))  # <class 'langchain_core.messages.ai.AIMessage'>
9
print(output.content)
1
<class 'langchain_core.messages.ai.AIMessage'>
2
以下是汤姆·汉克斯的一些著名电影记录，使用了`<movie></movie>`标签：
3
4
<movie>
5
<title>大白鲨</title>
6
<year>1975</year>
7
<description>汤姆·汉克斯并未参演该片，但它代表了他所崇拜的早期冒险和恐怖电影。
</description>
8
</movie>
9
10
<movie>
11
<title>费城故事</title>
12
<year>1993</year>
13
<description>汉克斯在片中饰演一名因碍于艾滋病而遭受歧视的律师，展现了强大的表演能力。
</description>
14
</movie>
15
16
<movie>
17
<title>拯救大兵瑞恩</title>
18
<year>1998</year>
19
<description>汤姆·汉克斯在这部二战电影中饰演一位军官，领导小队寻找失踪士兵，表现出勇
气与人性。</description>
20
</movie>
21
22
<movie>
23
<title>阿甘正传</title>
24
<year>1994</year>
25
<description>汉克斯饰演智力有所缺陷的阿甘，凭借其纯真和毅力走过了动荡的历史，成为经典
角色。</description>
26
</movie>
27
28
<movie>
29
<title>云图</title>
30
<year>2012</year>
31
<description>这部作品展示了不同历史时期的人物，汉克斯在其中扮演多个角色，体现了人与时
间的关系。</description>
32
</movie>
33
34
<movie>
````


<!-- PDF 第 78 页 -->


````
35
<title>大地惊雷</title>
36
<year>2000</year>
37
<description>汉克斯在这部影片中担任制片人和主演，讲述了关于希望与重生的感人故事。
</description>
38
</movie>
39
40
<movie>
41
<title>西线无战事</title>
42
<year>2022</year>
43
<description>虽然汉克斯并没有在片中出演，但作为制片人，他对反战主题的传播作出贡献。
</description>
44
</movie>
45
46
这些电影展示了汤姆·汉克斯在不同时期所做出的多样化和深刻的艺术贡献。
````

举例2：体会XMLOutputParser的格式  

````
1
from langchain_core.output_parsers import XMLOutputParser
2
3
output_parser = XMLOutputParser()
4
# 返回一些指令或模板，这些指令告诉系统如何解析或格式化输出数据
5
format_instructions = output_parser.get_format_instructions()
6
print(format_instructions)
1
The output should be formatted as a XML file.
2
1. Output should conform to the tags below.
3
2. If tags are not given, make them on your own.
4
3. Remember to always open and close all the tags.
5
6
As an example, for the tags ["foo", "bar", "baz"]:
7
1. String "<foo>
8
   <bar>
9
      <baz></baz>
10
   </bar>
11
</foo>" is a well-formatted instance of the schema.
12
2. String "<foo>
13
   <bar>
14
   </foo>" is a badly-formatted instance.
15
3. String "<foo>
16
   <tag>
17
   </tag>
18
</foo>" is a badly-formatted instance.
19
20
Here are the output tags:
21
```
22
None
23
```
````

举例3：XMLOutputParser 的使用  

<!-- PDF 第 79 页 -->


````
1
# 1.导入相关包
2
from langchain_core.output_parsers import XMLOutputParser
3
from langchain_core.prompts import PromptTemplate
4
from langchain_openai import ChatOpenAI
5
6
# 2. 初始化语言模型
7
chat_model = ChatOpenAI(model="gpt-4o-mini")
8
9
# 3.测试模型的xml解析效果
10
actor_query = "生成汤姆·汉克斯的简短电影记录,使用中文回复"
11
12
# 4.定义XMLOutputParser对象
13
parser = XMLOutputParser()
14
15
# 5.定义提示词模版对象
16
# prompt = PromptTemplate(
17
#    template="{query}\n{format_instructions}",
18
#    input_variables=["query","format_instructions"],
19
#    partial_variables={"format_instructions": parser.get_format_instructions()},
20
#)
21
22
prompt_template = PromptTemplate.from_template("{query}\n{format_instructions}")
23
24
prompt_template1 = 
prompt_template.partial(format_instructions=parser.get_format_instructions())
25
26
response = chat_model.invoke(prompt_template1.format(query=actor_query))
27
print(response.content)
1
<汤姆汉克斯电影记录>
2
<电影>
3
<名称>阿甘正传</名称>
4
<年份>1994</年份>
5
<角色>福里斯特·甘</角色>
6
<类型>剧情/喜剧</类型>
7
</电影>
8
<电影>
9
<名称>拯救大兵瑞恩</名称>
10
<年份>1998</年份>
11
<角色>米勒上尉</角色>
12
<类型>战争/剧情</类型>
13
</电影>
14
<电影>
15
<名称>沉默的羔羊</名称>
16
<年份>2001</年份>
17
<角色>查克·诺兰</角色>
18
<类型>冒险/剧情</类型>
19
</电影>
20
<电影>
21
<名称>角斗士</名称>
22
<年份>2000</年份>
23
<角色>罗马指挥官</角色>
````


<!-- PDF 第 80 页 -->


````
24
<类型>历史/剧情</类型>
25
</电影>
26
<电影>
27
<名称>大兵瑞恩</名称>
28
<年份>1998</年份>
29
<角色>米奇·布朗</角色>
30
<类型>战争/动作</类型>
31
</电影>
32
</汤姆汉克斯电影记录>
````

继续：  

````
1
# 方式1
2
response = chat_model.invoke(prompt_template1.format(query=actor_query))
3
result = parser.invoke(response)
4
print(result)
5
print(type(result))
6
7
# 方式2
8
# chain = prompt_template1 | chat_model | parser
9
# result = chain.invoke({"query":actor_query})
10
# print(result)
11
# print(type(result))
````

{'电影记录': [{'演员': [{'名字': '汤姆·汉克斯'}, {'代表作品': [{'电影': [{'标题': '阿⽢正传'}, {'年份':  
'1994'}, {'简介': '讲述了⼀个智⼒简单却拥有传奇⼈⽣的男⼦阿⽢的故事。'}]}, {'电影': [{'标题': '拯救  
⼤兵瑞恩'}, {'年份': '1998'}, {'简介': '⼀⽀美国小队在诺曼底登陆后，深⼊敌后，寻找并拯救被困的  
⼠兵瑞恩的故事。'}]}, {'电影': [{'标题': '绿⾊⾥小屋'}, {'年份': '1999'}, {'简介': '改编⾃斯蒂芬·⾦的小  
说，讲述了⼀位狱警与⼀名死刑犯之间的奇妙关系。'}]}, {'电影': [{'标题': '玩具总动员'}, {'年份':  
'1995'}, {'简介': '讲述了玩具在主⼈不在时的冒险故事，是⾸部全电脑动画电影。'}]}]}]}]}  
&lt;class 8dict8&gt;  
举例4：与前例类似  

````
1
from langchain_openai import ChatOpenAI
2
from langchain_core.prompts import PromptTemplate
3
from langchain_core.output_parsers import XMLOutputParser
4
5
6
model = ChatOpenAI(model="gpt-4o-mini")
7
8
actor_query = "生成周星驰的简化电影作品列表，按照最新的时间降序，必要时使用中文"
9
# 设置解析器 + 将指令注入提示模板。
10
parser = XMLOutputParser()
11
prompt = PromptTemplate(
12
    template="回答用户的查询。\n{format_instructions}\n{query}\n",
13
    input_variables=["query"],
14
    partial_variables={"format_instructions": parser.get_format_instructions()},
15
)
16
````


<!-- PDF 第 81 页 -->


````
17
chain = prompt | model | parser
18
output = chain.invoke({"query": actor_query})
19
print(output)
1
{'周星驰电影作品列表': [{'电影': [{'标题': '西游伏妖篇'}, {'年份': '2017'}]}, {'电影': [{'标题': '美人鱼'}, 
{'年份': '2016'}]}, {'电影': [{'标题': '长江7号'}, {'年份': '2008'}]}, {'电影': [{'标题': '大话西游之仙履奇
缘'}, {'年份': '1995'}]}, {'电影': [{'标题': '国产凌凌漆'}, {'年份': '1994'}]}, {'电影': [{'标题': '逃学威龙'}, 
{'年份': '1991'}]}]}
````


#### ④ 列表解析器 CommaSeparatedListOutputParser

列表解析器：利用此解析器可以将模型的文本响应转换为一个用逗号分隔的列表（List[str]）。  
举例1：  

````
1
from langchain_core.output_parsers import CommaSeparatedListOutputParser
2
3
output_parser = CommaSeparatedListOutputParser()
4
5
# 返回一些指令或模板，这些指令告诉系统如何解析或格式化输出数据
6
format_instructions = output_parser.get_format_instructions()
7
print(format_instructions)
8
9
messages = "大象,猩猩,狮子"
10
result = output_parser.parse(messages)
11
print(result)
12
print(type(result))
````

Your response should be a list of comma separated values, eg: foo, bar, baz or  

````
foo,bar,baz
````

['⼤象', '猩猩', '狮⼦']  
&lt;class 8list8&gt;  
举例2：  

````
1
from langchain_core.prompts import PromptTemplate
2
from langchain_openai import ChatOpenAI
3
from langchain.output_parsers import CommaSeparatedListOutputParser
4
5
# 初始化语言模型
6
chat_model = ChatOpenAI(model="gpt-4o-mini")
7
8
# 创建解析器
9
output_parser = CommaSeparatedListOutputParser()
10
11
# 创建LangChain提示模板
12
chat_prompt = PromptTemplate.from_template(
13
    "生成5个关于{text}的列表.\n\n{format_instructions}",
````


<!-- PDF 第 82 页 -->


````
14
    partial_variables={
15
    "format_instructions": output_parser.get_format_instructions()
16
    })
17
18
# 提示模板与输出解析器传递输出
19
# chat_prompt = 
chat_prompt.partial(format_instructions=output_parser.get_format_instructions())
20
21
# 将提示和模型合并以进行调用
22
chain = chat_prompt | chat_model | output_parser
23
res = chain.invoke({"text": "电影"})
24
print(res)
25
print(type(res))
````

['经典电影', '现代电影', '动作电影', '爱情电影', '科幻电影']  
&lt;class 8list8&gt;  
举例3：  

````
1
from langchain.prompts.chat import HumanMessagePromptTemplate
2
from langchain_core.prompts import ChatPromptTemplate
3
from langchain_openai import ChatOpenAI
4
from langchain.output_parsers import CommaSeparatedListOutputParser
5
6
# 初始化语言模型
7
chat_model = ChatOpenAI(model="gpt-4o-mini")
8
9
output_parser = CommaSeparatedListOutputParser()
10
11
chat_prompt = ChatPromptTemplate.from_messages([
12
    ("human", "{request}\n{format_instructions}")
13
    # HumanMessagePromptTemplate.from_template("{request}\n{format_instructions}"),
14
])
15
16
# model_request = chat_prompt.format_messages(
17
#     request="给我5个心情",
18
#     format_instructions=output_parser.get_format_instructions()
19
# )
20
21
#方式1：
22
# result = chat_model.invoke(model_request)
23
#
24
# resp = output_parser.parse(result.content)
25
# print(resp)
26
# print(type(resp))
27
28
# 方式2：
29
# result = chat_model.invoke(model_request)
30
# resp = output_parser.invoke(result)
31
# print(resp)
32
# print(type(resp))
33
34
# 方式3：
````


<!-- PDF 第 83 页 -->


````
35
chain = chat_prompt | chat_model | output_parser
36
resp = chain.invoke({"request": "给我5个心情", "format_instructions": 
output_parser.get_format_instructions()})
37
print(resp)
38
print(type(resp))
````

['快乐', '忧伤', '愤怒', '兴奋', '宁静']  
&lt;class 8list8&gt;  

#### ⑤ 日期解析器 DatetimeOutputParser (了解)

利用此解析器可以直接将LLM输出解析为日期时间格式。  
get_format_instructions()： 获取日期解析的格式化指令，指令为："Write a datetime string  
that matches the following pattern: '%Y-%m-%dT%H:%M:%S.%fZ'。  
举例：1206-08-16T17:39:06.176399Z  
举例1：  

````
1
from langchain.output_parsers import DatetimeOutputParser
2
3
output_parser = DatetimeOutputParser()
4
5
format_instructions = output_parser.get_format_instructions()
6
print(format_instructions)
````

Write a datetime string that matches the following pattern: 8%Y-%m-  
%dT%H:%M:%S.%fZ8.  
Examples: 1563-09-27T04:28:14.640366Z, 1786-06-24T23:46:01.984421Z, 1079-05-  
27T08:43:24.266403Z  
Return ONLY this string, no other words!  
举例2：  

````
1
from langchain_openai import ChatOpenAI
2
from langchain.prompts.chat import HumanMessagePromptTemplate
3
from langchain_core.prompts import ChatPromptTemplate
4
from langchain.output_parsers import DatetimeOutputParser
5
6
chat_model = ChatOpenAI(model="gpt-4o-mini")
7
8
9
chat_prompt = ChatPromptTemplate.from_messages([
10
    ("system","{format_instructions}"),
11
    ("human", "{request}")
12
])
13
14
output_parser = DatetimeOutputParser()
````


<!-- PDF 第 84 页 -->


````
15
16
# 方式1：
17
# model_request = chat_prompt.format_messages(
18
#     request="中华人民共和国是什么时候成立的",
19
#     format_instructions=output_parser.get_format_instructions()
20
# )
21
22
# response = chat_model.invoke(model_request)
23
# result = output_parser.invoke(response)
24
# print(result)
25
# print(type(result))
26
27
# 方式2：
28
chain = chat_prompt | chat_model | output_parser
29
resp = chain.invoke({"request":"中华人民共和国是什么时候成立的",
30
                     "format_instructions":output_parser.get_format_instructions()})
31
print(resp)
32
print(type(resp))
````

1949-10-01 00:00:00  
&lt;class 8datetime.datetime8&gt;  

## 6、LangChain调用本地模型


### 6.1 Ollama的介绍

Ollama是在Github上的一个开源项目，其项目定位是：一个本地运行大模型的集成框架。目前主要针  
对主流的LlaMA架构的开源大模型设计，可以实现如 Qwen、Deepseek 等主流大模型的下载、启动和  
本地运行的自动化部署及推理流程。  
目前作为一个非常热门的大模型托管平台，已被包括LangChain、Taskweaver等在内的多个热门项目高  
度集成。  
Ollama官方地址：https://ollama.com  

### 6.2 Ollama的下载-安装

Ollama项目支持跨平台部署，目前已兼容Mac、Linux和Windows操作系统。特别地对于Windows用  
户提供了非常直观的预览版。  

<!-- PDF 第 85 页 -->

![第 85 页配图 1](./images/langchain_02_p085_img01.png)

无论使用哪个操作系统，Ollama项目的安装过程都设计得非常简单。  
访问 https://ollama.com/download 下载对应系统的安装文件。  
Windows 系统执行 .exe 文件安装（大概671M大小）  
Linux 系统执行以下命令安装：  

````
1
curl -fsSL https://ollama.com/install.sh | sh
````

这行命令的目的是从https://ollama.com/ 网站读取 install.sh 脚本，并立即通过 sh 执行  
该脚本，在安装过程中会包含以下几个主要的操作：  
检查当前服务器的基础环境，如系统版本等；  
下载Ollama的二进制文件；  
配置系统服务，包括创建用户和用户组，添加Ollama的配置信息；  
启动Ollama服务；  

### 6.3 模型的下载-安装

访问 https://ollama.com/search 可以查看 Ollama 支持的模型。使用命令行可以下载并运行模型，例  
如运行 deepseek-r1:7b 模型：  

````
1
ollama run deepseek-r1:7b
````


### 6.4 调用本地私有模型

举例1：  

<!-- PDF 第 86 页 -->


````
1
from langchain_community.chat_models import ChatOllama
2
#from langchain_ollama import ChatOllama
3
4
ollama_llm = ChatOllama(model="deepseek-r1:7b")
1
from langchain_core.messages import HumanMessage
2
3
messages = [
4
    HumanMessage(content="你好，请介绍一下你自己")
5
]
6
7
chat_model_response = ollama_llm.invoke(messages)
8
9
print(chat_model_response.content)
````

您好！我是由中国的深度求索（DeepSeek）公司开发的智能助⼿DeepSeek-R1。如您有任何任何  
问题，我会尽我所能为您提供帮助。  
您好！我是由中国的深度求索（DeepSeek）公司开发的智能助⼿DeepSeek-R1。如您有任何任何  
问题，我会尽我所能为您提供帮助。  
若 Ollama 不在本地默认端口运行，需指定 base_url ，即：  

````
1
ollama_llm = ChatOllama(
2
    model="deepseek-r1:7b",
3
    base_url="http://your-ip:port"  # 自定义地址
4
)
1
print(chat_model_response.content)
````

您好！我是由中国的深度求索（DeepSeek）公司开发的智能助⼿DeepSeek-R1。如您有任何任何  
问题，我会尽我所能为您提供帮助。  
举例2：  

````
1
from langchain.prompts.chat import ChatPromptTemplate
2
from langchain_community.chat_models import ChatOllama
3
4
5
# 生成对话形式的聊天信息格式
6
chat_prompt = ChatPromptTemplate.from_messages([
7
    ("system","你是一个有用的助手，可以将{input_language}翻译成{output_language}。"),
8
    ("human", "{text}"),
9
])
10
11
# 格式化变量输入
````


<!-- PDF 第 87 页 -->


````
12
messages = chat_prompt.format_messages(input_language="中文", output_language="英语", 
text="我爱编程")
13
14
# 实例化Ollama启动的模型
15
ollama_llm = ChatOllama(model="deepseek-r1:7b")
16
17
# 执行推理
18
result = ollama_llm.invoke(messages)
19
20
print(result.content)
````

好，⽤⼾让我把“我爱编程”翻译成英⽂。⾸先，“我”翻译成“I”，没问题。“爱”是  
“love”，常⽤在表达情感上。“编程”⽐较合适的是“programming”，这个词很常⻅，⽤来  
指代计算机编程。  
所以组合起来就是“I love programming”。听起来挺⾃然的，符合英语的习惯⽤法。⽤⼾可能  
是在学习编程或者分享⾃⼰的兴趣，所以翻译得简洁明了就可以了。  
I love programming.
