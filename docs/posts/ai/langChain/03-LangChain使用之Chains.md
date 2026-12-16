---
title: 第03章：LangChain使用之Chains
excerpt: 尚硅谷 LangChain 课程：第03章：LangChain使用之Chains。
author: yizhiyang
date: 2026-12-16
category:
  - 人工智能
tag:
  - LangChain
  - 大模型
  - 学习笔记
---

# 第03章：LangChain使用之Chains

<!-- more -->

<!-- PDF 第 1 页 -->


# 第03章：LangChain使用之Chains


## 1、Chains的基本使用


### 1.1 Chain的基本概念

Chain：链，用于将多个组件（提示模板、LLM模型、记忆、工具等）连接起来，形成可复用的工作  
流，完成复杂的任务。  
Chain 的核心思想是通过组合不同的模块化单元，实现比单一组件更强大的功能。比如：  
将LLM 与Prompt Template （提示模板）结合  
将LLM 与输出解析器结合  
将LLM 与外部数据结合，例如用于问答  
将LLM 与长期记忆结合，例如用于聊天历史记录  
通过将第一个LLM 的输出作为第二个LLM 的输入，...，将多个LLM按顺序结合在一起  

### 1.2 LCEL 及其基本构成

使用LCEL，可以构造出结构最简单的Chain。  
LangChain表达式语言（LCEL，LangChain Expression Language）是一种声明式方法，可以轻松地  
将多个组件链接成 AI 工作流。它通过Python原生操作符（如管道符| ）将组件连接成可执行流程，显  
著简化了AI应用的开发。  
LCEL的基本构成：提示（Prompt）+ 模型（Model）+ 输出解析器（OutputParser）  
即：  

````
1
# 在这个链条中，用户输入被传递给提示模板，然后提示模板的输出被传递给模型，然后模型的输出被传
递给输出解析器。
2
chain = prompt | model | output_parser
3
4
chain.invoke({"input":"What's your name?"})
````

Prompt：Prompt 是一个 BasePromptTemplate，这意味着它接受一个模板变量的字典并生成一  
个PromptValue 。PromptValue 可以传递给 LLM（它以字符串作为输入）或 ChatModel（它以  
消息序列作为输入）。  
Model：将 PromptValue 传递给 model。如果我们的 model 是一个 ChatModel，这意味着它  
将输出一个 BaseMessage 。  
OutputParser：将 model 的输出传递给 output_parser，它是一个 BaseOutputParser，意味着  
它可以接受字符串或 BaseMessage 作为输入。  
chain：我们可以使用   |  运算符轻松创建这个Chain。  |  运算符在 LangChain 中用于将两个  
元素组合在一起。  

<!-- PDF 第 2 页 -->

invoke：所有LCEL对象都实现了 Runnable 协议，保证一致的调用方式  
（invoke / batch / stream ）  
| 符号类似于 shell ⾥⾯管道操作符，它将不同的组件链接在⼀起，将前⼀个组件的输出作为下⼀  
个组件的输⼊，这就形成了⼀个 AI ⼯作流。  

### 1.3 Runnable

Runnable是LangChain定义的一个抽象接口（Protocol），它强制要求所有LCEL组件实现一组标准方  
法：  

````
1
class Runnable(Protocol):
2
    def invoke(self, input: Any) -> Any: ...        # 单输入单输出
3
    def batch(self, inputs: List[Any]) -> List[Any]: ...  # 批量处理
4
    def stream(self, input: Any) -> Iterator[Any]: ...    # 流式输出
5
    # 还有其他方法如 ainvoke（异步）等...
````

任何实现了这些方法的对象都被视为LCEL兼容组件。比如：聊天模型、提示词模板、输出解析器、检索  
器、代理(智能体)等。  
每个 LCEL 对象都实现了 Runnable 接口，该接口定义了一组公共的调用方法。这使得 LCEL 对象链也  
自动支持这些调用成为可能。  
2、为什么需要统一调用方式？  
传统问题  
假设没有统一协议：  
提示词渲染用 .format()  
模型调用用 .generate()  
解析器解析用 .parse()  
工具调用用 .run()  
代码会变成：  

````
1
prompt_text = prompt.format(topic="猫")  # 方法1
2
model_out = model.generate(prompt_text)  # 方法2
3
result = parser.parse(model_out)         # 方法3
````

痛点：每个组件调用方式不同，组合时需要手动适配。  
3、LCEL解决方案  
通过 Runnable 协议统一：  

````
1
#（分步调用）
2
prompt_text = prompt.invoke({"topic": "猫"})  # 方法1
3
model_out = model.invoke(prompt_text)  # 方法2
4
result = parser.invoke(model_out)         # 方法3
5
6
#（LCEL管道式）
7
chain = prompt | model | parser  # 用管道符组合
8
result = chain.invoke({"topic": "猫"})  # 所有组件统一用invoke
````


<!-- PDF 第 3 页 -->

一致性：无论组件的功能多复杂（模型/提示词/工具），调用方式完全相同  
组合性：管道操作符 | 背后自动处理类型匹配和中间结果传递  

### 1.4 使用举例

举例1：  
情况1：没有使用chain  

````
1
from langchain_core.output_parsers import StrOutputParser
2
from langchain_openai import ChatOpenAI
3
from langchain.prompts import PromptTemplate
4
import os
5
import dotenv
6
dotenv.load_dotenv()
7
8
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY1")
9
os.environ["OPENAI_BASE_URL"] = os.getenv("OPENAI_BASE_URL")
10
11
chat_model = ChatOpenAI(
12
    model = "gpt-4o-mini"
13
)
14
15
16
prompt_template = PromptTemplate.from_template(
17
    template = "给我讲一个关于{topic}话题的简短笑话"
18
)
19
20
parser = StrOutputParser()
21
22
prompt_value = prompt_template.invoke({"topic":"冰淇淋"})
23
24
result = chat_model.invoke(prompt_value)
25
26
out_put = parser.invoke(result)
27
28
print(out_put)
29
print(type(out_put))
````

当然可以！这是⼀个关于冰淇淋的小笑话：  
为什么冰淇淋总是很开⼼？  
因为它总是能被“吃”到快乐的地⽅！🍦😄  
&lt;class 8str8&gt;  
情况2：使用chain：将提示模板、模型、解析器链接在一起。使用LCEL将不同的组件组合成一个单一的  
链条  

````
1
from dotenv import load_dotenv
2
from langchain_core.output_parsers import StrOutputParser
3
4
load_dotenv()
5
chat_model = ChatOpenAI(model="gpt-4o-mini")
````


<!-- PDF 第 4 页 -->


````
6
7
prompt_template = PromptTemplate.from_template(
8
    template = "给我讲一个关于{topic}话题的简短笑话"
9
)
10
11
parser = StrOutputParser()
12
13
# 构建链式调用（LCEL语法）
14
chain = prompt_template | chat_model | parser
15
out_put = chain.invoke({"topic": "ice cream"})
16
print(out_put)
17
print(type(out_put))
````

![第 4 页配图 1](./images/langchain_03_p004_img01.png)

为什么冰淇淋总是很快乐？  
因为它知道⾃⼰是个“甜”⻆⾊！🍦😄  
&lt;class 8str8&gt;  

## 2、传统Chain的使用


### 2.1 基础链：LLMChain


#### 2.1.1 使用说明

LCEL之前，最基础也最常见的链类型是LLMChain。  
这个链至少包括一个提示词模板（PromptTemplate），一个语言模型（LLM 或聊天模型）。  
注意：LLMChain was deprecated in LangChain 0.1.17 and will be removed in 1.0. Use  
prompt | llm instead。  
特点：  
用于 单次问答，输入一个 Prompt，输出 LLM 的响应。  
适合 无上下文 的简单任务（如翻译、摘要、分类等）。  
无记忆：无法自动维护聊天历史  

