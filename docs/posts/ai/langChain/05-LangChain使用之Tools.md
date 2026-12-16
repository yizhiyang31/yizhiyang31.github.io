---
title: 第05章：LangChain使用之Tools
excerpt: 尚硅谷 LangChain 课程：第05章：LangChain使用之Tools。
author: yizhiyang
date: 2026-12-16
category:
  - 人工智能
tag:
  - LangChain
  - 大模型
  - 学习笔记
---

# 第05章：LangChain使用之Tools

<!-- more -->

<!-- PDF 第 1 页 -->


# 第05章：LangChain使用之Tools


## 1、Tools概述


### 1.1 介绍

要构建更强大的AI工程应用，只有生成文本这样的“ 纸上谈兵”能力自然是不够的。工具Tools不仅仅  
是“肢体”的延伸，更是为“大脑”插上了想象力的“翅膀”。借助工具，才能让AI应用的能力真正具  
备无限的可能，才能从“ 认识世界”走向“ 改变世界”。  
![第 1 页配图 1](./images/langchain_05_p001_img01.png)

Tools 用于扩展大语言模型（LLM）的能力，使其能够与外部系统、API 或自定义函数交互，从而完成  
仅靠文本生成无法实现的任务（如搜索、计算、数据库查询等）。  
![第 1 页配图 2](./images/langchain_05_p001_img02.png)

特点：  

<!-- PDF 第 2 页 -->

增强 LLM 的功能：让 LLM 突破纯文本生成的限制，执行实际操作（如调用搜索引擎、查询数据  
库、运行代码等）  
支持智能决策：在Agent 工作流中，LLM 根据用户输入动态选择最合适的 Tool 完成任务。  
模块化设计：每个 Tool 专注一个功能，便于复用和组合（例如：搜索工具 + 计算工具 + 天气查  
询工具）  
LangChain 拥有大量第三方工具。请访问工具集成查看可用工具列表。  
https://python.langchain.com/v0.2/docs/integrations/tools/  

### 1.2 Tool 的要素

Tools 本质上是封装了特定功能的可调用模块，是Agent、Chain或LLM可以用来与世界互动的接口。  
Tool 通常包含如下几个要素：  
name ：工具的名称  
description ：工具的功能描述  
该工具输入的JSON模式  
要调用的函数  
return_direct ：是否应将工具结果直接返回给用户（仅对Agent相关）  
实操步骤：  
步骤1：将name、description 和 JSON模式作为上下文提供给LLM  
步骤2：LLM会根据提示词推断出需要调用哪些工具，并提供具体的调用参数信息  
步骤3：用户需要根据返回的工具调用信息，自行触发相关工具的回调  
注意：  
如果⼯具具有精心选择的名称、描述和JSON模式，则模型的性能将更好。  
下⼀章内容我们可以看到⼯具的调⽤动作可以通过Agent⾃主接管。  
![第 2 页配图 1](./images/langchain_05_p002_img01.png)


<!-- PDF 第 3 页 -->


## 2、自定义工具


### 2.1 两种自定义方式

第1种：使用@tool装饰器（自定义工具的最简单方式）  
装饰器默认使用函数名称作为工具名称，但可以通过参数name_or_callable 来覆盖此设置。  
同时，装饰器将使用函数的文档字符串作为工具的描述，因此函数必须提供文档字符串。  
第2种：使用StructuredTool.from_function类方法  
这类似于@tool 装饰器，但允许更多配置和同步/异步实现的规范。  

### 2.2 几个常用属性

Tool由几个常用属性组成：  
属性  
类型  
描述  
str  
必选的，在提供给LLM或Agent的工具集中必须是唯一的。  

````
name
````

可选但建议，描述工具的功能。LLM或Agent将使用此描述作  
str  

````
description
````

为上下文，使用它确定工具的使用  
Pydantic  
可选但建议，可用于提供更多信息（例如，few-shot示例）  

````
args_schema
````

BaseModel  
或验证预期参数。  
仅对Agent相关。当为True时，在调用给定工具后，Agent将  
boolean  

````
return_direct
````

停止并将结果直接返回给用户。  

### 2.3 具体实现


#### 方式1：@tool 装饰器

举例1：  

