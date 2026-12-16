---
title: 第04章：LangChain使用之Memory
excerpt: 尚硅谷 LangChain 课程：第04章：LangChain使用之Memory。
author: yizhiyang
date: 2026-12-16
category:
  - 人工智能
tag:
  - LangChain
  - 大模型
  - 学习笔记
---

# 第04章：LangChain使用之Memory

<!-- more -->

<!-- PDF 第 1 页 -->


# 第04章：LangChain使用之Memory


## 1、Memory概述


### 1.1 为什么需要Memory

大多数的大模型应用程序都会有一个会话接口，允许我们进行多轮的对话，并有一定的上下文记忆能  
力。  
![第 1 页配图 1](./images/langchain_04_p001_img01.png)

但实际上，模型本身是不会记忆任何上下文的，只能依靠用户本身的输入去产生输出。  

<!-- PDF 第 2 页 -->

![第 2 页配图 1](./images/langchain_04_p002_img01.png)

如何实现记忆功能呢？  
实现这个记忆功能，就需要额外的模块去保存我们和模型对话的上下文信息，然后在下一次请求时，把  
所有的历史信息都输入给模型，让模型输出最终结果。  
而在 LangChain 中，提供这个功能的模块就称为 Memory(记忆) ，用于存储用户和模型交互的历史信  
息。  

### 1.2 什么是Memory

Memory，是LangChain中用于多轮对话中保存和管理上下文信息（比如文本、图像、音频等）的组  
件。它让应用能够记住用户之前说了什么，从而实现对话的上下文感知能力，为构建真正智能和上下文  
感知的链式对话系统提供了基础。  

### 1.3 Memory的设计理念

![第 2 页配图 2](./images/langchain_04_p002_img02.png)

1. 输入问题：({"question": ...})  
2. 读取历史消息：从Memory中READ历史消息（{"past_messages": [...]}）  
3. 构建提示（Prompt)：读取到的历史消息和当前问题会被合并，构建一个新的Prompt  
4. 模型处理：构建好的提示会被传递给语言模型进行处理。语言模型根据提示生成一个输出。  

<!-- PDF 第 3 页 -->

5. 解析输出：输出解析器通过正则表达式 regex("Answer: (.*)")来解析，返回一个回答（{"answer":  
...}）给用户  
6. 得到回复并写入Memory：新生成的回答会与当前的问题一起写入Memory，更新对话历史。  
Memory会存储最新的对话内容，为后续的对话提供上下文支持。  
问题：一个链如果接入了Memory 模块，其会与Memory模块交互几次呢？  
链内部会与Memory 模块进行两次交互：读取和写入：  
1、收到用户输入时，从记忆组件中查询相关历史信息，拼接历史信息和用户的输入到提示词中传给  
LLM。  
2、返回响应之前，自动把LLM返回的内容写入到记忆组件，用于下次查询。  

### 1.4 不使用Memory模块，如何拥有记忆？

不借助LangChain情况下，我们如何实现大模型的记忆能力？  
思考：通过messages 变量，不断地将历史的对话信息追加到对话列表中，以此让大模型具备上下文记  
忆能力。  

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
# 创建大模型实例
11
llm = ChatOpenAI(model="gpt-4o-mini")
1
from langchain.prompts import ChatPromptTemplate
2
from langchain_openai import ChatOpenAI
3
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
4
5
llm = ChatOpenAI(model="gpt-4o-mini")
6
7
8
def chat_with_model(question):
9
    # 步骤一：初始化消息
10
    chat_prompt_template = ChatPromptTemplate.from_messages([
11
        ("system","你是一位人工智能小助手"),
12
        ("human","{question}")
13
    ])
14
15
    # 步骤二：定义一个循环体：
16
    while True:
17
        # 步骤三：调用模型
18
        chain = chat_prompt_template | llm
````


<!-- PDF 第 4 页 -->


````
19
        response = chain.invoke({"question": question})
20
21
        # 步骤四：获取模型回答
22
        print(f"模型回答: {response.content}")
23
24
        # 询问用户是否还有其他问题
25
        user_input = input("您还有其他问题想问嘛？(输入'退出'结束对话)")
26
27
        # 设置结束循环的条件
28
        if(user_input == "退出"):
29
            break
30
31
        # 步骤五：记录用户回答
32
        chat_prompt_template.messages.append(AIMessage(content=response.content))
33
        chat_prompt_template.messages.append(HumanMessage(content=user_input))
34
35
36
chat_with_model("你好")
````

模型回答: 请问有什么我可以帮助您的？  
模型回答: 李⽩是唐代著名的诗⼈，他的名字中有“⽩”字，但并不代表他肤⾊就特别⽩。实际  
上，李⽩在中国⽂学史上以其豪放不拘的个性和⾼超的诗才闻名，更多的是因为他的诗歌成就而受  
到赞誉。如果您对李⽩或其作品有兴趣，可以问我更多！  
模型回答: 您刚才问了关于李⽩的问题，提到“李⽩是不是很⽩”，我回答了李⽩是唐代著名的诗  
⼈，他的名字中的“⽩”并不代表肤⾊。您可以继续提问或者讨论其他话题！  
模型回答: 李⽩有许多著名的诗篇，以下是⼀些他的代表作品：  
1. 《将进酒》 - 这⾸诗表达了李⽩豪放的个性和对⼈⽣短暂的思考。  
2. 《静夜思》 - 描述了他在静夜中思念故乡的情感，是⾮常经典的诗篇。  
3. 《庐⼭谣》 - 赞美庐⼭的壮美景⾊，表现了李⽩对⾃然的热爱。  
4. 《⽉下独酌》 - 这⾸诗表达了他在⽉光下独⾃饮酒的孤独与洒脱。  
5. 《早发⽩帝城》 - 描绘了他清晨离开⽩帝城的美丽景⾊。  
如果您想了解更多具体的诗歌或其背后的故事，欢迎继续提问！  
相应几次的问题分别是：  

````
1
> 你好
2
> 李白很白吗？
3
> 刚才我聊的诗人是谁？
4
> 他有哪些著名的诗篇
5
> 退出
````

这种形式是最简单的一种让大模型具备上下文知识的存储方式，任何记忆的基础都是所有聊天交互的历  
史记录。即使这些不全部直接使用，也需要以某种形式存储。  

<!-- PDF 第 5 页 -->


## 2、基础Memory模块的使用


### 2.1 Memory模块的设计思路

如何设计Memory模块？  
层次1(最直接的方式)：保留一个聊天消息列表  
层次2(简单的新思路)：只返回最近交互的k条消息  
层次3(稍微复杂一点)：返回过去k条消息的简洁摘要  
层次4(更复杂)：从存储的消息中提取实体，并且仅返回有关当前运行中引用的实体的信息  
LangChain的设计：  
针对上述情况，LangChain构建了一些可以直接使用的Memory 工具，用于存储聊天消息的一系列集  
成。  
![第 5 页配图 1](./images/langchain_04_p005_img01.png)


### 2.2 ChatMessageHistory(基础)

ChatMessageHistory是一个用于存储和管理对话消息的基础类，它直接操作消息对象（如  
HumanMessage, AIMessage 等），是其它记忆组件的底层存储工具。  
在API文档中，ChatMessageHistory 还有一个别名类：InMemoryChatMessageHistory；导包时，需  
使用：from langchain.memory import ChatMessageHistory  
特点：  
纯粹是消息对象的“ 存储器”，与记忆策略（如缓冲、窗口、摘要等）无关。  
不涉及消息的格式化（如转成文本字符串）  

<!-- PDF 第 6 页 -->


#### 场景1：记忆存储

ChatMessageHistory是用于管理和存储对话历史的具体实现。  