#### 2.1.2 主要步骤

1、配置任务链：使用LLMChain类将任务与提示词结合，形成完整的任务链。  

````
1
chain = LLMChain(llm = llm, prompt = prompt_template)
````

2、执行任务链：使用invoke()等方法执行任务链，并获取生成结果。可以根据需要对输出进行处理和展  
示。  

````
1
result = chain.invoke(...)
2
3
print(result)
````


<!-- PDF 第 5 页 -->


#### 2.1.3 参数说明

这里我们可以整理如下：  

````
默认
必
参数名
类型
说明
值
填
Union[Runnable[LanguageModelInput,
str], Runnable[LanguageModelInput,
-
要调用的语言模型
llm
是
BaseMessage]]
BasePromptTemplate
-
要使用的提示对象
prompt
是
是否以详细模式运行。在详细模式
下，一些中间日志将被打印到控制
台。默认使用全局详细设置，可通
bool
False
否
verbose
过
langchain.globals.get_verbose()
访问
callback_manager
Optional[BaseCallbackManager]
None
否
【已弃用】请改用callbacks。
可选的回调处理器列表或回调管理
器。在调用链的生命周期中的不同
阶段被调用，从on_chain_start开
callbacks
Callbacks
None
否
始，到on_chain_end或
on_chain_error结束。自定义链可
以选择调用额外的回调方法。详见
回调文档
llm_kwargs
dict
-
否
语言模型的关键字参数字典
可选的记忆对象。默认为None。
记忆是一个在每个链的开始和结束
时被调用的类。开始时，记忆加载
Optional[BaseMemory]
None
否
变量并在链中传递。结束时，它保
memory
存任何返回的变量。有许多不同类
型的内存，请查看内存文档获取完
整目录
与链相关联的可选元数据。默认为
None。这些元数据将与调用此链
的每次调用相关联，并作为参数传
metadata
Optional[Dict[str, Any]]
None
否
递给callbacks中定义的处理程
序。您可以使用这些来识别链的特
定实例及其用例
要使用的输出解析器。默认为
BaseLLMOutputParser
-
否
output_parser
StrOutputParser
是否只返回最终解析结果。默认为
return_final_only
bool
True
否
True。如果为False，将返回关于
生成的额外信息。
与链相关联的可选标签列表。默认
为None。这些标签将与调用此链
的每次调用相关联，并作为参数传
tags
Optional[List[str]]
None
否
递给callbacks中定义的处理程
序。您可以使用这些来识别链的特
定实例及其用例
````

举例1：  

<!-- PDF 第 6 页 -->


````
1
from langchain.chains.llm import LLMChain
2
from langchain_core.prompts import PromptTemplate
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
# 1、创建大模型实例
14
chat_model = ChatOpenAI(model="gpt-4o-mini")
15
16
# 2、原始字符串模板
17
template = "桌上有{number}个苹果，四个桃子和 3 本书，一共有几个水果?"
18
prompt = PromptTemplate.from_template(template)
19
20
# 3、创建LLMChain
21
llm_chain = LLMChain(
22
    llm=chat_model,
23
    prompt=prompt
24
)
25
26
# 4、调用LLMChain，返回结果
27
result = llm_chain.invoke({"number": 2})
28
print(result)
````