````
1
from langchain.tools import tool
2
3
@tool
4
def add_number(a:int,b:int)->int:
5
    """两个整数相加"""
6
    return a + b
7
8
9
print(f"name = {add_number.name}")
10
print(f"args = {add_number.args}")
11
print(f"description = {add_number.description}")
12
print(f"return_direct = {add_number.return_direct}")
13
14
res = add_number.invoke({"a":10,"b":20})
15
print(res)
````


<!-- PDF 第 4 页 -->

name = add_number  
description = 两个整数相加  
args = {8a8: {8title8: 8A8, 8type8: 8integer8}, 8b8: {8title8: 8B8, 8type8: 8integer8}}  
return_direct = False  
30  
说明：return_direct参数的默认值是False。当return_direct=False时，工具执行结果会返回给  
Agent，让Agent决定下一步操作；而return_direct=True则会中断这个循环，直接结束流程，返回结  
果给用户。  
举例2：通过@tool的参数设置进行重置  

````
1
from langchain.tools import tool
2
3
4
@tool(name_or_callable="add_two_number",description="two number 
add",return_direct=True)
5
def add_number(a:int,b:int)->int:
6
    """两个整数相加"""
7
    return a + b
8
9
10
print(f"name = {add_number.name}")
11
print(f"description = {add_number.description}")
12
print(f"args = {add_number.args}")
13
print(f"return_direct = {add_number.return_direct}")
14
15
res = add_number.invoke({"a":10,"b":20})
16
print(res)
````

name = add_two_number  
description = two number add  
args = {8a8: {8title8: 8A8, 8type8: 8integer8}, 8b8: {8title8: 8B8, 8type8: 8integer8}}  
return_direct = True  
30  
补充：还可以修改参数的说明  

````
1
from langchain.tools import tool
2
from pydantic import BaseModel, Field
3
4
class FieldInfo(BaseModel):
5
    a :int = Field(description="第1个参数")
6
    b :int = Field(description="第2个参数")
7
8
@tool(name_or_callable="add_two_number",description="two number 
add",args_schema=FieldInfo,return_direct=True)
9
def add_number(a:int,b:int)->int:
10
    """两个整数相加"""
11
    return a + b
12
````


<!-- PDF 第 5 页 -->


````
13
14
print(f"name = {add_number.name}")
15
print(f"description = {add_number.description}")
16
print(f"args = {add_number.args}")
17
print(f"return_direct = {add_number.return_direct}")
18
19
res = add_number.invoke({"a":10,"b":20})
20
print(res)
````

name = add_two_number  
description = two number add  
args = {8a8: {8description8: '第1个参数', 8title8: 8A8, 8type8: 8integer8}, 8b8: {8description8: '第2个参数',  
8title8: 8B8, 8type8: 8integer8}}  
return_direct = True  
30  

#### 方式2：StructuredTool的from_function()

StructuredTool.from_function 类方法提供了比@tool 装饰器更多的可配置性，而无需太多额外的代  
码。  
举例1：  

````
1
from langchain_core.tools import StructuredTool
2
3
4
def search_function(query: str):
5
    return "LangChain"
6
7
8
search1 = StructuredTool.from_function(
9
    func=search_function,
10
    name="Search",
11
    description="useful for when you need to answer questions about current events"
12
)
13
14
print(f"name = {search1.name}")
15
print(f"description = {search1.description}")
16
print(f"args = {search1.args}")
17
18
search1.invoke("hello")
````

name = Search  
description = useful for when you need to answer questions about current events  
args = {8query8: {8title8: 8Query8, 8type8: 8string8}}  
8LangChain8  
举例2：  

<!-- PDF 第 6 页 -->


````
1
from langchain_core.tools import StructuredTool
2
from pydantic import Field,BaseModel
3
4
class FieldInfo(BaseModel):
5
    query: str = Field(description="要检索的关键词")
6
7
def search_function(query: str):
8
    return "LangChain"
9
10
11
search1 = StructuredTool.from_function(
12
    func=search_function,
13
    name="Search",
14
    description="useful for when you need to answer questions about current events",
15
    args_schema=FieldInfo,
16
    return_direct=True,
17
)
18
19
print(f"name = {search1.name}")
20
print(f"description = {search1.description}")
21
print(f"args = {search1.args}")
22
print(f"return_direct = {search1.return_direct}")
23
24
search1.invoke("hello")
````

name = Search  
description = useful for when you need to answer questions about current events  
args = {8query8: {8description8: '要检索的关键词', 8title8: 8Query8, 8type8: 8string8}}  
return_direct = True  
8LangChain8  

### 2.4 工具调用举例

我们通过大模型分析用户需求，判断是否需要调用指定工具。  

#### 举例1：大模型分析调用工具


````
1
#1.导入相关依赖
2
from langchain_community.tools import MoveFileTool
3
from langchain_core.messages import HumanMessage
4
from langchain_core.utils.function_calling import convert_to_openai_function
5
import os
6
import dotenv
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
# 2.定义LLM模型
15
chat_model =ChatOpenAI(model="gpt-4o-mini",temperature=0)
````


<!-- PDF 第 7 页 -->


````
16
17
# 3.定义工具
18
tools = [MoveFileTool()]
19
20
# 4.这里需要将工具转换为openai函数，后续再将函数传入模型调用
21
functions = [convert_to_openai_function(t) for t in tools]
22
23
# print(functions[0])
24
25
# 5. 提供大模型调用的消息列表
26
messages = [HumanMessage(content="将文件a移动到桌面")]
27
28
# 6.模型使用函数
29
response = chat_model.invoke(
30
    input = messages,
31
    functions=functions
32
)
33
34
print(response)
````

content=88 additional_kwargs={'function_call': {'arguments':  

````
'{"source_path":"a","destination_path":"/Users/YourUsername/Desktop/a"}', 'name': 
````

'move_file'}, 'refusal': None} response_metadata={8token_usage8: {8completion_tokens8: 27,  
8prompt_tokens8: 76, 8total_tokens8: 103, 8completion_tokens_details8:  
{8accepted_prediction_tokens8: 0, 8audio_tokens8: 0, 8reasoning_tokens8: 0,  
8rejected_prediction_tokens8: 0}, 8prompt_tokens_details8: {8audio_tokens8: 0,  
8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-mini-2024-07-188, 8system_fingerprint8:  
8fp_efad92c60b8, 8id8: 8chatcmpl-CBtFfgfF6JSIcHpZwpCrAm7xfPcZf8, 8service_tier8: None,  
8finish_reason8: 8function_call8, 8logprobs8: None} id=8run--767ea1fe-3ae8-4d38-a4d0-  
e6e2e697d295-08 usage_metadata={8input_tokens8: 76, 8output_tokens8: 27, 8total_tokens8:  
103, 8input_token_details8: {8audio8: 0, 8cache_read8: 0}, 8output_token_details8: {8audio8: 0,  
8reasoning8: 0}}  
模型绑定工具，调用模型，传入Message对象。  
作为对照，修改代码：  

````
1
response = chat_model.invoke(
2
    [HumanMessage(content="今天的天气怎么样？")],
3
    functions=functions
4
)
5
6
print(response)
````

content=8抱歉，我⽆法提供实时天⽓信息。你可以通过天⽓预报⽹站或应⽤程序查看今天的天⽓  
情况。' additional_kwargs={'refusal': None} response_metadata={8token_usage8:  
{8completion_tokens8: 27, 8prompt_tokens8: 74, 8total_tokens8: 101,  
8completion_tokens_details8: {8accepted_prediction_tokens8: 0, 8audio_tokens8: 0,  
8reasoning_tokens8: 0, 8rejected_prediction_tokens8: 0}, 8prompt_tokens_details8:  
{8audio_tokens8: 0, 8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-mini-2024-07-188,  
8system_fingerprint8: 8fp_efad92c60b8, 8id8: 8chatcmpl-CBtuCLFV3MpclylCUY2nvyvv4ySLx8,  

<!-- PDF 第 8 页 -->

8service_tier8: None, 8finish_reason8: 8stop8, 8logprobs8: None} id=8run--00930aff-a6c3-45a6-  
8925-a85c135baedb-08 usage_metadata={8input_tokens8: 74, 8output_tokens8: 27,  
8total_tokens8: 101, 8input_token_details8: {8audio8: 0, 8cache_read8: 0},  
8output_token_details8: {8audio8: 0, 8reasoning8: 0}}  

#### 调用工具说明

两种情况：  
情况1：大模型决定调用工具  
如果模型认为需要调用工具（如 MoveFileTool ），返回的 message 会包含：  
content : 通常为空（因为模型选择调用工具，而非生成自然语言回复）。  
additional_kwargs : 包含工具调用的详细信息：  

````
1
AIMessage(
2
    content='',  # 无自然语言回复
3
    additional_kwargs={
4
        'function_call': {
5
            'name': 'move_file',  # 工具名称
6
            'arguments': 
'{"source_path":"a","destination_path":"/Users/YourUsername/Desktop/a"}'  # 工具参数
7
        }
8
    }
9
)
````

情况2：大模型不调用工具  
如果模型认为无需调用工具（例如用户输入与工具无关），返回的 message 会是普通文本回复：  

````
1
AIMessage(
2
    content='我没有找到需要移动的文件。',  # 自然语言回复
3
    additional_kwargs={'refusal': None}  # 无工具调用
4
)
````


#### 举例2：确定工具并调用


````
1
# 定义LLM模型
2
chat_model =ChatOpenAI(model="gpt-4o-mini",temperature=0)
3
4
# 定义工具
5
tools = [MoveFileTool()]
6
7
# 将工具转换为openai函数
8
functions = [convert_to_openai_function(t) for t in tools]
9
10
# 提供消息列表
11
messages = [HumanMessage(content="将本目录下的abc.txt文件移动到
C:\\Users\\shkst\\Desktop")]
12
````


<!-- PDF 第 9 页 -->


````
13
# 模型调用
14
response = chat_model.invoke(
15
    input=messages,
16
    functions=functions
17
)
18
19
print(response)
````

content=88 additional_kwargs={8function_call8: {8arguments8:  
8{7source_path7:7abc.txt7,7destination_path7:7C:\\Users\\shkst\\Desktop\\abc.txt7}8, 8name8:  
8move_file8}, 8refusal8: None} response_metadata={8token_usage8: {8completion_tokens8: 32,  
8prompt_tokens8: 86, 8total_tokens8: 118, 8completion_tokens_details8:  
{8accepted_prediction_tokens8: 0, 8audio_tokens8: 0, 8reasoning_tokens8: 0,  
8rejected_prediction_tokens8: 0}, 8prompt_tokens_details8: {8audio_tokens8: 0,  
8cached_tokens8: 0}}, 8model_name8: 8gpt-4o-mini-2024-07-188, 8system_fingerprint8:  
8fp_efad92c60b8, 8id8: 8chatcmpl-C0VovYCSwz4rPSd6vFlOZ4iGdM6P38, 8service_tier8: None,  
8finish_reason8: 8function_call8, 8logprobs8: None} id=8run--f8191da7-6093-4ea0-ae28-  
17e703676392-08 usage_metadata={8input_tokens8: 86, 8output_tokens8: 32, 8total_tokens8:  
118, 8input_token_details8: {8audio8: 0, 8cache_read8: 0}, 8output_token_details8: {8audio8: 0,  
8reasoning8: 0}}  
(1) 检查是否需要调用工具  

````
1
import json
2
3
if "function_call" in response.additional_kwargs:
4
    tool_name = response.additional_kwargs["function_call"]["name"]
5
    tool_args = json.loads(message.additional_kwargs["function_call"]["arguments"])
6
    print(f"调用工具: {tool_name}, 参数: {tool_args}")
7
else:
8
    print("模型回复:", response.content)
````

调⽤⼯具: move_file, 参数: {8source_path8: 8abc.txt8, 8destination_path8:  
8C:\Users\shkst\Desktop\abc.txt8}  
(2) 实际执行工具调用  

````
1
from langchain.tools import MoveFileTool
2
3
if "move_file" in response.additional_kwargs["function_call"]["name"]:
4
    tool = MoveFileTool()
5
    result = tool.run(tool_args)  # 执行工具
6
    print("工具执行结果:", result)
````

⼯具执⾏结果: File moved successfully from abc.txt to C:\Users\shkst\Desktop\abc.txt.  

<!-- PDF 第 10 页 -->