````
1
#1.导入相关包
2
from langchain.memory import ChatMessageHistory
3
4
#2.实例化ChatMessageHistory对象
5
history = ChatMessageHistory()
6
7
# 3.添加UserMessage
8
history.add_user_message("hi!")
9
10
# 4.添加AIMessage
11
history.add_ai_message("whats up?")
12
13
# 5.返回存储的所有消息列表
14
print(history.messages)
````

[HumanMessage(content=8hi!8, additional_kwargs={}, response_metadata={}),  
AIMessage(content=8whats up?8, additional_kwargs={}, response_metadata={})]  

#### 场景2：对接LLM


````
1
from langchain.memory import ChatMessageHistory
2
3
history = ChatMessageHistory()
4
5
history.add_ai_message("我是一个无所不能的小智")
6
history.add_user_message("你好，我叫小明，请介绍一下你自己")
7
history.add_user_message("我是谁呢？")
8
9
print(history.messages)  #返回List[BaseMessage]类型
````

[AIMessage(content=8我是⼀个⽆所不能的小智', additional_kwargs={}, response_metadata=  
{}), HumanMessage(content=8你好，我叫小明，请介绍⼀下你⾃⼰', additional_kwargs={},  
response_metadata={}), HumanMessage(content=8我是谁呢？', additional_kwargs={},  
response_metadata={})]  
继续  

````
1
# 创建LLM
2
llm = ChatOpenAI(model_name='gpt-4o-mini')
3
4
llm.invoke(history.messages)
````


<!-- PDF 第 7 页 -->