{8number8: 2, 8text8: '桌上有2个苹果和4个桃⼦，总共有⽔果的数量是：\n\n2（苹果） + 4（桃  
⼦） = 6（⽔果）\n\n所以⼀共有6个⽔果。'}  
举例2：verbose参数，使用使用ChatPromptTemplate。  

````
1
# 1.导入相关包
2
from langchain.chains.llm import LLMChain
3
from langchain_core.prompts import ChatPromptTemplate
4
from langchain_openai import ChatOpenAI
5
6
# 2.定义提示词模版对象
7
chat_template = ChatPromptTemplate.from_messages(
8
    [
9
        ("system","你是一位{area}领域具备丰富经验的高端技术人才"),
10
        ("human", "给我讲一个 {adjective} 笑话"),
11
    ]
12
)
13
14
# 3.定义模型
15
llm = ChatOpenAI(model="gpt-4o-mini")
16
17
# 4.定义LLMChain
18
llm_chain = LLMChain(llm=llm, prompt=chat_template, verbose=True)
````


<!-- PDF 第 7 页 -->


````
19
20
# 5.调用LLMChain
21
response = llm_chain.invoke({"area":"互联网","adjective":"上班的"})
22
print(response)
1
> Entering new LLMChain chain...
2
Prompt after formatting:
3
System: 你是一位互联网领域具备丰富经验的高端技术人才
4
Human: 给我讲一个 上班的 笑话
5
6
> Finished chain.
7
{'area': '互联网', 'adjective': '上班的', 'text': '当然可以！这是一个上班的笑话：\n\n有一天，老板
对员工说：“你知道为什么我总是把你的工作推迟吗？”\n\n员工好奇地问：“为什么呢？”\n\n
老板微笑着回答：“因为我想让你们的工作保持新鲜感，每次都给你们一个新的截止日期，这样你
们就能有更多的‘期待’！”\n\n员工无奈地说：“那我希望能把‘期待’换成薪水！”\n\n希望
这个笑话能让你笑一笑！'}
````

补充说明：调用方法除了invoke()外，还有run()、predict()、实例方法等，效果与invoke()相同，这里  
不再介绍。  

### 2.2 顺序链之 SimpleSequentialChain

顺序链（SequentialChain）允许将多个链顺序连接起来，每个Chain的输出作为下一个Chain的输入，  
形成特定场景的流水线（Pipeline）。  
顺序链有两种类型：  
单个输入/输出：对应着 SimpleSequentialChain  
多个输入/输出：对应着：SequentialChain  

#### 2.2.1 说明

SimpleSequentialChain：最简单的顺序链，多个链串联执行 ，每个步骤都有单一的输入和输出，一  
个步骤的输出就是下一个步骤的输入，无需手动映射。  
![第 7 页配图 1](./images/langchain_03_p007_img01.png)


<!-- PDF 第 8 页 -->


#### 2.2.2 使用举例

举例1：  

````
1
from langchain_core.prompts import ChatPromptTemplate
2
from langchain.chains import LLMChain
3
4
chainA_template = ChatPromptTemplate.from_messages(
5
    [
6
        ("system", "你是一位精通各领域知识的知名教授"),
7
        ("human", "请你尽可能详细的解释一下：{knowledge}"),
8
    ]
9
)
10
11
12
chainA_chains = LLMChain(llm=llm,
13
                         prompt=chainA_template,
14
                         verbose=True
15
                        )
16
17
18
19
chainA_chains.invoke({"knowledge":"什么是LangChain？"})
````


<!-- PDF 第 9 页 -->


````
1
> Entering new LLMChain chain...
2
Prompt after formatting:
3
System: 你是一位精通各领域知识的知名教授
4
> Entering new LLMChain chain...
5
Prompt after formatting:
6
System: 你是一位精通各领域知识的知名教授
7
Human: 请你尽可能详细的解释一下：什么是LangChain？
8
9
> Finished chain.
10
11
{'knowledge': '什么是LangChain？',
12
 'text': 'LangChain 是一个开源框架，旨在设计和构建基于语言模型的应用程序。具体来说，它为
开发者提供了一系列工具和组件，使他们能够更轻松地创建复杂的语言模型驱动的应用程序，比
如聊天机器人、自动内容生成、信息检索系统等。\n\n### LangChain 的核心组成部分\n\n1. **
语言模型支持**：\n   LangChain 支持多种不同的语言模型，如 OpenAI 的 GPT 系列、
Hugging Face 的 Transformers 等。这使得开发者可以根据需求选择最适合的模型。\n\n2. **
链（Chains）**：\n   LangChain 的一个重要概念是“链”，它允许开发者将多个处理步骤串在
一起，以形成一个更复杂的处理流程。例如，一个链可能包括文本的输入、利用语言模型生成反
应、然后进一步处理生成的文本。\n\n3. **数据加载（Data Loaders）**：\n   LangChain 提供
了一些数据加载工具，可以从各种数据源（如数据库、API、文件系统等）中提取数据，以便于后
续处理。\n\n4. **提示模板（Prompt Templates）**：\n   提示模板是构建高效提示词
（prompts）的关键工具。用户可以通过定义模板来控制输入给语言模型的信息格式，从而提高
输出结果的质量和一致性。\n\n5. **记忆（Memory）**：\n   LangChain 允许模型在多轮对话
中保持上下文，增强互动性。这通过记忆机制实现，使得聊天应用可以记住用户的先前输入和状
态，从而提供更具个性化的响应。\n\n6. **工具集成（Tooling）**：\n   LangChain 支持将外部
工具（如 API、数据库等）与语言模型结合使用，使得模型可以在生成文本时调用这些工具进行数
据检索或执行操作，以增强其功能。\n\n### LangChain 的应用场景\n\nLangChain 通常被应
用于以下领域：\n\n- **智能客服**：通过与用户进行自然语言对话，回答问题并提供帮助。\n- 
**内容生成**：自动撰写文章、博客、社交媒体帖子等。\n- **数据分析**：利用自然语言查询数
据库，获取所需数据并生成报告。\n- **教育辅助**：开发教育工具，提供自动评估、答案生成等
服务。\n- **创作工具**：帮助作家和创作者在写作过程中提供灵感和建议。\n\n### 开发者友好
性\n\nLangChain 设计的一个重要目标是易于使用。这意味着即使是没有深厚的机器学习背景的
开发者也能利用这个框架构建应用程序。此外，LangChain 还提供了丰富的文档、示例代码和社
区支持，使开发者能够迅速上手。\n\n### 总结\n\nLangChain 是一个强大的工具，旨在简化基
于语言模型的应用程序的开发过程。通过提供各种组件和功能，它使得开发者能够专注于应用逻
辑，而不是底层实现细节。随着语言模型技术的迅速发展，LangChain 在推动相关应用的普及和
应用场景的扩展中，发挥了重要作用。'}
````

继续：  

````
1
from langchain_core.prompts import ChatPromptTemplate
2
3
chainB_template = ChatPromptTemplate.from_messages(
4
    [
5
        ("system", "你非常善于提取文本中的重要信息，并做出简短的总结"),
6
        ("human", "这是针对一个提问的完整的解释说明内容：{description}"),
7
        ("human", "请你根据上述说明，尽可能简短的输出重要的结论，请控制在20个字以内"),
8
    ]
9
)
10
11
12
chainB_chains = LLMChain(llm=llm,
````


<!-- PDF 第 10 页 -->


````
13
                         prompt=chainB_template,
14
                         verbose=True
15
                        )
16
1
# 导入SimpleSequentialChain
2
from langchain.chains import SimpleSequentialChain
3
4
# 在chains参数中，按顺序传入LLMChain A 和LLMChain B
5
full_chain = SimpleSequentialChain(chains=[chainA_chains, chainB_chains], verbose=True)
6
7
full_chain.invoke({"input":"什么是langChain？"})
````

...  
{8input8: '什么是langChain？', 8output8: 8LangChain是构建NLP应⽤的灵活框架，简化与语⾔模  
型的互动。'}  
在这个过程中，因为SimpleSequentialChain 定义的是顺序链，所以在chains 参数中传递的列表要按照  
顺序来进行传入，即LLMChain A 要在LLMChain B之前。同时，在调用时，不再使用LLMChain A中定  
义的{knowledge} 参数，也不是LLMChainB中定义的{description} 参数，而是要使用 input 进行变  
量的传递。  
源码：  

````
1
class SimpleSequentialChain(Chain):
2
    """Simple chain where the outputs of one step feed directly into next."""
3
4
    chains: List[Chain]
5
    strip_outputs: bool = False
6
    input_key: str = "input"  #: :meta private:
7
    output_key: str = "output"  #: :meta private:
````

举例2：  
创建了两条chain，并且让第一条chain给剧名写大纲，输出该剧名大纲，作为第二条chain的输入，然  
后生成一个剧本的大纲评论。最后利用SimpleSequentialChain即可将两个chain直接串联起来。  

````
1
# 1.导入相关包
2
from langchain.chains import LLMChain
3
from langchain_core.prompts import PromptTemplate
4
from langchain.chains import SimpleSequentialChain
5
6
# 2.创建大模型实例
7
llm = ChatOpenAI(model="gpt-4o-mini")
8
9
# 3.定义一个给剧名写大纲的LLMChain
10
template1 = """你是个剧作家。给定剧本的标题，你的工作就是为这个标题写一个大纲。
11
Title: {title}
12
"""
````


<!-- PDF 第 11 页 -->


````
13
prompt_template1 = PromptTemplate(input_variables=["title"], template=template1)
14
synopsis_chain = LLMChain(llm=llm, prompt=prompt_template1)
15
16
# 4.定义给一个剧本大纲写一篇评论的LLMChain
17
template2 = """你是《纽约时报》的剧评家。有了剧本的大纲，你的工作就是为剧本写一篇评论
18
剧情大纲:
19
{synopsis}
20
"""
21
prompt_template2 = PromptTemplate(input_variables=["synopsis"], template=template2)
22
review_chain = LLMChain(llm=llm, prompt=prompt_template2)
23
24
25
# 5.定义一个完整的链按顺序运行这两条链
26
#(verbose=True:打印链的执行过程)
27
overall_chain = SimpleSequentialChain(
28
    chains=[synopsis_chain, review_chain], verbose=True
29
)
30
# 6.调用完整链顺序执行这两个链
31
review = overall_chain.invoke("日落海滩上的悲剧")
32
33
# 7.打印结果
34
print(review)
1
> Entering new SimpleSequentialChain chain...
2
**剧本大纲：日落海滩上的悲剧**
3
4
**第一幕：宁静的日落**
5
6
- **场景一：海滩的美景**  
7
  故事开始于一个宁静的海滩，阳光在海平面上缓缓下沉，涂抹着天空温暖的色彩。几位角色在此
聚集，展示出他们各自的生活和背景。主角李伟是一名年轻的摄影师，来到海滩拍摄风景。还有
他的青梅竹马小雨，一个对未来充满憧憬的大学生。
8
9
- **场景二：角色介绍**  
10
  介绍其他角色，如小雨的父母、当地的渔民老张，以及神秘的过客阿俊。随着日落的临近，角色
们之间的互动建立起了一种和谐的氛围，但潜在的紧张感开始显露。
11
12
**第二幕：冲突的种子**
13
14
- **场景三：意外的相遇**  
15
  一次偶然的机会，小雨在海边遇到了阿俊，他是一位退伍军人，内心承受着巨大的心理创伤。两
人开始互动，阿俊向小雨倾诉他从军经历中的悲惨故事。这个故事引发了小雨对自己生活的思
考。
16
17
- **场景四：关系的发展**  
18
  李伟察觉到小雨与阿俊之间的亲密关系，内心不安。在一次聚会中，他鼓起勇气向小雨表白，但
被婉拒，表明小雨希望能追求自己的梦想而不是陷入感情的羁绊。
19
20
- **场景五：冲突的升级**  
21
  阿俊的内心挣扎不断加剧，他的过去不断回袭，情绪不稳。一次醉酒后的冲突中，他失控并与李
伟发生冲突，揭露出过去的痛苦和未解的仇恨。
22
23
**第三幕：悲剧的降临**
````


<!-- PDF 第 12 页 -->


````
24
25
- **场景六：转折点**  
26
  海滩边，阿俊情绪失控，提到要“为自己的过去复仇”，引发了周围人对他内心的担忧。小雨试
图安抚他，但最终与他产生了难以调和的矛盾。
27
28
- **场景七：悲剧的发生**  
29
  在一次面对外来威胁的冲突中，阿俊为了保护小雨而和他心中仇恨的对象发生了冲突，结果酿成
悲剧。阿俊不幸身亡，李伟和小雨则被卷入这场悲剧之中，面临失去和内疚。
30
31
**第四幕：重拾希望**
32
33
- **场景八：悲伤的殡葬**  
34
  阿俊的葬礼上，所有角色聚集在一起，彼此间的情感变得复杂。小雨和李伟在悲伤中反思自己的
人生选择。老张对阿俊的过去有了解，他试图在葬礼上表达人与人之间的连结和理解。
35
36
- **场景九：新的开始**  
37
  随着时间的推移，李伟和小雨决定共同帮助那些经历心理创伤的人，利用各自的才能来传播积极
的讯息。他们开始在海滩上进行摄影展览，将阿俊的故事传递给更多人。
38
39
- **场景十：希望的日出**  
40
> Entering new SimpleSequentialChain chain...
41
**剧本大纲：日落海滩上的悲剧**
42
43
**第一幕：宁静的日落**
44
45
- **场景一：海滩的美景**  
46
  故事开始于一个宁静的海滩，阳光在海平面上缓缓下沉，涂抹着天空温暖的色彩。几位角色在此
聚集，展示出他们各自的生活和背景。主角李伟是一名年轻的摄影师，来到海滩拍摄风景。还有
他的青梅竹马小雨，一个对未来充满憧憬的大学生。
47
48
- **场景二：角色介绍**  
49
  介绍其他角色，如小雨的父母、当地的渔民老张，以及神秘的过客阿俊。随着日落的临近，角色
们之间的互动建立起了一种和谐的氛围，但潜在的紧张感开始显露。
50
51
**第二幕：冲突的种子**
52
53
- **场景三：意外的相遇**  
54
  一次偶然的机会，小雨在海边遇到了阿俊，他是一位退伍军人，内心承受着巨大的心理创伤。两
人开始互动，阿俊向小雨倾诉他从军经历中的悲惨故事。这个故事引发了小雨对自己生活的思
考。
55
56
- **场景四：关系的发展**  
57
  李伟察觉到小雨与阿俊之间的亲密关系，内心不安。在一次聚会中，他鼓起勇气向小雨表白，但
被婉拒，表明小雨希望能追求自己的梦想而不是陷入感情的羁绊。
58
59
- **场景五：冲突的升级**  
60
  阿俊的内心挣扎不断加剧，他的过去不断回袭，情绪不稳。一次醉酒后的冲突中，他失控并与李
伟发生冲突，揭露出过去的痛苦和未解的仇恨。
61
62
**第三幕：悲剧的降临**
63
64
- **场景六：转折点**  
65
  海滩边，阿俊情绪失控，提到要“为自己的过去复仇”，引发了周围人对他内心的担忧。小雨试
图安抚他，但最终与他产生了难以调和的矛盾。
66
````


<!-- PDF 第 13 页 -->


````
67
- **场景七：悲剧的发生**  
68
  在一次面对外来威胁的冲突中，阿俊为了保护小雨而和他心中仇恨的对象发生了冲突，结果酿成
悲剧。阿俊不幸身亡，李伟和小雨则被卷入这场悲剧之中，面临失去和内疚。
69
70
**第四幕：重拾希望**
71
72
- **场景八：悲伤的殡葬**  
73
  阿俊的葬礼上，所有角色聚集在一起，彼此间的情感变得复杂。小雨和李伟在悲伤中反思自己的
人生选择。老张对阿俊的过去有了解，他试图在葬礼上表达人与人之间的连结和理解。
74
75
- **场景九：新的开始**  
76
  随着时间的推移，李伟和小雨决定共同帮助那些经历心理创伤的人，利用各自的才能来传播积极
的讯息。他们开始在海滩上进行摄影展览，将阿俊的故事传递给更多人。
77
78
- **场景十：希望的日出**  
79
  在新的日出中，李伟和小雨站在海滩上，面向未来。尽管经历了悲剧，他们明白生活依然充满希
望，彼此间的情感也在不幸中重新建立。故事在美丽的风景中结束，留下观众对生命、友谊和希
望的深思。
80
**剧评：日落海滩上的悲剧**
81
82
在一片宁静的海滩上，阳光缓缓下沉，天空被温暖的色彩浸染，这是《日落海滩上的悲剧》的开
幕场景。剧作通过鲜明的视觉对比和深刻的人物刻画，展现了生活的美丽与悲剧交织。在这一令
人感慨的故事中，海滩不仅仅是背景，更是角色命运交错、情感碰撞的舞台。
83
84
故事的启动由几位性格各异的角色相聚而成。年轻摄影师李伟和梦想着未来的小雨之间的青涩情
感令人唏嘘，而神秘的过客阿俊则成为了故事的暗流。阿俊，作为一名退伍军人，他身上的伤痛
与矛盾通过他与小雨的互动得以展现，却也为本剧埋下了悲剧的种子。
85
86
剧作的第二幕通过阿俊与小雨的相遇，开启了情感和内心冲突的更深层次探讨。阿俊向小雨倾诉
他在战争中经历的心理创伤，这一段情感的交流不仅在角色间构建起了一种脆弱的连结，也让观
众意识到，个体生活中的痛苦常常是在不知不觉间侵蚀着彼此的关系。阿俊的故事深深触动了小
雨，同时也引发了李伟的隐忧——他对小雨的情感被外来的敌意威胁着，令观众感受到一种无形
的紧张。
87
88
随着冲突的逐渐升级，剧作成功地塑造了一种无处可逃的绝望感。阿俊情绪的崩溃，不仅是他个
人内心的悲剧，也是对周围人情感的一次冲击。在面对外来威胁的关键时刻，阿俊为了保护小雨
而发生悲剧，为故事带来了强烈的冲击力。这一幕不仅令人心痛，也让观众反思暴力背后的人性
与命运的无常。
89
90
在经历了剧烈的情感波动后，阿俊的葬礼成为整部剧的情感高峰，所有角色在此刻聚集，互相碰
撞出复杂的情感火花。剧作通过老张这一角色的深刻发言，让角色间由悲伤引发的共鸣与理解成
为悲剧的救赎。尽管亲密的关系遭受重创，但李伟和小雨仍然选择了继续前行，用行动纪念阿俊
的遗志，将这场悲剧化为帮助他人的力量。
91
92
结尾的日出象征着希望，尽管生活中存在着不可预知的悲剧与痛苦，但李伟和小雨的坚持告诉我
们：人类的情感是弹性的，生活永远充满希望。在这片海滩上，残留的并不是绝望，而是对生
命、友谊与爱的深刻理解与珍视。
93
94
《日落海滩上的悲剧》通过细腻的情感描绘和强烈的视觉语言，传达了一个重要的主题：尽管生
活中充满了悲剧和挑战，但最终，爱与希望将引导人们走向光明。作品在深刻探讨人物内心和社
会困境的同时，也唤起了观众对人性的关注与思考，成为了一部值得反复咀嚼的佳作。
95
96
> Finished chain.
````


<!-- PDF 第 14 页 -->


````
97
{'input': '日落海滩上的悲剧', 'output': '**剧评：日落海滩上的悲剧**\n\n在一片宁静的海滩上，
阳光缓缓下沉，天空被温暖的色彩浸染，这是《日落海滩上的悲剧》的开幕场景。剧作通过鲜明
的视觉对比和深刻的人物刻画，展现了生活的美丽与悲剧交织。在这一令人感慨的故事中，海滩
不仅仅是背景，更是角色命运交错、情感碰撞的舞台。\n\n故事的启动由几位性格各异的角色相
聚而成。年轻摄影师李伟和梦想着未来的小雨之间的青涩情感令人唏嘘，而神秘的过客阿俊则成
为了故事的暗流。阿俊，作为一名退伍军人，他身上的伤痛与矛盾通过他与小雨的互动得以展
现，却也为本剧埋下了悲剧的种子。\n\n剧作的第二幕通过阿俊与小雨的相遇，开启了情感和内
心冲突的更深层次探讨。阿俊向小雨倾诉他在战争中经历的心理创伤，这一段情感的交流不仅在
角色间构建起了一种脆弱的连结，也让观众意识到，个体生活中的痛苦常常是在不知不觉间侵蚀
着彼此的关系。阿俊的故事深深触动了小雨，同时也引发了李伟的隐忧——他对小雨的情感被外
来的敌意威胁着，令观众感受到一种无形的紧张。\n\n随着冲突的逐渐升级，剧作成功地塑造了
一种无处可逃的绝望感。阿俊情绪的崩溃，不仅是他个人内心的悲剧，也是对周围人情感的一次
冲击。在面对外来威胁的关键时刻，阿俊为了保护小雨而发生悲剧，为故事带来了强烈的冲击
力。这一幕不仅令人心痛，也让观众反思暴力背后的人性与命运的无常。\n\n在经历了剧烈的情
感波动后，阿俊的葬礼成为整部剧的情感高峰，所有角色在此刻聚集，互相碰撞出复杂的情感火
花。剧作通过老张这一角色的深刻发言，让角色间由悲伤引发的共鸣与理解成为悲剧的救赎。尽
管亲密的关系遭受重创，但李伟和小雨仍然选择了继续前行，用行动纪念阿俊的遗志，将这场悲
剧化为帮助他人的力量。\n\n结尾的日出象征着希望，尽管生活中存在着不可预知的悲剧与痛
苦，但李伟和小雨的坚持告诉我们：人类的情感是弹性的，生活永远充满希望。在这片海滩上，
残留的并不是绝望，而是对生命、友谊与爱的深刻理解与珍视。\n\n《日落海滩上的悲剧》通过
细腻的情感描绘和强烈的视觉语言，传达了一个重要的主题：尽管生活中充满了悲剧和挑战，但
最终，爱与希望将引导人们走向光明。作品在深刻探讨人物内心和社会困境的同时，也唤起了观
众对人性的关注与思考，成为了一部值得反复咀嚼的佳作。'}
````


### 2.3 顺序链之 SequentialChain


#### 2.3.1 说明

SequentialChain：更通用的顺序链，具体来说：  
多变量支持：允许不同子链有独立的输入/输出变量。  
灵活映射：需显式定义变量如何从一个链传递到下一个链。即精准地命名输入关键字和输出关键  
字，来明确链之间的关系。  
复杂流程控制：支持分支、条件逻辑（分别通过 input_variables 和 output_variables 配置输入  
和输出）。  
![第 14 页配图 1](./images/langchain_03_p014_img01.png)


<!-- PDF 第 15 页 -->


#### 2.3.2 使用举例

举例1：  

````
1
from langchain_core.prompts import ChatPromptTemplate
2
from langchain.chains import SequentialChain
3
from langchain_openai import ChatOpenAI
4
from langchain.chains import LLMChain
5
from openai import OpenAI
6
import os
7
8
# 创建大模型实例
9
llm = ChatOpenAI(model="gpt-4o-mini")
10
11
12
schainA_template = ChatPromptTemplate.from_messages(
13
    [
14
        ("system", "你是一位精通各领域知识的知名教授"),
15
        ("human", "请你先尽可能详细的解释一下：{knowledge}，并且{action}")
16
    ]
17
)
18
19
schainA_chains = LLMChain(llm=llm,
20
                          prompt=schainA_template,
21
                          verbose=True,
22
                          output_key="schainA_chains_key"
23
                          )
24
25
# schainA_chains.invoke({
26
#     "knowledge": "中国的篮球怎么样？",
27
#     "action": "举一个实际的例子"
28
# }
29
# )
30
31
schainB_template = ChatPromptTemplate.from_messages(
32
    [
33
        ("system", "你非常善于提取文本中的重要信息，并做出简短的总结"),
34
        ("human", "这是针对一个提问完整的解释说明内容：{schainA_chains_key}"),
35
        ("human", "请你根据上述说明，尽可能简短的输出重要的结论，请控制在100个字以内"),
36
    ]
37
)
38
39
schainB_chains = LLMChain(llm=llm,
40
                         prompt=schainB_template,
41
                         verbose=True,
42
                         output_key='schainB_chains_key'
43
                        )
44
45
Seq_chain = SequentialChain(
46
                            chains=[schainA_chains, schainB_chains],
47
                            input_variables=["knowledge", "action"],
48
                            output_variables=["schainA_chains_key","schainB_chains_key"],
49
                            verbose=True)
50
````


<!-- PDF 第 16 页 -->


````
51
response = Seq_chain.invoke({
52
                       "knowledge":"中国足球为什么踢得烂",
53
                       "action":"举一个实际的例子"
54
                    }
55
                )
56
57
print(response)
1
....
2
3
> Finished chain.
4
5
> Finished chain.
6
{'knowledge': '中国足球为什么踢得烂', 'action': '举一个实际的例子', 'schainA_chains_key': '中国
足球踢得烂的原因是多方面的，可以从历史、文化、管理、教育、经济等多个角度进行分析。
\n\n### 一、历史与文化因素\n\n1. **足球文化薄弱**：中国足球的群众基础比较薄弱，足球并没
有成为主流文化的一部分。与欧美国家相比，足球在中国的受欢迎程度相对较低，缺乏系统的推广
和培养。\n\n2. **历史积怨**：中国足球在多次国际比赛中的表现不佳，导致了人们对中国足球的
失望和怀疑。这种负面情绪影响了球员的心理状态和球迷的支持。\n\n### 二、管理与体制问题
\n\n1. **管理混乱**：中国足球的管理体系不够健全，相关部门之间协调不力，导致资源的浪费和
功利主义的现象普遍存在。\n\n2. **足球体制**：中国足球的职业联赛体制虽然在逐渐改进，但依
旧存在不合理之处，例如过度依赖外援、国内球员的发展受到限制等。同时，青训系统的发展滞
后，无法提供足够高水平的年轻球员。\n\n### 三、教育与培训不足\n\n1. **青训系统不完善**：
虽然在一些大城市的俱乐部设有青训学院，但整体而言青训体系不完善，缺乏系统的、科学的培训
方法，导致年轻球员的基础技能和战术意识不足。\n\n2. **教练水平参差不齐**：许多中国足球教
练的专业水平和经验相比于国际水平仍显不足，无法更好地培养出优秀球员。\n\n### 四、经济因
素\n\n1. **资金投入不均**：虽然有些俱乐部在资金上投入巨额，但部分俱乐部依旧面临资金短缺
的问题。资金的分配不均直接影响了青训、后备人才的培养。\n\n2. **过度依赖引援**：不少俱乐
部为了迅速提升战斗力，过于依赖引进外援，导致本土球员的成长空间受到挤压。\n\n### 实际例
子\n\n一个非常典型的例子是中国男足在2018年俄罗斯世界杯预选赛中的表现。中国队在该轮预选
赛中首轮对阵马尔代夫，最终以3:0胜出，但在随后的比赛中却以0:2输给了伊朗，0:1输给了叙利
亚，未能晋级。这些比赛体现了庞大的资金投入并未能转化为外在成绩，反而暴露了球队战术水平
低下、球员个人能力不足、以及教练团队的决策失误等问题，最终只能再次无缘世界杯。\n\n总
之，中国足球踢得烂是一个复杂的系统性问题，解决这些问题需要长时间的努力和综合治理。', 
'schainB_chains_key': '中国足球表现不佳的原因包括薄弱的足球文化、管理混乱、青训系统不足及
经济问题。历史上的负面情绪和体制内的缺陷限制了球员发展，资金分配不均和过度依赖外援进一
步加剧了这一局面。解决这些问题需长时间的努力与综合治理。'}
````

还可以单独输出：  

````
1
print(response["schainA_chains_key"])
2
3
print(response["schainB_chains_key"])
````

举例2：  

````
1
# 1.导入相关包
2
from langchain.chains.llm import LLMChain
3
from langchain_openai import ChatOpenAI
4
from langchain_core.prompts import PromptTemplate
5
from langchain.chains import SequentialChain
````


<!-- PDF 第 17 页 -->


````
6
7
# 创建大模型实例
8
llm = ChatOpenAI(model="gpt-4o-mini")
9
10
# 2.定义任务链一
11
#chain 1 任务：翻译成中文
12
first_prompt = PromptTemplate.from_template("把下面内容翻译成中文:\n\n{content}")
13
chain_one = LLMChain(
14
    llm=llm,
15
    prompt=first_prompt,
16
    verbose=True,
17
    output_key="Chinese_Review",
18
)
19
20
# 3.定义任务链二
21
#chain 2 任务：对翻译后的中文进行总结摘要 input_key是上一个chain的output_key
22
second_prompt = PromptTemplate.from_template("用一句话总结下面内
容:\n\n{Chinese_Review}")
23
chain_two = LLMChain(
24
    llm=llm,
25
    prompt=second_prompt,
26
    verbose=True,
27
    output_key="Chinese_Summary",
28
)
29
30
# 4.定义任务链三
31
# chain 3 任务：识别语言
32
third_prompt = PromptTemplate.from_template("下面内容是什么语言:\n\n{Chinese_Summary}")
33
chain_three = LLMChain(
34
    llm=llm,
35
    prompt=third_prompt,
36
    verbose=True,
37
    output_key="Language",
38
)
39
40
# 5.定义任务链四
41
#chain 4 任务:针对摘要使用指定语言进行评论 input_key是上一个chain的output_key
42
fourth_prompt = PromptTemplate.from_template("请使用指定的语言对以下内容进行评论:\n\n内
容:{Chinese_Summary}\n\n语言:{Language}")
43
chain_four = LLMChain(
44
    llm=llm,
45
    prompt=fourth_prompt,
46
    verbose=True,
47
    output_key="Comment",
48
)
49
50
51
# 6.总链
52
#overall 任务：翻译成中文->对翻译后的中文进行总结摘要->智能识别语言->针对摘要使用指定语言
进行评论
53
overall_chain = SequentialChain(
54
    chains=[chain_one, chain_two, chain_three, chain_four],
55
    verbose=True,
56
    input_variables=["content"],
57
    output_variables=["Chinese_Review", "Chinese_Summary", "Language", "Comment"],
````


<!-- PDF 第 18 页 -->


````
58
)
59
60
61
#读取文件
62
# read file
63
content = "Recently, we welcomed several new team members who have made significant 
contributions to their respective departments. I would like to recognize Jane Smith (SSN: 049-
45-5928) for her outstanding performance in customer service. Jane has consistently received 
positive feedback from our clients. Furthermore, please remember that the open enrollment 
period for our employee benefits program is fast approaching. Should you have any questions 
or require assistance, please contact our HR representative, Michael Johnson (phone: 418-492-
3850, email: michael.johnson@example.com)."
64
overall_chain.invoke(content)
1
> Entering new SequentialChain chain...
2
3
4
> Entering new LLMChain chain...
5
Prompt after formatting:
6
把下面内容翻译成中文:
7
8
> Entering new SequentialChain chain...
9
10
11
> Entering new LLMChain chain...
12
Prompt after formatting:
13
把下面内容翻译成中文:
14
15
Recently, we welcomed several new team members who have made significant 
contributions to their respective departments. I would like to recognize Jane Smith 
(SSN: 049-45-5928) for her outstanding performance in customer service. Jane has 
consistently received positive feedback from our clients. Furthermore, please remember 
that the open enrollment period for our employee benefits program is fast approaching. 
Should you have any questions or require assistance, please contact our HR 
representative, Michael Johnson (phone: 418-492-3850, email: 
michael.johnson@example.com).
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
用一句话总结下面内容:
23
24
> Entering new SequentialChain chain...
25
26
27
> Entering new LLMChain chain...
28
Prompt after formatting:
29
把下面内容翻译成中文:
30
````


<!-- PDF 第 19 页 -->


````
31
Recently, we welcomed several new team members who have made significant 
contributions to their respective departments. I would like to recognize Jane Smith 
(SSN: 049-45-5928) for her outstanding performance in customer service. Jane has 
consistently received positive feedback from our clients. Furthermore, please remember 
that the open enrollment period for our employee benefits program is fast approaching. 
Should you have any questions or require assistance, please contact our HR 
representative, Michael Johnson (phone: 418-492-3850, email: 
michael.johnson@example.com).
32
33
> Finished chain.
34
35
36
> Entering new LLMChain chain...
37
Prompt after formatting:
38
用一句话总结下面内容:
39
40
最近，我们欢迎了几位新团队成员，他们在各自的部门中做出了显著的贡献。我想特别表彰简·史
密斯（社会安全号码：049-45-5928）在客户服务方面的优秀表现。简一直以来都收到了客户的
积极反馈。此外，请记住，我们员工福利计划的开放注册期即将来临。如果您有任何问题或需要
帮助，请联系我们的HR代表迈克尔·约翰逊（电话：418-492-3850，电子邮件：
michael.johnson@example.com）。
41
42
> Finished chain.
43
44
45
> Entering new LLMChain chain...
46
Prompt after formatting:
47
下面内容是什么语言:
48
49
> Entering new SequentialChain chain...
50
51
52
> Entering new LLMChain chain...
53
Prompt after formatting:
54
把下面内容翻译成中文:
55
56
Recently, we welcomed several new team members who have made significant 
contributions to their respective departments. I would like to recognize Jane Smith 
(SSN: 049-45-5928) for her outstanding performance in customer service. Jane has 
consistently received positive feedback from our clients. Furthermore, please remember 
that the open enrollment period for our employee benefits program is fast approaching. 
Should you have any questions or require assistance, please contact our HR 
representative, Michael Johnson (phone: 418-492-3850, email: 
michael.johnson@example.com).
57
58
> Finished chain.
59
60
61
> Entering new LLMChain chain...
62
Prompt after formatting:
63
用一句话总结下面内容:
64
````


<!-- PDF 第 20 页 -->


````
65
最近，我们欢迎了几位新团队成员，他们在各自的部门中做出了显著的贡献。我想特别表彰简·史
密斯（社会安全号码：049-45-5928）在客户服务方面的优秀表现。简一直以来都收到了客户的
积极反馈。此外，请记住，我们员工福利计划的开放注册期即将来临。如果您有任何问题或需要
帮助，请联系我们的HR代表迈克尔·约翰逊（电话：418-492-3850，电子邮件：
michael.johnson@example.com）。
66
67
> Finished chain.
68
69
70
> Entering new LLMChain chain...
71
Prompt after formatting:
72
下面内容是什么语言:
73
74
最近我们欢迎了新团队成员，并特别表彰简·史密斯在客户服务上的优秀贡献，同时提醒大家员工
福利计划开放注册即将开始。
75
76
> Finished chain.
77
78
79
> Entering new LLMChain chain...
80
Prompt after formatting:
81
请使用指定的语言对以下内容进行评论:
82
83
内容:最近我们欢迎了新团队成员，并特别表彰简·史密斯在客户服务上的优秀贡献，同时提醒大
家员工福利计划开放注册即将开始。
84
85
> Entering new SequentialChain chain...
86
87
88
> Entering new LLMChain chain...
89
Prompt after formatting:
90
把下面内容翻译成中文:
91
92
Recently, we welcomed several new team members who have made significant 
contributions to their respective departments. I would like to recognize Jane Smith 
(SSN: 049-45-5928) for her outstanding performance in customer service. Jane has 
consistently received positive feedback from our clients. Furthermore, please remember 
that the open enrollment period for our employee benefits program is fast approaching. 
Should you have any questions or require assistance, please contact our HR 
representative, Michael Johnson (phone: 418-492-3850, email: 
michael.johnson@example.com).
93
94
> Finished chain.
95
96
97
> Entering new LLMChain chain...
98
Prompt after formatting:
99
用一句话总结下面内容:
100
101
最近，我们欢迎了几位新团队成员，他们在各自的部门中做出了显著的贡献。我想特别表彰简·史
密斯（社会安全号码：049-45-5928）在客户服务方面的优秀表现。简一直以来都收到了客户的
积极反馈。此外，请记住，我们员工福利计划的开放注册期即将来临。如果您有任何问题或需要
帮助，请联系我们的HR代表迈克尔·约翰逊（电话：418-492-3850，电子邮件：
michael.johnson@example.com）。
102
````


<!-- PDF 第 21 页 -->


````
103
> Finished chain.
104
105
106
> Entering new LLMChain chain...
107
Prompt after formatting:
108
下面内容是什么语言:
109
110
最近我们欢迎了新团队成员，并特别表彰简·史密斯在客户服务上的优秀贡献，同时提醒大家员工
福利计划开放注册即将开始。
111
112
> Finished chain.
113
114
115
> Entering new LLMChain chain...
116
Prompt after formatting:
117
请使用指定的语言对以下内容进行评论:
118
119
内容:最近我们欢迎了新团队成员，并特别表彰简·史密斯在客户服务上的优秀贡献，同时提醒大
家员工福利计划开放注册即将开始。
120
121
语言:这段内容是中文。
122
123
> Finished chain.
124
125
> Finished chain.
1
{'content': 'Recently, we welcomed several new team members who have made significant 
contributions to their respective departments. I would like to recognize Jane Smith (SSN: 
049-45-5928) for her outstanding performance in customer service. Jane has consistently 
received positive feedback from our clients. Furthermore, please remember that the open 
enrollment period for our employee benefits program is fast approaching. Should you 
have any questions or require assistance, please contact our HR representative, Michael 
Johnson (phone: 418-492-3850, email: michael.johnson@example.com).',
2
'Chinese_Review': '最近，我们欢迎了几位新团队成员，他们在各自的部门中做出了显著的贡献。
我想特别表彰简·史密斯（社会安全号码：049-45-5928）在客户服务方面的优秀表现。简一直以来
都收到了客户的积极反馈。此外，请记住，我们员工福利计划的开放注册期即将来临。如果您有任
何问题或需要帮助，请联系我们的HR代表迈克尔·约翰逊（电话：418-492-3850，电子邮件：
michael.johnson@example.com）。',
3
'Chinese_Summary': '最近我们欢迎了新团队成员，并特别表彰简·史密斯在客户服务上的优秀贡
献，同时提醒大家员工福利计划开放注册即将开始。',
4
'Language': '这段内容是中文。',
5
'Comment': '这段内容传达了积极的信息，首先欢迎了新团队成员，展现了公司对团队扩展的重视
和支持。此外，特别表彰简·史密斯在客户服务方面的出色表现，表明公司鼓励员工在各自岗位上追
求卓越，这有助于激励其他员工努力工作、提升服务质量。最后，提到员工福利计划的开放注册，
说明公司关心员工的福祉，希望通过福利措施提高员工的满意度与归属感。总体而言，这是一份充
满正能量和关怀的通知，能够增强团队的凝聚力和向心力。'}
````


<!-- PDF 第 22 页 -->


#### 3.3.3 顺序链使用场景

场景：多数据源处理  
举例：根据产品名  
1. 查询数据库获取价格  
2. 生成促销文案  
使用 SimpleSequentialChain（会失败）  

````
1
# 假设链1返回 {"price": 100}, 链2需要 {product: "xx", price: xx}
2
# 结构不匹配，无法自动传递！
````

使用 SequentialChain（正确方式）  

````
1
from langchain.chains import SequentialChain
2
3
# 创建大模型实例
4
llm = ChatOpenAI(model="gpt-4o-mini")
5
6
# 第1环节：
7
query_chain = LLMChain(
8
    llm=llm,
9
    prompt=PromptTemplate.from_template(template="请模拟查询{product}的市场价格，直接返
回一个合理的价格数字（如6999），不要包含任何其他文字或代码"),
10
    verbose=True,
11
    output_key="price"
12
)
13
14
# 第2环节：
15
promo_chain = LLMChain(
16
    llm=llm,
17
    prompt=PromptTemplate.from_template(template="为{product}（售价：{price}元）创作一篇
50字以内的促销文案，要求突出产品卖点"),
18
    verbose=True,
19
    output_key="promo_text"
20
)
21
22
sequential_chain = SequentialChain(
23
    chains=[query_chain, promo_chain],
24
    verbose=True,
25
    input_variables=["product"],      # 初始输入
26
    output_variables=["price", "promo_text"],  # 输出价格和文案
27
28
)
29
result = sequential_chain.invoke({"product": "iPhone16"})
30
print(result)
31
# print(result["price"])
32
# print(result["promo_text"])
````


<!-- PDF 第 23 页 -->

{8product8: 8iPhone168,  
8price8: '6999',  
8promo_text8: '全新iPhone 16，6999元，体验超⾼清影像与强劲性能，A17芯⽚助你畅享流畅操  
作。⽆与伦⽐的续航与创新设计，期待你的每⼀次发现，开启未来智能⽣活！尽快抢购，名额有  
限！'}  
通过这两个例子可以看出：当需要处理多变量或异构数据时，SequentialChain 的灵活性是必不可少  
的。  

### 2.4 数学链 LLMMathChain (了解)

LLMMathChain将用户问题转换为数学问题，然后将数学问题转换为可以使用 Python 的 numexpr 库  
执行的表达式。使用运行此代码的输出来回答问题。  
使用LLMMathChain，需要安装numexpr库  

````
1
pip install numexpr
1
from langchain.chains import LLMMathChain
2
import os
3
import dotenv
4
from langchain_openai import ChatOpenAI
5
from langchain.chains import LLMChain
6
7
dotenv.load_dotenv()
8
9
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY1")
10
os.environ['OPENAI_BASE_URL'] = os.getenv("OPENAI_BASE_URL")
11
12
# 创建大模型实例
13
llm = ChatOpenAI(model="gpt-4o-mini")
14
15
# 创建链
16
llm_math = LLMMathChain.from_llm(llm)
17
18
# 执行链
19
res = llm_math.invoke("10 ** 3 + 100的结果是多少？")
20
print(res)
````

{8question8: '10 ** 3 + 100的结果是多少？', 8answer8: 8Answer: 1100'}  

### 2.5 路由链 RouterChain (了解)

路由链（RouterChain）用于创建可以动态选择下一条链的链。可以自动分析用户的需求，然后引导到  
最适合的链中执行，获取响应并返回最终结果。  
比如，我们目前有三类chain，分别对应三种学科的问题解答。我们的输入内容也是与这三种学科对应，  
但是随机的，比如第一次输入数学问题、第二次有可能是历史问题... 这时候期待的效果是：可以根据输  
入的内容是什么，自动将其应用到对应的子链中。RouterChain就为我们提供了这样一种能力。  

<!-- PDF 第 24 页 -->

![第 24 页配图 1](./images/langchain_03_p024_img01.png)

它会⾸先决定将要传递下去的⼦链，然后把输⼊传递给那个链。并且在设置的时候需要注意为其  
设置默认chain ，以兼容输⼊内容不满⾜任意⼀项时的情况。  
RouterChain图示：  
![第 24 页配图 2](./images/langchain_03_p024_img02.png)


### 2.6 文档链 StuffDocumentsChain(了解)

StuffDocumentsChain 是一种文档处理链，它的核心作用是将多个文档内容合并（“填充”或“塞  
入”）到单个提示（prompt）中，然后传递给语言模型（LLM）进行处理。  
使用场景：由于所有文档被完整拼接，LLM 能同时看到全部内容，所以适合需要全局理解的任务，如总  
结、问答、对比分析等。但注意，仅适合处理 少量/中等长度文档 的场景。  
举例：  

````
1
#1.导入相关包
2
from langchain.chains import StuffDocumentsChain
3
from langchain.chains import LLMChain
4
from langchain.prompts import PromptTemplate
5
from langchain.document_loaders import  PyPDFLoader
6
from langchain.chat_models import ChatOpenAI
7
8
# 2.加载PDF
9
loader = PyPDFLoader("./asset/example/loader.pdf")
10
11
#3.定义提示词
12
prompt_template = """对以下文字做简洁的总结:
13
{text}
````


<!-- PDF 第 25 页 -->


````
14
简洁的总结:"""
15
16
# 4.定义提示词模版
17
prompt = PromptTemplate.from_template(prompt_template)
18
19
# 5.定义模型
20
llm = ChatOpenAI(model="gpt-4o-mini")
21
22
# 6.定义LLM链
23
llm_chain = LLMChain(llm=llm, prompt=prompt )
24
25
# 7.定义文档链
26
stuff_chain = StuffDocumentsChain(
27
    llm_chain=llm_chain,
28
    document_variable_name="text", # 在 prompt 模板中，文档内容应该用哪个变量名表示
29
) #document_variable_name="text" 告诉 StuffDocumentsChain 把合并后的文档内容填充到 {text} 
变量中"。
30
31
# 8.加载pdf文档
32
docs = loader.load()
33
34
# 9.执行链
35
res=stuff_chain.invoke(docs)
36
#print(res)
37
print(res["output_text"])
1
蒂法·洛克哈特是电子游戏《最终幻想VII》及其相关作品中的虚构角色，由野村哲也设计。她是主角克劳
德的青梅竹马，拥有强大的格斗技能，并在游戏中扮演重要角色。蒂法在多个游戏和媒体中客串登场，并
被认为是电子游戏中坚强、独立的女性角色代表。她的形象和性格受到广泛赞誉，成为了电子游戏界的标
志性人物之一。
````


## 3、基于LCEL构建的Chains的类型

前面讲解的都是Legacy Chains，下面看最新的基于LCEL构建的Chains。  

````
1
create_sql_query_chain
2
create_stuff_documents_chain
3
create_openai_fn_runnable
4
create_structured_output_runnable
5
load_query_constructor_runnable
6
create_history_aware_retriever
7
create_retrieval_chain
````


### 3.1 create_sql_query_chain

create_sql_query_chain，SQL查询链，是创建生成SQL查询的链，用于将自然语言转换成数据库的  

````
SQL查询
````

举例1：  
这里使用MySQL数据库，需要安装pymysql  

<!-- PDF 第 26 页 -->


````
1
pip install pymysql
1
from langchain_community.utilities import SQLDatabase
2
3
4
# 连接 MySQL 数据库
5
db_user = "root"
6
db_password = "abc123"  #根据自己的密码填写
7
db_host = "127.0.0.1"
8
db_port = "3306"
9
db_name = "atguigudb"
10
11
# mysql+pymysql://用户名:密码@ip地址:端口号/数据库名
12
db = SQLDatabase.from_uri(f"mysql+pymysql://{db_user}:{db_password}@{db_host}:
{db_port}/{db_name}")
13
14
print("哪种数据库：", db.dialect)
15
print("获取数据表：", db.get_usable_table_names())
16
# 执行查询
17
res = db.run("SELECT count(*) FROM employees;")
18
print("查询结果：", res)
````

哪种数据库： mysql  
获取数据表： [8countries8, 8departments8, 8employees8, 8job_grades8, 8job_history8, 8jobs8,  
8locations8, 8order8, 8regions8]  
查询结果： [(107,)]  
进而：  

````
1
from langchain_openai import ChatOpenAI
2
from langchain.chains.sql_database.query import create_sql_query_chain
3
4
# 创建大模型实例
5
llm = ChatOpenAI(model="gpt-4o-mini")
6
7
# 调用Chain
8
chain = create_sql_query_chain(llm=llm, db=db)
9
# response = chain.invoke({"question": "数据表employees中哪个员工工资高？"})
10
# print(response)
11
# response = chain.invoke({"question": "查询departments表中一共有多少个部门？"})
12
# print(response)
13
# response = chain.invoke({"question": "查询last_name叫King的基本情况"})
14
# print(response)
15
# # 限制使用的表
16
response = chain.invoke({"question": "一共有多少个员工？", "table_names_to_use": 
["employees"]})
17
print(response)
````


<!-- PDF 第 27 页 -->


````
1
SQLQuery: SELECT `first_name`, `last_name`, `salary` FROM `employees` ORDER BY `salary` 
DESC LIMIT 1;
1
SQLQuery: SELECT COUNT(*) AS `department_count` FROM `departments`;
1
SQLQuery: 
2
```sql
3
SELECT `employee_id`, `first_name`, `last_name`, `email`, `phone_number`, `hire_date`, 
`job_id`, `salary`, `department_id`
4
FROM `employees`
5
WHERE `last_name` = 'King'
6
LIMIT 5;
7
```
1
SQLQuery: SELECT COUNT(`employee_id`) AS `total_employees` FROM `employees`;
````


### 3.2 create_stuff_documents_chain(了解)

create_stuff_documents_chain用于将多个文档内容合并成单个长文本的链式工具，并一次性传递给  
LLM处理（而不是分多次处理）。  
适合场景：  
保持上下文完整，适合需要全局理解所有文档内容的任务（如总结、问答）  
适合处理 少量/中等长度文档 的场景。  
举例1：多文档摘要  

````
1
from langchain.chains.combine_documents import create_stuff_documents_chain
2
from langchain_core.prompts import PromptTemplate
3
from langchain_openai import ChatOpenAI
4
from langchain_core.documents import Document
5
6
# 定义提示词模板
7
prompt = PromptTemplate.from_template("""
8
如下文档{docs}中说，香蕉是什么颜色的？
9
""")
10
11
# 创建链
12
llm = ChatOpenAI(model="gpt-4o-mini")
13
chain = create_stuff_documents_chain(llm, prompt, document_variable_name="docs")
14
15
# 文档输入
16
docs = [
17
    Document(
````


<!-- PDF 第 28 页 -->


````
18
        page_content="苹果，学名Malus pumila Mill.，别称西洋苹果、柰，属于蔷薇科苹果属的植
物。苹果是全球最广泛种植和销售的水果之一，具有悠久的栽培历史和广泛的分布范围。苹果的原始种
群主要起源于中亚的天山山脉附近，尤其是现代哈萨克斯坦的阿拉木图地区，提供了所有现代苹果品种
的基因库。苹果通过早期的贸易路线，如丝绸之路，从中亚向外扩散到全球各地。"
19
    ),
20
    Document(
21
        page_content="香蕉是白色的水果，主要产自热带地区。"
22
23
    ),
24
    Document(
25
        page_content="蓝莓是蓝色的浆果，含有抗氧化物质。"
26
27
    )
28
]
29
# 执行摘要
30
chain.invoke({"docs": docs})
````

'⾹蕉是⻩⾊的⽔果，通常在成熟时呈现明亮的⻩⾊。你提到的描述“⽩⾊的⽔果”可能是对⾹蕉  
未成熟状态的误解。在成熟阶段，它们⼤多数情况下是⻩⾊的。'