AIMessage(content=8你好，小明！我是⼀个⼈⼯智能助⼿，旨在为你提供信息、回答问题，以及  
帮助你解决各种问题。你可以问我任何事情，⽆论是关于知识、学习还是⽣活中的实际问题，我都  
会尽⼒帮助你！你今天想聊些什么呢？', additional_kwargs={8refusal8: None},  
response_metadata={8token_usage8: {8completion_tokens8: 59, 8prompt_tokens8: 36,  
8total_tokens8: 95, 8completion_tokens_details8: {8accepted_prediction_tokens8: 0,  
8audio_tokens8: 0, 8reasoning_tokens8: 0, 8rejected_prediction_tokens8: 0},  
8prompt_tokens_details8: {8audio_tokens8: 0, 8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-  
mini-2024-07-188, 8system_fingerprint8: 8fp_efad92c60b8, 8id8: 8chatcmpl-  
BpnIMSTuLSRcmpJJlIfVmPWB8hGhW8, 8service_tier8: None, 8finish_reason8: 8stop8,  
8logprobs8: None}, id=8run--cd9b5546-0799-47d2-9c0f-ac35aa78e9b1-08, usage_metadata=  
{8input_tokens8: 36, 8output_tokens8: 59, 8total_tokens8: 95, 8input_token_details8: {8audio8: 0,  
8cache_read8: 0}, 8output_token_details8: {8audio8: 0, 8reasoning8: 0}})  

### 2.3 ConversationBufferMemory

ConversationBufferMemory是一个基础的对话记忆（Memory）组件，专门用于按原始顺序存储完整  
的对话历史。  
适用场景：对话轮次较少、依赖完整上下文的场景（如简单的聊天机器）  
特点：  
完整存储对话历史  
简单、无裁剪、无压缩  
与 Chains/Models 无缝集成  
支持两种返回格式（通过 return_messages 参数控制输出格式）  
return_messages=True 返回消息对象列表（List[BaseMessage]  
return_messages=False （默认） 返回拼接的纯文本字符串  

#### 场景1：入门使用

举例1：  

````
1
# 1.导入相关包
2
from langchain.memory import ConversationBufferMemory
3
4
# 2.实例化ConversationBufferMemory对象
5
memory = ConversationBufferMemory()
6
# 3.保存消息到内存中
7
memory.save_context(inputs = {"input": "你好，我是人类"}, outputs = {"output": "你好，我是AI助
手"})
8
memory.save_context(inputs = {"input": "很开心认识你"}, outputs = {"output": "我也是"})
9
10
# 4.读取内存中消息（返回消息内容的纯文本）
11
print(memory.load_memory_variables({}))
````


<!-- PDF 第 8 页 -->

{8history8: 8Human: 你好，我是⼈类\nAI: 你好，我是AI助⼿\nHuman: 很开⼼认识你\nAI: 我也  
是'}  
注意：  
不管inputs、outputs的key用什么名字，都认为inputs的key是human，outputs的key是AI。  
打印的结果的json数据的key，默认是“history”。可以通过ConversationBufferMemory的  
memory_key 属性修改。  
举例2：  

````
1
# 1.导入相关包
2
from langchain.memory import ConversationBufferMemory
3
4
# 2.实例化ConversationBufferMemory对象
5
memory = ConversationBufferMemory(return_messages=True)
6
7
# 3.保存消息到内存中
8
memory.save_context({"input": "hi"}, {"output": "whats up"})
9
10
# 4.读取内存中消息（返回消息）
11
print(memory.load_memory_variables({}))
12
13
# 5.读取内存中消息( 访问原始消息列表)
14
print(memory.chat_memory.messages)
````

{8history8: [HumanMessage(content=8hi8, additional_kwargs={}, response_metadata={}),  
AIMessage(content=8whats up8, additional_kwargs={}, response_metadata={})]}  
[HumanMessage(content=8hi8, additional_kwargs={}, response_metadata={}),  
AIMessage(content=8whats up8, additional_kwargs={}, response_metadata={})]  

#### 场景2：结合chain

举例1：使用PromptTemplate  

````
1
from langchain_openai import OpenAI
2
from langchain.memory import ConversationBufferMemory
3
from langchain.chains.llm import LLMChain
4
from langchain_core.prompts import PromptTemplate
5
6
# 初始化大模型
7
llm = OpenAI(model="gpt-4o-mini", temperature=0)
8
9
# 创建提示
10
# 有两个输入键：实际输入与来自记忆类的输入 需确保PromptTemplate和
ConversationBufferMemory中的键匹配
11
template = """你可以与人类对话。
12
13
当前对话: {history}
14
15
人类问题: {question}
16
````


<!-- PDF 第 9 页 -->


````
17
回复:
18
"""
19
20
prompt = PromptTemplate.from_template(template)
21
22
# 创建ConversationBufferMemory
23
memory = ConversationBufferMemory()
24
25
# 初始化链
26
chain = LLMChain(llm=llm, prompt=prompt, memory=memory)
27
28
# 提问
29
res1 = chain.invoke({"question": "我的名字叫Tom"})
30
print(res1)
````

{8question8: '我的名字叫Tom8, 8history8: '', 8text8: '你好，Tom！很⾼兴认识你。你今天过得怎么  
样？有什么我可以帮助你的吗？'}  
继续：  

````
1
res = chain.invoke({"question": "我的名字是什么?"})
2
print(res)
````

{8question8: '我的名字是什么?', 8history8: 8Human: 我的名字叫Tom\nAI: 你好，Tom！很⾼兴认  
识你。你今天过得怎么样？有什么我可以帮助你的吗？', 8text8: '你的名字是Tom。你今天过得怎么  
样？有什么我可以帮助你的吗？'}  
举例2：可以通过memory_key修改memory数据的变量名  

````
1
from langchain_openai import OpenAI
2
from langchain.memory import ConversationBufferMemory
3
from langchain.chains.llm import LLMChain
4
from langchain_core.prompts import PromptTemplate
5
6
# 初始化大模型
7
llm = OpenAI(model="gpt-4o-mini", temperature=0)
8
9
# 创建提示
10
# 有两个输入键：实际输入与来自记忆类的输入 需确保PromptTemplate和
ConversationBufferMemory中的键匹配
11
template = """你可以与人类对话。
12
13
当前对话: {chat_history}
14
15
人类问题: {question}
16
17
回复:
18
"""
19
20
prompt = PromptTemplate.from_template(template)
21
````


<!-- PDF 第 10 页 -->


````
22
# 创建ConversationBufferMemory
23
memory = ConversationBufferMemory(memory_key="chat_history")
24
25
# 初始化链
26
chain = LLMChain(llm=llm, prompt=prompt, memory=memory)
27
28
# 提问
29
res1 = chain.invoke({"question": "我的名字叫Tom"})
30
print(str(res1) + "\n")
31
32
res = chain.invoke({"question": "我的名字是什么?"})
33
print(res)
````

{8question8: '我的名字叫Tom8, 8chat_history8: '', 8text8: '你好，Tom！很⾼兴认识你。有什么我可  
以帮助你的吗？'}  
{8question8: '我的名字是什么?', 8chat_history8: 8Human: 我的名字叫Tom\nAI: 你好，Tom！很  
⾼兴认识你。有什么我可以帮助你的吗？', 8text8: '你的名字是Tom。很⾼兴再次⻅到你！有什么我  
可以帮助你的吗？'}  
说明：创建带Memory功能的Chain，并不能使用统一的LCEL语法。同样地，LLMChain 也不能使用管  
道运算符接StrOutputParser 。这些设计上的问题，个人推测也是目前Memory模块还是Beta版本的原  
因之一吧。  
举例3：使用ChatPromptTemplate 和 return_messages  

````
1
# 1.导入相关包
2
from langchain_core.messages import SystemMessage
3
from langchain.chains.llm import LLMChain
4
from langchain.memory import ConversationBufferMemory
5
from langchain_core.prompts import 
MessagesPlaceholder,ChatPromptTemplate,HumanMessagePromptTemplate
6
from langchain_openai import ChatOpenAI
7
8
9
# 2.创建LLM
10
llm = ChatOpenAI(model_name='gpt-4o-mini')
11
12
# 3.创建Prompt
13
prompt = ChatPromptTemplate.from_messages([
14
    ("system","你是一个与人类对话的机器人。"),
15
    MessagesPlaceholder(variable_name='history'),
16
    ("human","问题：{question}")
17
])
18
19
# 4.创建Memory
20
memory = ConversationBufferMemory(return_messages=True)
21
# 5.创建LLMChain
22
llm_chain = LLMChain(prompt=prompt,llm=llm, memory=memory)
23
24
# 6.调用LLMChain
25
res1 = llm_chain.invoke({"question": "中国首都在哪里？"})
26
print(res1,end="\n\n")
````


<!-- PDF 第 11 页 -->


````
27
28
res2 = llm_chain.invoke({"question": "我刚刚问了什么"})
29
print(res2)
30
````

{8question8: '中国⾸都在哪⾥？', 8history8: [HumanMessage(content=8中国⾸都在哪⾥？',  
additional_kwargs={}, response_metadata={}), AIMessage(content=8中国的⾸都是北京市。',  
additional_kwargs={}, response_metadata={})], 8text8: '中国的⾸都是北京市。'}  
{8question8: '我刚刚问了什么', 8history8: [HumanMessage(content=8中国⾸都在哪⾥？',  
additional_kwargs={}, response_metadata={}), AIMessage(content=8中国的⾸都是北京市。',  
additional_kwargs={}, response_metadata={}), HumanMessage(content=8我刚刚问了什么',  
additional_kwargs={}, response_metadata={}), AIMessage(content=8你刚刚问了中国的⾸都  
在哪⾥。', additional_kwargs={}, response_metadata={})], 8text8: '你刚刚问了中国的⾸都在哪  
⾥。'}  
二者对比  
特性  
普通 PromptTemplate  
ChatPromptTemplate  
历史存储时机  
仅执行后存储  
执行前存储用户输入 + 执行后存储输出  
仅显示问题（历史仍为  
首次调用显示  
显示完整问答对  
空字符串）  
内部消息类型  
拼接字符串  

````
List[BaseMessage]
````

注意：  
我们观察到的现象不是 bug，而是 LangChain 为保障对话一致性所做的刻意设计：  
1. 用户提问后，系统应立即"记住"该问题  
2. AI回答后，该响应应即刻加入对话上下文  
3. 返回给客户端的结果应反映最新状态  

### 2.4 ConversationChain

ConversationChain实际上是就是对ConversationBufferMemory 和LLMChain 进行了封装，并且提供  
一个默认格式的提示词模版（我们也可以不用），从而简化了初始化ConversationBufferMemory的步  
骤。  
举例1：使用PromptTemplate  

````
1
from langchain.chains.conversation.base import ConversationChain
2
from langchain_core.prompts.prompt import PromptTemplate
3
from langchain.chains import LLMChain
4
5
# 初始化大模型
6
llm = ChatOpenAI(model="gpt-4o-mini")
7
8
9
template = """以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的
具体细节。如果AI不知道问题的答案，它会真诚地表示不知道。
````


<!-- PDF 第 12 页 -->


````
10
11
当前对话：
12
{history}
13
Human: {input}
14
AI:"""
15
16
prompt = PromptTemplate.from_template(template)
17
18
# memory = ConversationBufferMemory()
19
#
20
# conversation = LLMChain(
21
#     llm=llm,
22
#     prompt = prompt,
23
#     memory=memory,
24
#     verbose=True,
25
# )
26
27
chain = ConversationChain(llm = llm, prompt = prompt,verbose=True)
28
29
30
chain.invoke({"input":"你好，你的名字叫小智"})  #注意，chain中的key必须是input，否则会报错
````

{8input8: '你好，你的名字叫小智',  
8history8: '',  
8response8: '你好！是的，我叫小智。很⾼兴和你聊聊！你想讨论些什么呢？'}  

````
1
chain.invoke({"input":"你好，你叫什么名字？"})
````

{8input8: '你好，你叫什么名字？',  
8history8: 8Human: 你好，你的名字叫小智\nAI: 你好！是的，我叫小智。很⾼兴和你聊聊！你想  
讨论些什么呢？',  
8response8: '你好！我叫小智。很⾼兴⻅到你！有什么想聊的话题吗？'}  
举例2：使用内置默认格式的提示词模版（内部包含input、history变量）  

````
1
# 1.导入所需的库
2
from langchain_openai import ChatOpenAI
3
from langchain.chains.conversation.base import ConversationChain
4
5
6
# 2.初始化大语言模型
7
llm = ChatOpenAI(model="gpt-4o-mini")
8
9
# 3.初始化对话链
10
conv_chain = ConversationChain(llm=llm)
11
12
# 4.进行对话
13
resut1 = conv_chain.invoke(input="小明有1只猫")
14
# print(resut1)
15
resut2 = conv_chain.invoke(input="小刚有2只狗")
````


<!-- PDF 第 13 页 -->


````
16
# print(resut2)
17
resut3 = conv_chain.invoke(input="小明和小刚一共有几只宠物?")
18
print(resut3)
````

小明有⼀只猫，小刚有两只狗，所以他们⼀共有三只宠物。真是热闹的⼀家⼈！你喜欢猫还是狗  
呢？每种宠物都有它们独特的魅⼒和性格。  

### 2.5 ConversationBufferWindowMemory

在了解了ConversationBufferMemory记忆类后，我们知道了它能够无限的将历史对话信息填充到  
History中，从而给大模型提供上下文的背景。但这会导致内存量十分大，并且消耗的token是非常多  
的，此外，每个大模型都存在最大输入的Token限制。  
我们发现，过久远的对话数据往往并不能对当前轮次的问答提供有效的信息，LangChain 给出的解决方  
式是：ConversationBufferWindowMemory 模块。该记忆类会保存一段时间内对话交互的列表，仅使用  
最近 K 个交互。这样就使缓存区不会变得太大。  
特点：  
适合长对话场景。  
与 Chains/Models 无缝集成  
支持两种返回格式（通过 return_messages 参数控制输出格式）  
return_messages=True 返回消息对象列表（List[BaseMessage]  
return_messages=False （默认） 返回拼接的纯文本字符串  

#### 场景1：入门使用

通过内置在LangChain中的缓存窗口(BufferWindow)可以将meomory"记忆"下来。  
举例1：  

````
1
# 1.导入相关包
2
from langchain.memory import ConversationBufferWindowMemory
3
4
# 2.实例化ConversationBufferWindowMemory对象，设定窗口阈值
5
memory = ConversationBufferWindowMemory(k=2)
6
# 3.保存消息
7
memory.save_context({"input": "你好"}, {"output": "怎么了"})
8
memory.save_context({"input": "你是谁"}, {"output": "我是AI助手"})
9
memory.save_context({"input": "你的生日是哪天？"}, {"output": "我不清楚"})
10
# 4.读取内存中消息（返回消息内容的纯文本）
11
print(memory.load_memory_variables({}))
````

{8history8: 8Human: 你是谁\nAI: 我是AI助⼿\nHuman: 你的⽣⽇是哪天？\nAI: 我不清楚'}  
举例2：  
ConversationBufferWindowMemory 也支持使用聊天模型（Chat Model）的情况，同样可以通过  
return_messages=True 参数，将对话转化为消息列表形式。  

<!-- PDF 第 14 页 -->


````
1
# 1.导入相关包
2
from langchain.memory import ConversationBufferWindowMemory
3
4
# 2.实例化ConversationBufferWindowMemory对象，设定窗口阈值
5
memory = ConversationBufferWindowMemory(k=2, return_messages=True)
6
# 3.保存消息
7
memory.save_context({"input": "你好"}, {"output": "怎么了"})
8
memory.save_context({"input": "你是谁"}, {"output": "我是AI助手小智"})
9
memory.save_context({"input": "初次对话，你能介绍一下你自己吗？"}, {"output": "当然可以了。我
是一个无所不能的小智。"})
10
# 4.读取内存中消息（返回消息内容的纯文本）
11
print(memory.load_memory_variables({}))
````

{8history8: [HumanMessage(content=8你是谁', additional_kwargs={}, response_metadata=  
{}), AIMessage(content=8我是AI助⼿小智', additional_kwargs={}, response_metadata={}),  
HumanMessage(content=8初次对话，你能介绍⼀下你⾃⼰吗？', additional_kwargs={},  
response_metadata={}), AIMessage(content=8当然可以了。我是⼀个⽆所不能的小智。',  
additional_kwargs={}, response_metadata={})]}  

#### 场景2：结合chain

借助提示词模版去构建LangChain  

````
1
from langchain.memory import ConversationBufferWindowMemory
2
# 1.导入相关包
3
from langchain_core.prompts.prompt import PromptTemplate
4
from langchain.chains.llm import LLMChain
5
6
# 2.定义模版
7
template = """以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的
具体细节。如果AI不知道问题的答案，它会表示不知道。
8
9
当前对话：
10
{history}
11
Human: {question}
12
AI:"""
13
14
# 3.定义提示词模版
15
prompt_template = PromptTemplate.from_template(template)
16
17
# 4.创建大模型
18
llm = ChatOpenAI(model="gpt-4o-mini")
19
20
# 5.实例化ConversationBufferWindowMemory对象，设定窗口阈值
21
memory = ConversationBufferWindowMemory(k=1)
22
23
# 6.定义LLMChain
24
conversation_with_summary = LLMChain(
25
    llm=llm,
26
    prompt=prompt_template,
27
    memory=memory,
28
    verbose=True,
````


<!-- PDF 第 15 页 -->


````
29
)
30
31
# 7.执行链（第一次提问）
32
respon1 = conversation_with_summary.invoke({"question":"你好，我是孙小空"})
33
# print(respon1)
34
# 8.执行链（第二次提问）
35
respon2 =conversation_with_summary.invoke({"question":"我还有两个师弟，一个是猪小戒，一个
是沙小僧"})
36
# print(respon2)
37
# 9.执行链（第三次提问）
38
respon3 =conversation_with_summary.invoke({"question":"我今年高考，竟然考上了1本"})
39
# print(respon3)
40
# 10.执行链（第四次提问）
41
respon4 =conversation_with_summary.invoke({"question":"我叫什么？"})
42
print(respon4)
1
> Entering new LLMChain chain...
2
Prompt after formatting:
3
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
4
5
当前对话：
6
7
Human: 你好，我是孙小空
8
> Entering new LLMChain chain...
9
Prompt after formatting:
10
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
11
12
当前对话：
13
14
Human: 你好，我是孙小空
15
AI:
16
17
> Finished chain.
18
19
20
> Entering new LLMChain chain...
21
Prompt after formatting:
22
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
23
24
当前对话：
25
Human: 你好，我是孙小空
26
AI: 你好，孙小空！很高兴和你聊天。你今天过得怎么样？有什么想聊的话题吗？
27
Human: 我还有两个师弟，一个是猪小戒，一个是沙小僧
28
> Entering new LLMChain chain...
29
Prompt after formatting:
30
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
31
32
当前对话：
33
````


<!-- PDF 第 16 页 -->


````
34
Human: 你好，我是孙小空
35
AI:
36
37
> Finished chain.
38
39
40
> Entering new LLMChain chain...
41
Prompt after formatting:
42
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
43
44
当前对话：
45
Human: 你好，我是孙小空
46
AI: 你好，孙小空！很高兴和你聊天。你今天过得怎么样？有什么想聊的话题吗？
47
Human: 我还有两个师弟，一个是猪小戒，一个是沙小僧
48
AI:
49
50
> Finished chain.
51
52
53
> Entering new LLMChain chain...
54
Prompt after formatting:
55
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
56
57
当前对话：
58
Human: 我还有两个师弟，一个是猪小戒，一个是沙小僧
59
AI: 哦，听起来你们都是有趣的人物！猪小戒和沙小僧的名字真特别，他们是不是有一些有趣的
特长或者爱好呢？如果你们在一起会做些什么呢？
60
Human: 我今年高考，竟然考上了1本
61
> Entering new LLMChain chain...
62
Prompt after formatting:
63
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
64
65
当前对话：
66
67
Human: 你好，我是孙小空
68
AI:
69
70
> Finished chain.
71
72
73
> Entering new LLMChain chain...
74
Prompt after formatting:
75
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
76
77
当前对话：
78
Human: 你好，我是孙小空
79
AI: 你好，孙小空！很高兴和你聊天。你今天过得怎么样？有什么想聊的话题吗？
80
Human: 我还有两个师弟，一个是猪小戒，一个是沙小僧
81
AI:
82
83
> Finished chain.
````


<!-- PDF 第 17 页 -->


````
84
85
86
> Entering new LLMChain chain...
87
Prompt after formatting:
88
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
89
90
当前对话：
91
Human: 我还有两个师弟，一个是猪小戒，一个是沙小僧
92
AI: 哦，听起来你们都是有趣的人物！猪小戒和沙小僧的名字真特别，他们是不是有一些有趣的
特长或者爱好呢？如果你们在一起会做些什么呢？
93
Human: 我今年高考，竟然考上了1本
94
AI:
95
96
> Finished chain.
97
98
99
> Entering new LLMChain chain...
100
Prompt after formatting:
101
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
102
103
当前对话：
104
Human: 我今年高考，竟然考上了1本
105
AI: 太棒了！恭喜你考上了1本，这真是一个了不起的成就！高考是一个重要的里程碑，你一定为
了这个目标付出了很多努力。你打算选择什么专业呢？或者你对未来的大学生活有什么期待吗？
106
Human: 我叫什么？
107
> Entering new LLMChain chain...
108
Prompt after formatting:
109
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
110
111
当前对话：
112
113
Human: 你好，我是孙小空
114
AI:
115
116
> Finished chain.
117
118
119
> Entering new LLMChain chain...
120
Prompt after formatting:
121
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
122
123
当前对话：
124
Human: 你好，我是孙小空
125
AI: 你好，孙小空！很高兴和你聊天。你今天过得怎么样？有什么想聊的话题吗？
126
Human: 我还有两个师弟，一个是猪小戒，一个是沙小僧
127
AI:
128
129
> Finished chain.
130
131
132
> Entering new LLMChain chain...
````


<!-- PDF 第 18 页 -->


````
133
Prompt after formatting:
134
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
135
136
当前对话：
137
Human: 我还有两个师弟，一个是猪小戒，一个是沙小僧
138
AI: 哦，听起来你们都是有趣的人物！猪小戒和沙小僧的名字真特别，他们是不是有一些有趣的
特长或者爱好呢？如果你们在一起会做些什么呢？
139
Human: 我今年高考，竟然考上了1本
140
AI:
141
142
> Finished chain.
143
144
145
> Entering new LLMChain chain...
146
Prompt after formatting:
147
以下是人类与AI之间的友好对话描述。AI表现得很健谈，并提供了大量来自其上下文的具体细
节。如果AI不知道问题的答案，它会表示不知道。
148
149
当前对话：
150
Human: 我今年高考，竟然考上了1本
151
AI: 太棒了！恭喜你考上了1本，这真是一个了不起的成就！高考是一个重要的里程碑，你一定为
了这个目标付出了很多努力。你打算选择什么专业呢？或者你对未来的大学生活有什么期待吗？
152
Human: 我叫什么？
153
AI:
154
155
> Finished chain.
1
{'input': '我叫什么？', 'history': 'Human: 我今年高考，竟然考上了1本\nAI: 太棒了！恭喜你考上
了1本，这真是一个了不起的成就！高考是一个重要的里程碑，你一定为了这个目标付出了很多努
力。你打算选择什么专业呢？或者你对未来的大学生活有什么期待吗？', 'text': '抱歉，我不知道你
的名字。不过，我很高兴能与您进行交流！如果你愿意分享更多关于你的事情，比如你的兴趣或未
来的计划，我会很乐意听！'}
````

思考：将参考 k=1 替换成 k=3，会怎样呢？  
{8input8: '我叫什么？', 8history8: 8Human: 你好，我是孙小空\nAI: 你好，孙小空！很⾼兴和你交  
流。有什么我可以帮助你的吗？\nHuman: 我还有两个师弟，⼀个是猪小戒，⼀个是沙小僧\nAI:  
你们的名字听起来很有趣，似乎有点像《西游记》中的⻆⾊！猪小戒和沙小僧⼀定也很特别。你们  
平时⼀起做些什么呢？\nHuman: 我今年⾼考，竟然考上了1本\nAI: 太棒了，恭喜你考上了本  
科！这是⼀个重要的⾥程碑，你⼀定为⾃⼰感到骄傲。你打算⼤学学什么专业呢？或者有什么特别  
的⽬标和期待吗？', 8text8: '你叫孙小空！如果我没记错的话，这个名字很有个性。你喜欢这个名字  
吗？'}  

## 3、其他Memory模块


<!-- PDF 第 19 页 -->


### 3.1 ConversationTokenBufferMemory

ConversationTokenBufferMemory 是 LangChain 中一种基于Token 数量控制的对话记忆机制。如果  
字符数量超出指定数目，它会切掉这个对话的早期部分，以保留与最近的交流相对应的字符数量。  
特点：  
Token 精准控制  
原始对话保留  
原理：  
![第 19 页配图 1](./images/langchain_04_p019_img01.png)

举例：情况1：  

````
1
# 1.导入相关包
2
from langchain.memory import ConversationTokenBufferMemory
3
from langchain_openai import ChatOpenAI
4
5
# 2.创建大模型
6
llm = ChatOpenAI(model="gpt-4o-mini")
7
8
# 3.定义ConversationTokenBufferMemory对象
9
memory = ConversationTokenBufferMemory(
10
    llm=llm,
11
    max_token_limit=10  # 设置token上限
12
)
13
14
# 添加对话
15
memory.save_context({"input": "你好吗？"}, {"output": "我很好，谢谢！"})
16
memory.save_context({"input": "今天天气如何？"}, {"output": "晴天，25度"})
17
18
# 查看当前记忆
19
print(memory.load_memory_variables({}))
````

{8history8: ''}  
情况2：  

````
1
# 1.导入相关包
2
from langchain.memory import ConversationTokenBufferMemory
3
from langchain_openai import ChatOpenAI
4
5
# 2.创建大模型
6
llm = ChatOpenAI(model="gpt-4o-mini")
````


<!-- PDF 第 20 页 -->


````
7
8
# 3.定义ConversationTokenBufferMemory对象
9
memory = ConversationTokenBufferMemory(
10
    llm=llm,
11
    max_token_limit=50  # 设置token上限
12
)
13
14
# 添加对话
15
memory.save_context({"input": "你好吗？"}, {"output": "我很好，谢谢！"})
16
memory.save_context({"input": "今天天气如何？"}, {"output": "晴天，25度"})
17
18
# 查看当前记忆
19
print(memory.load_memory_variables({}))
````

{8history8: 8Human: 你好吗？\nAI: 我很好，谢谢！\nHuman: 今天天⽓如何？\nAI: 晴天，25  
度'}  

### 3.2 ConversationSummaryMemory

前⾯的⽅式发现，如果全部保存下来太过浪费，截断时⽆论是按照对话条数还是token 都是⽆法  
保证既节省内存⼜保证对话质量的，所以推出ConversationSummaryMemory、  
ConversationSummaryBufferMemory  
ConversationSummaryMemory是 LangChain 中一种智能压缩对话历史的记忆机制，它通过大语言模  
型(LLM)自动生成对话内容的精简摘要，而不是存储原始对话文本。  
这种记忆方式特别适合长对话和需要保留核心信息的场景。  
特点：  
摘要生成  
动态更新  
上下文优化  
原理：  

<!-- PDF 第 21 页 -->

![第 21 页配图 1](./images/langchain_04_p021_img01.png)

场景1：  
如果实例化ConversationSummaryMemory前，没有历史消息，可以使用构造方法实例化  

````
1
# 1.导入相关包
2
from langchain.memory import ConversationSummaryMemory, ChatMessageHistory
3
from langchain_openai import ChatOpenAI
4
5
# 2.创建大模型
6
llm = ChatOpenAI(model="gpt-4o-mini")
7
8
# 3.定义ConversationSummaryMemory对象
9
memory = ConversationSummaryMemory(llm=llm)
10
11
# 4.存储消息
12
memory.save_context({"input": "你好"}, {"output": "怎么了"})
13
memory.save_context({"input": "你是谁"}, {"output": "我是AI助手小智"})
14
memory.save_context({"input": "初次对话，你能介绍一下你自己吗？"}, {"output": "当然可以了。我
是一个无所不能的小智。"})
15
16
# 5.读取消息（总结后的）
17
print(memory.load_memory_variables({}))
````

{8history8: 8The human greets the AI in Chinese by saying 7hello,7 and the AI responds by  
asking, 7What's wrong?7 The human then asks, 7Who are you?7 and the AI replies, 7I am  
AI assistant Xiao Zhi.7 Additionally, the human asks for a self-introduction, and the AI  
describes itself as an all-capable assistant named Xiao Zhi.8}  
场景2：  
如果实例化ConversationSummaryMemory前，已经有历史消息，可以调用from_messages()实例化  

````
1
# 1.导入相关包
2
from langchain.memory import ConversationSummaryMemory, ChatMessageHistory
````


<!-- PDF 第 22 页 -->


````
3
from langchain_openai import ChatOpenAI
4
5
# 2.定义ChatMessageHistory对象
6
llm = ChatOpenAI(model="gpt-4o-mini")
7
8
# 3.假设原始消息
9
history = ChatMessageHistory()
10
history.add_user_message("你好，你是谁？")
11
history.add_ai_message("我是AI助手小智")
12
13
# 4.初始化ConversationSummaryMemory实例
14
memory = ConversationSummaryMemory.from_messages(
15
    llm=llm,
16
    #是生成摘要的原材料 保留完整对话供必要时回溯。当新增对话时，LLM需要结合原始历史生成新摘
要
17
    chat_memory=history,
18
)
19
20
print(memory.load_memory_variables({}))
21
22
memory.save_context(inputs={"human":"我的名字叫小明"},outputs={"AI":"很高兴认识你"})
23
24
print(memory.load_memory_variables({}))
25
26
print(memory.chat_memory.messages)
````

{8history8: 8The human greets the AI and asks who it is. The AI responds that it is an AI  
assistant named Xiao Zhi.8}  
{8history8: 8The human greets the AI and asks who it is. The AI responds that it is an AI  
assistant named Xiao Zhi. The human introduces themselves as Xiao Ming, and the AI  
expresses pleasure in meeting them.8}  
[HumanMessage(content=8你好，你是谁？', additional_kwargs={}, response_metadata={}),  
AIMessage(content=8我是AI助⼿小智', additional_kwargs={}, response_metadata={}),  
HumanMessage(content=8我的名字叫小明', additional_kwargs={}, response_metadata={}),  
AIMessage(content=8很⾼兴认识你', additional_kwargs={}, response_metadata={})]  

### 3.3 ConversationSummaryBufferMemory

ConversationSummaryBufferMemory 是 LangChain 中一种混合型记忆机制，它结合了  
ConversationBufferMemory（完整对话记录）和 ConversationSummaryMemory（摘要记忆）的优  
点，在保留最近对话原始记录的同时，对较早的对话内容进行智能摘要。  
特点：  
保留最近N条原始对话：确保最新交互的完整上下文  
摘要较早历史：对超出缓冲区的旧对话进行压缩，避免信息过载  
平衡细节与效率：既不会丢失关键细节，又能处理长对话  
原理：  

<!-- PDF 第 23 页 -->

![第 23 页配图 1](./images/langchain_04_p023_img01.png)


#### 场景1：入门使用

情况1：构造方法实例化，并设置max_token_limit  

````
1
# 1.导入相关的包
2
from langchain.memory import ConversationSummaryBufferMemory
3
from langchain_openai import ChatOpenAI
4
5
# 2.定义模型
6
llm = ChatOpenAI(model_name="gpt-4o-mini",temperature=0)
7
8
# 3.定义ConversationSummaryBufferMemory对象
9
memory = ConversationSummaryBufferMemory(
10
    llm=llm, max_token_limit=40, return_messages=True
11
)
12
# 4.保存消息
13
memory.save_context({"input": "你好，我的名字叫小明"}, {"output": "很高兴认识你，小明"})
14
memory.save_context({"input": "李白是哪个朝代的诗人"}, {"output": "李白是唐朝诗人"})
15
memory.save_context({"input": "唐宋八大家里有苏轼吗？"}, {"output": "有"})
16
# 5.读取内容
17
print(memory.load_memory_variables({}))
18
19
print(memory.chat_memory.messages)
````

{8history8: [SystemMessage(content=8The human introduces themselves as Xiao Ming, and  
the AI expresses pleasure in meeting them. The human then asks which dynasty the poet  
Li Bai belongs to.8, additional_kwargs={}, response_metadata={}), AIMessage(content=8李  
⽩是唐朝诗⼈', additional_kwargs={}, response_metadata={}), HumanMessage(content=8唐  
宋⼋⼤家⾥有苏轼吗？', additional_kwargs={}, response_metadata={}),  
AIMessage(content=8有', additional_kwargs={}, response_metadata={})]}  
[AIMessage(content=8李⽩是唐朝诗⼈', additional_kwargs={}, response_metadata={}),  
HumanMessage(content=8唐宋⼋⼤家⾥有苏轼吗？', additional_kwargs={},  
response_metadata={}), AIMessage(content=8有', additional_kwargs={},  
response_metadata={})]  
情况2：  

````
1
# 1.导入相关的包
2
from langchain.memory import ConversationSummaryBufferMemory
3
from langchain_openai import ChatOpenAI
4
5
# 2.定义模型
````


<!-- PDF 第 24 页 -->


````
6
llm = ChatOpenAI(model_name="gpt-4o-mini",temperature=0)
7
8
# 3.定义ConversationSummaryBufferMemory对象
9
memory = ConversationSummaryBufferMemory(
10
    llm=llm, max_token_limit=100, return_messages=True
11
)
12
# 4.保存消息
13
memory.save_context({"input": "你好，我的名字叫小明"}, {"output": "很高兴认识你，小明"})
14
memory.save_context({"input": "李白是哪个朝代的诗人"}, {"output": "李白是唐朝诗人"})
15
memory.save_context({"input": "唐宋八大家里有苏轼吗？"}, {"output": "有"})
16
# 5.读取内容
17
print(memory.load_memory_variables({}))
18
19
print(memory.chat_memory.messages)
````

{8history8: [HumanMessage(content=8你好，我的名字叫小明', additional_kwargs={},  
response_metadata={}), AIMessage(content=8很⾼兴认识你，小明', additional_kwargs={},  
response_metadata={}), HumanMessage(content=8李⽩是哪个朝代的诗⼈',  
additional_kwargs={}, response_metadata={}), AIMessage(content=8李⽩是唐朝诗⼈',  
additional_kwargs={}, response_metadata={}), HumanMessage(content=8唐宋⼋⼤家⾥有苏  
轼吗？', additional_kwargs={}, response_metadata={}), AIMessage(content=8有',  
additional_kwargs={}, response_metadata={})]}  
[HumanMessage(content=8你好，我的名字叫小明', additional_kwargs={},  
response_metadata={}), AIMessage(content=8很⾼兴认识你，小明', additional_kwargs={},  
response_metadata={}), HumanMessage(content=8李⽩是哪个朝代的诗⼈',  
additional_kwargs={}, response_metadata={}), AIMessage(content=8李⽩是唐朝诗⼈',  
additional_kwargs={}, response_metadata={}), HumanMessage(content=8唐宋⼋⼤家⾥有苏  
轼吗？', additional_kwargs={}, response_metadata={}), AIMessage(content=8有',  
additional_kwargs={}, response_metadata={})]  

#### 场景2：客服


````
1
from langchain.memory import ConversationSummaryBufferMemory
2
from langchain_openai import ChatOpenAI
3
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
4
from langchain.chains.llm import LLMChain
5
6
# 1、初始化大语言模型
7
llm = ChatOpenAI(
8
    model="gpt-4o-mini",
9
    temperature=0.5,
10
    max_tokens=500
11
)
12
13
# 2、定义提示模板
14
prompt = ChatPromptTemplate.from_messages([
15
    ("system", "你是电商客服助手，用中文友好回复用户问题。保持专业但亲切的语气。"),
16
    MessagesPlaceholder(variable_name="chat_history"),
17
    ("human", "{input}")
18
])
19
20
````


<!-- PDF 第 25 页 -->


````
21
# 3、创建带摘要缓冲的记忆系统
22
memory = ConversationSummaryBufferMemory(
23
    llm=llm,
24
    max_token_limit=400,
25
    memory_key="chat_history",
26
    return_messages=True
27
)
28
29
# 4、创建对话链
30
chain = LLMChain(
31
    llm=llm,
32
    prompt=prompt,
33
    memory=memory,
34
)
35
36
# 5、模拟多轮对话
37
dialogue = [
38
    ("你好，我想查询订单12345的状态", None),
39
    ("这个订单是上周五下的", None),
40
    ("我现在急着用，能加急处理吗", None),
41
    ("等等，我可能记错订单号了，应该是12346", None),
42
    ("对了，你们退货政策是怎样的", None)
43
]
44
45
# 6、执行对话
46
for user_input, _ in dialogue:
47
    response = chain.invoke({"input": user_input})
48
    print(f"用户: {user_input}")
49
    print(f"客服: {response['text']}\n")
50
51
# 7、查看当前记忆状态
52
print("\n=== 当前记忆内容 ===")
53
print(memory.load_memory_variables({}))
1
用户: 你好，我想查询订单12345的状态
2
客服: 您好！感谢您联系我。关于订单12345的状态，我会为您查询一下。请稍等片刻。 
3
4
（如果您能提供更多信息，比如下单时间或商品名称，可能会更快找到相关信息。）
5
6
用户: 这个订单是上周五下的
7
客服: 谢谢您提供的信息！我会尽快为您查询上周五下的订单12345的状态。请稍等片刻。
8
9
（假设我能查询到状态） 
10
11
根据系统显示，您的订单12345目前正在处理，预计将在接下来的2-3个工作日内发货。如有任何
更新，我们会及时通知您。如果您还有其他问题，随时可以问我哦！
12
13
用户: 我现在急着用，能加急处理吗
14
客服: 我理解您的着急心情！不过，订单的处理和发货时间通常是由系统和仓库安排的，具体能否
加急处理需要根据实际情况而定。
15
16
我建议您直接联系售后客服，说明您的紧急需求，他们会根据具体情况来帮助您处理。您也可以
提供订单号，让他们更快找到您的订单。
````


<!-- PDF 第 26 页 -->


````
17
18
如果还有其他问题或需要进一步的帮助，请随时告诉我！
19
20
用户: 等等，我可能记错订单号了，应该是12346
21
客服: 没问题！我会为您查询订单12346的状态。请稍等片刻。
22
23
（假设我能查询到状态）
24
25
根据系统显示，您的订单12346目前正在处理，预计将在接下来的2-3个工作日内发货。如果您需
要加急处理，建议您联系售后客服，他们会根据实际情况帮您处理。
26
27
如果还有其他问题或者需要进一步的帮助，请随时告诉我！
28
29
用户: 对了，你们退货政策是怎样的
30
客服: 我们的退货政策如下：
31
32
1. **退货期限**：一般情况下，您可以在收到商品后的7天内申请退货。如果商品有质量问题，您
可以在收到商品后的15天内申请退货。
33
34
2. **商品状态**：退货的商品必须保持未使用状态，并且要有原包装、标签和发票等。
35
36
3. **申请流程**：请您在我们的官方网站或APP上找到“退货申请”入口，填写相关信息并提交申
请。我们的客服会尽快与您联系处理。
37
38
4. **运费问题**：如果是因为质量问题或发错商品造成的退货，运费由我们承担；其他情况的退
货，运费通常由您承担。
39
40
如果您还有其他具体问题或需要帮助的地方，请随时告诉我！
41
42
43
=== 当前记忆内容 ===
````


<!-- PDF 第 27 页 -->


````
44
{'chat_history': [SystemMessage(content='The human inquires about the status of order 
12345. The AI thanks the human for reaching out and offers to check the order status, 
asking for a moment. The human provides that the order was placed last Friday. The AI 
acknowledges this information and promises to look into the status, which reveals that 
the order is currently being processed and is expected to ship within 2-3 business days. 
The AI assures the human that they will be notified of any updates and invites further 
questions. The human expresses urgency for the order and asks if it can be expedited. 
The AI empathizes but explains that order processing and shipping times are typically 
managed by the system and warehouse, suggesting the human contact customer service 
for potential expedited processing and to provide the order number for quicker 
assistance. The AI remains open to further questions or help.', additional_kwargs={}, 
response_metadata={}), HumanMessage(content='等等，我可能记错订单号了，应该是
12346', additional_kwargs={}, response_metadata={}), AIMessage(content='没问题！我会
为您查询订单12346的状态。请稍等片刻。\n\n（假设我能查询到状态）\n\n根据系统显示，您
的订单12346目前正在处理，预计将在接下来的2-3个工作日内发货。如果您需要加急处理，建议
您联系售后客服，他们会根据实际情况帮您处理。\n\n如果还有其他问题或者需要进一步的帮
助，请随时告诉我！', additional_kwargs={}, response_metadata={}), 
HumanMessage(content='对了，你们退货政策是怎样的', additional_kwargs={}, 
response_metadata={}), AIMessage(content='我们的退货政策如下：\n\n1. **退货期限**：一
般情况下，您可以在收到商品后的7天内申请退货。如果商品有质量问题，您可以在收到商品后的
15天内申请退货。\n\n2. **商品状态**：退货的商品必须保持未使用状态，并且要有原包装、标
签和发票等。\n\n3. **申请流程**：请您在我们的官方网站或APP上找到“退货申请”入口，填
写相关信息并提交申请。我们的客服会尽快与您联系处理。\n\n4. **运费问题**：如果是因为质
量问题或发错商品造成的退货，运费由我们承担；其他情况的退货，运费通常由您承担。\n\n如
果您还有其他具体问题或需要帮助的地方，请随时告诉我！', additional_kwargs={}, 
response_metadata={})]}
````


### 3.4 ConversationEntityMemory(了解)

ConversationEntityMemory 是一种基于实体的对话记忆机制，它能够智能地识别、存储和利用对话中  
出现的实体信息（如人名、地点、产品等）及其属性/关系，并结构化存储，使 AI 具备更强的上下文理  
解和记忆能力。  
好处：解决信息过载问题  
长对话中大量冗余信息会干扰关键事实记忆  
通过对实体摘要，可以压缩非重要细节（如删除寒暄等，保留价格/时间等硬性事实）  
应用场景：在医疗等高风险领域，必须用实体记忆确保关键信息（如过敏史）被100%准确识别和拦  
截。  

````
1
{"input": "我头痛，血压140/90，在吃阿司匹林。"}, 
2
{"output": "建议监测血压，阿司匹林可继续服用。"}
3
{"input": "我对青霉素过敏。"}, 
4
{"output": "已记录您的青霉素过敏史。"}
5
{"input": "阿司匹林吃了三天，头痛没缓解。"}, 
6
{"output": "建议停用阿司匹林，换布洛芬试试。"}
````

使用ConversationSummaryMemory  
"患者主诉头痛和⾼⾎压（140/90），正在服⽤阿司匹林。患者对⻘霉素过敏。三天后头痛未缓  
解，建议更换⽌痛药。"  

<!-- PDF 第 28 页 -->

使用ConversationEntityMemory  
{  
"症状": "头痛",  
"⾎压": "140/90",  
"当前⽤药": "阿司匹林（⽆效）",  
"过敏药物": "⻘霉素"  
}  
对比：ConversationSummaryMemory 和 ConversationEntityMemory  
维度  
ConversationSummaryMemory  
ConversationEntityMemory  
自然语言文本（一段话）  
结构化字典（键值对）  
需大模型“读懂”摘要文本，  
下游如  
无需依赖模型的“阅读理解能  
如果 AI 的注意力集中在“头痛”和“换药”  
何利用  
力”，直接通过字段名（如过敏药  
上，可能会忽略过敏提示（尤其是摘要较长  
信息  
物）查询  
时）  
防错可  
低（依赖大模型的注意力）  
高（通过代码强制检查）  
靠性  
推荐处  
可以试试阿莫西林（一种青霉素类药）  
完全避免推荐过敏药物  
理  
举例：  

````
1
from langchain.chains.conversation.base import LLMChain
2
from langchain.memory import ConversationEntityMemory
3
from langchain.memory.prompt import ENTITY_MEMORY_CONVERSATION_TEMPLATE
4
from langchain_openai import ChatOpenAI
5
6
# 初始化大语言模型
7
llm = ChatOpenAI(model_name='gpt-4o-mini', temperature=0)
8
# 使用LangChain为实体记忆设计的预定义模板
9
prompt = ENTITY_MEMORY_CONVERSATION_TEMPLATE
10
# 初始化实体记忆
11
memory = ConversationEntityMemory(llm=llm)
12
# 提供对话链
13
chain = LLMChain(
14
    llm=llm,
15
    prompt=ENTITY_MEMORY_CONVERSATION_TEMPLATE,
16
    memory=ConversationEntityMemory(llm=llm),
17
    #verbose=True,  # 设置为True可以看到链的详细推理过程
18
)
19
20
# 进行几轮对话，记忆组件会在后台自动提取和存储实体信息
21
chain.invoke(input="你好，我叫蜘蛛侠。我的好朋友包括钢铁侠、美国队长和绿巨人。")
````


<!-- PDF 第 29 页 -->


````
22
chain.invoke(input="我住在纽约。")
23
chain.invoke(input="我使用的装备是由斯塔克工业提供的。")
24
25
# 查询记忆体中存储的实体信息
26
print("\n当前存储的实体信息:")
27
print(chain.memory.entity_store.store)
28
29
# 基于记忆进行提问
30
answer = chain.invoke(input="你能告诉我蜘蛛侠住在哪里以及他的好朋友有哪些吗？")
31
print("\nAI的回答:")
32
print(answer)
````

当前存储的实体信息:  
{'蜘蛛侠': '蜘蛛侠是⼀个超级英雄，他的好朋友包括钢铁侠、美国队⻓和绿巨⼈。', '钢铁侠': '钢铁  
侠是蜘蛛侠的好朋友之⼀。', '美国队⻓': '美国队⻓是蜘蛛侠的好朋友之⼀。', '绿巨⼈': '绿巨⼈是蜘  
蛛侠的好朋友之⼀。', '纽约': '蜘蛛侠住在纽约。', '斯塔克⼯业': '斯塔克⼯业提供了蜘蛛侠使⽤的装  
备。'}  
AI的回答:  
{8input8: '你能告诉我蜘蛛侠住在哪⾥以及他的好朋友有哪些吗？', 8history8: 8Human: 你好，我叫  
蜘蛛侠。我的好朋友包括钢铁侠、美国队⻓和绿巨⼈。\nAI: 你好，蜘蛛侠！很⾼兴认识你。你和  
钢铁侠、美国队⻓以及绿巨⼈都是超级英雄，真是⼀个强⼤的团队！你们最近有什么冒险吗？  
\nHuman: 我住在纽约。\nAI: 纽约是⼀个充满活⼒的城市，适合超级英雄们活动！你在纽约的⽣  
活怎么样？有没有遇到什么有趣的事情或者挑战？\nHuman: 我使⽤的装备是由斯塔克⼯业提供  
的。\nAI: 哇，斯塔克⼯业的装备⼀定⾮常先进！钢铁侠的技术总是让⼈惊叹。你最喜欢你使⽤的  
哪⼀件装备？它有什么特别的功能吗？', 8entities8: {'蜘蛛侠': '蜘蛛侠是⼀个超级英雄，他的好朋友  
包括钢铁侠、美国队⻓和绿巨⼈。', '钢铁侠': '钢铁侠是蜘蛛侠的好朋友之⼀。', '美国队⻓': '美国队  
⻓是蜘蛛侠的好朋友之⼀。', '绿巨⼈': '绿巨⼈是蜘蛛侠的好朋友之⼀。', '纽约': '蜘蛛侠住在纽约。',  
'斯塔克⼯业': '斯塔克⼯业提供了蜘蛛侠使⽤的装备。'}, 8text8: '蜘蛛侠住在纽约。他的好朋友包括  
钢铁侠、美国队⻓和绿巨⼈。这些超级英雄们组成了⼀个强⼤的团队，常常⼀起⾯对各种挑战和冒  
险！你对他们的故事有什么特别的兴趣吗？'}  

### 3.5 ConversationKGMemory(了解)

ConversationKGMemory是一种基于知识图谱（Knowledge Graph）的对话记忆模块，它比  
ConversationEntityMemory 更进一步，不仅能识别和存储实体，还能捕捉实体之间的复杂关系，形成  
结构化的知识网络。  
特点：  
知识图谱结构 将对话内容转化为 (头实体, 关系, 尾实体) 的三元组形式  
动态关系推理  
举例：  

````
1
pip  install  networkx
1
#1.导入相关包
2
from langchain.memory import ConversationKGMemory
````


<!-- PDF 第 30 页 -->


````
3
from langchain.chat_models import ChatOpenAI
4
5
# 2.定义LLM
6
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
7
8
# 3.定义ConversationKGMemory对象
9
memory = ConversationKGMemory(llm=llm)
10
11
# 4.保存会话
12
memory.save_context({"input": "向山姆问好"}, {"output": "山姆是谁"})
13
memory.save_context({"input": "山姆是我的朋友"}, {"output": "好的"})
14
15
# 5.查询会话
16
memory.load_memory_variables({"input": "山姆是谁"})
````

{8history8: 8On ⼭姆: ⼭姆 是 我的朋友.'}  

````
1
memory.get_knowledge_triplets("她最喜欢的颜色是红色")
1
[KnowledgeTriple(subject='山姆', predicate='是', object_='我的朋友'),
2
KnowledgeTriple(subject='山姆', predicate='最喜欢的颜色是', object_='红色')]
````


### 3.6 VectorStoreRetrieverMemory(了解)

VectorStoreRetrieverMemory是一种基于向量检索的先进记忆机制，它将对话历史存储在向量数据库  
中，通过语义相似度检索相关信息，而非传统的线性记忆方式。每次调用时，就会查找与该记忆关联最  
高的k个文档。  
适用场景：这种记忆特别适合需要长期记忆和语义理解的复杂对话系统。  
原理：  
![第 30 页配图 1](./images/langchain_04_p030_img01.png)

举例：  

<!-- PDF 第 31 页 -->


````
1
import os
2
import dotenv
3
from langchain_openai import OpenAIEmbeddings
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
embeddings_model = OpenAIEmbeddings(
11
    model="text-embedding-ada-002"
12
)
1
# 1.导入相关包
2
from langchain_openai import OpenAIEmbeddings
3
from langchain.memory import VectorStoreRetrieverMemory
4
from langchain_community.vectorstores import FAISS
5
from langchain.memory import ConversationBufferMemory
6
7
# 2.定义ConversationBufferMemory对象
8
memory = ConversationBufferMemory()
9
memory.save_context({"input": "我最喜欢的食物是披萨"}, {"output": "很高兴知道"})
10
memory.save_context({"Human": "我喜欢的运动是跑步"}, {"AI": "好的,我知道了"})
11
memory.save_context({"Human": "我最喜欢的运动是足球"}, {"AI": "好的,我知道了"})
12
13
# 3.定义向量嵌入模型
14
embeddings_model = OpenAIEmbeddings(
15
    model="text-embedding-ada-002"
16
)
17
18
# 4.初始化向量数据库
19
vectorstore = FAISS.from_texts(memory.buffer.split("\n"), embeddings_model)  # 空初始化
20
21
# 5.定义检索对象
22
retriever = vectorstore.as_retriever(search_kwargs=dict(k=1))
23
24
# 6.初始化VectorStoreRetrieverMemory
25
memory = VectorStoreRetrieverMemory(retriever=retriever)
26
27
print(memory.load_memory_variables({"prompt": "我最喜欢的食物是"}))
````

{8history8: 8Human: 我最喜欢的⻝物是披萨'}  

<!-- PDF 第 32 页 -->
