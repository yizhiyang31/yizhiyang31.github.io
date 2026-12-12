---
title: 第 4 章 传统序列模型
excerpt: RNN、LSTM、GRU 等传统序列模型、API 参数与案例实操。
author: yizhiyang
date: 2026-12-12
category:
  - 人工智能
tag:
  - NLP
  - 大模型
  - 学习笔记
---

# 第 4 章 传统序列模型

RNN、LSTM、GRU 等传统序列模型、API 参数与案例实操。

<!-- more -->

<!-- PDF 第 25 页 -->

> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

**第 4 章 传统序列模型**  

## 4.1 RNN

<!-- PDF 第 26 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 4.1.1 概述

在自然语言中，词语的顺序对于理解句子的含义至关重要。虽然词向量能够表示词语的  
语义，但它本身并不包含词语之间的顺序信息。  
为了解决这一问题，研究者提出 RNN（Recurrent Neural Network，循环神经网络）。  
RNN 会逐个读取句子中的词语，并在每一步结合当前词和前面的上下文信息，不断更  
新对句子的理解。通过这种机制，RNN 能够持续建模上下文，从而更准确地把握句子的整  
体语义。因此 RNN 曾是序列建模领域的主流模型，被广泛应用于各类 NLP 任务。  
说明：  
随着技术的发展，RNN 已经逐渐被结构更灵活、计算效率更高的 Transformer 模型所  
取代，后者已经成为当前自然语言处理的主流方法。  
尽管如此，RNN 仍然具有重要的学习价值。它所体现的“循环建模上下文”的思想，  
不仅为 LSTM 和 GRU 等改进模型奠定了基础，也有助于我们更好地理解 Transformer 等  
更复杂的架构。  

### 4.1.2 基础结构

RNN（循环神经网络）的核心结构是一个具有循环连接的隐藏层，它以时间步（time step）  
为单位，依次处理输入序列中的每个 token。  
在每个时间步，RNN 接收当前 token 的向量和上一个时间步的隐藏状态（即隐藏层的  
输出），计算并生成新的隐藏状态，并将其传递到下一时间步。  
具体结构如下图所示  
<!-- PDF 第 27 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 27 页配图](./images/nlp_p27_img34.jpg)

其中隐藏层的计算公式为 ，计算细节如下图所示：  
![第 27 页公式](./images/nlp_p27_formula2.png)

![第 27 页配图](./images/nlp_p27_img35.jpg)

说明：  
前面详细展示了基础 RNN 的内部结构，但 RNN 还存在更复杂的结构形式。为了更清  
晰地展示这些结构的连接方式，接下来将使用简化的示意图来表示，省略内部细节，突出整  
体结构。  
基础 RNN 的示意图如下  
<!-- PDF 第 28 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 28 页配图](./images/nlp_p28_img36.jpg)

### 4.1.3 多层结构

为了让模型捕捉更复杂的语言特征，可以将多个 RNN 层按层次堆叠起来，使不同层  
学习不同层次的语义信息。  
这种设计的核心假设是：底层网络更容易捕捉局部模式（如词组、短语），而高层网络  
则能学习更抽象的语义信息（如句子主题或语境）。  
多层 RNN 结构中，每一层的输出序列会作为下一层的输入序列，最底层 RNN 接收原  
始输入序列，顶层 RNN 的输出作为最终结果用于后续任务。  
![第 28 页配图](./images/nlp_p28_img37.jpg)

<!-- PDF 第 29 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 4.1.4 双向结构

基础的 RNN 在每个时间步只输出一个隐藏状态，该状态仅包含来自上文的信息，而  
无法利用当前词之后的下文。  
对于一些任务而言，这是一个明显的限制。比如在序列标注任务中，模型需要为每个  
token 预测一个标签，如果只能参考前文信息，往往难以做出准确判断。  
![第 29 页配图](./images/nlp_p29_img38.jpg)

而使用双向 RNN（Bidirectional RNN），模型可以在每个时间步同时利用前文和后文  
的信息，从而获得更全面的上下文表示，有助于提升序列标注等任务的预测效果。  
双向 RNN 同时使用两层 RNN：  
正向 RNN：按照时间顺序（从前到后）处理序列；  
反向 RNN：按照逆时间顺序（从后到前）处理序列。  
每个时间步的输出，是正向和反向隐藏状态的组合（例如拼接或求和）。具体结构如下  
图所示  
<!-- PDF 第 30 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 30 页配图](./images/nlp_p30_img39.jpg)

### 4.1.5 多层+双向结构

多层结构和双向结构还可组合使用，每层都是一个双向 RNN，如下图所示  
![第 30 页配图](./images/nlp_p30_img40.jpg)

### 4.1.6 API 使用

PyTorch 提供了 torch.nn.RNN 模块用于构建循环神经网络（Recurrent Neural Network,  
RNN）。该模块支持单层或多层结构，也可通过设置参数启用双向 RNN（bidirectional），  
适用于处理序列建模相关任务。  
<!-- PDF 第 31 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

#### 4.1.6.1 参数说明

构造 RNN 层所需的参数如下：  
```python
torch.nn.RNN(
    input_size,
    hidden_size,
    num_layers=1,
    nonlinearity="tanh",
    bias=True,
    batch_first=False,
    dropout=0.0,
    bidirectional=False,
    device=None,
    dtype=None,
)
```

各参数含义如下  
| 参数名 | 类型 | 说明 |
| --- | --- | --- |
| input_size | int | 每个时间步输入特征的维度（词向量维度） |
| hidden_size | int | 隐藏状态的维度 |
| num_layers | int | RNN 层数，默认为 1 |
| nonlinearity | str | 激活函数，'tanh'（默认）或 'relu' |
| bias | bool | 是否使用偏置项，默认 True |
| batch_first | bool | 输入张量是否是 (batch, seq, feature)，默认 False 表示<br>(seq,batch,feature) |
| dropout | float | 除最后一层外，其余层之间的 dropout 概率 |
| bidirectional | bool | 是否为双向 RNN，默认 False |
| device | torch.device or<br>str | 模块的初始化设备，如 'cuda','cpu' |
| dtype | torch.dtype | 模块初始化时的默认数据类型，如torch.float32 |

#### 4.1.6.2 输入输出

示例代码如下  
```python
rnn = torch.nn.RNN()
output, h_n = rnn(input, h_0)
```

输入输出内容如下  
<!-- PDF 第 32 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

| 输<br>入 | input | 输入序列，形状为(seq_len,batch_size,input_size)，如果 batch_first=True，则<br>为 (batch_size,seq_len,input_size) |
| --- | --- | --- |
|  | h_0 | 可选，初始隐藏状态，形状为 (num_layers × num_directions, batch_size,<br>hidden_size) |
| 输<br>出 | output | RNN 层的输出，包含最后一层每个时间步的隐藏状态，形状为 (seq_len,<br>batch_size,num_directions ×hidden_size )，如果如果 batch_first=True，则为<br>(batch_size,seq_len,num_directions×hidden_size) |
|  | h_n | 最后一个时间步的隐藏状态，包含每一层的每个方向，形状为 (num_layers×<br>num_directions,batch_size,hidden_size) |

输入输出形状如下  
- 单层单向  
![第 32 页配图](./images/nlp_p32_img41.jpg)

- 多层单向  
![第 32 页配图](./images/nlp_p32_img42.jpg)

- 单层双向  
<!-- PDF 第 33 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 33 页配图](./images/nlp_p33_img43.jpg)

- 多层双向  
![第 33 页配图](./images/nlp_p33_img44.jpg)

### 4.1.7 案例实操（智能输入法）

#### 4.1.7.1 需求说明

本案例旨在实现一个用于手机输入法的智能词语联想模型。  
具体需求为：根据用户当前已输入的文本内容，预测下一个可能输入的词语，要求返回概率  
最高的 5 个候选词供用户选择。  
例如：向模型输入“自然语言”，模型输出[“处理”、“理解”、“的”、“描述”、  
“生成”] ，如下图所示  
<!-- PDF 第 34 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 34 页配图](./images/nlp_p34_img45.jpg)

#### 4.1.7.2 需求分析

1）数据集处理  
在本任务中，模型需要根据用户已输入的文本预测下一个可能输入的词语，因此训练数  
据应具备自然语言上下文连续性和贴近真实使用场景的特点。  
可选数据来源包括：  
- 用户真实输入内容：如聊天记录、搜索历史、输入法日志等。这类数据最能反映真  
实输入场景，有助于模型学习用户输入习惯和上下文联想模式。  
- 开放领域对话语料：如论坛回复、社交平台评论、闲聊对话等。这类语料具有较强  
的口语化特征，能够提升模型在真实输入场景中的泛化能力。  
本任务使用的数据集为 https://huggingface.co/datasets/Jax-dan/HundredCV-Chat  
为了构造适用于“下一词预测”任务的训练样本，首先需要对原始语料进行分词。随后，  
采用滑动窗口的方式，从分词后的序列中提取连续的上下文片段，并以每个窗口的下一个词  
作为预测目标，构成输入-输出对，如下图所示  
<!-- PDF 第 35 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 35 页配图](./images/nlp_p35_img46.jpg)

2）模型结构设计  
本任务采用基于循环神经网络（RNN）的语言模型结构来实现“下一词预测”功能。  
模型整体由以下三个主要部分组成：  
![第 35 页配图](./images/nlp_p35_img47.jpg)

- 嵌入层（Embedding）  
将输入的词或字索引映射为稠密向量表示，便于后续神经网络处理。  
- 循环神经网络层（RNN）  
用于建模输入序列的上下文信息，输出最后一个时间步的隐藏状态作为上下文表示。  
- 输出层（Linear）  
将隐藏状态映射到词表大小的维度，生成对下一个词的概率预测。  
3）训练方案  
- 损失函数  
下一个词的预测本质为多分类问题，所以损失函数采用 CrossEntropyLoss，其结合了  
softmax 和交叉熵计算。  
- 优化器  
使用 Adam 优化器，具有较强的收敛能力和稳定性。  

#### 4.1.7.3 需求实现

1）项目结构  
项目结构如下图所示  
<!-- PDF 第 36 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 36 页配图](./images/nlp_p36_img48.jpg)

2）完整代码  
（1）数据预处理  
本模块负责将原始数据进行清洗、分词、编码与划分，最终生成模型可直接读取的标准  
格式数据集，并保存到 jsonl 文件中，如下图所示  
![第 36 页配图](./images/nlp_p36_img49.jpg)

具体代码如下：  
```python
# process.py
import time
```

<!-- PDF 第 37 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
import torch
from torch import nn
from torch.utils.tensorboard import SummaryWriter
from tqdm import tqdm
from dataset import get_dataloader
from model import InputMethodModel
from tokenizer import JiebaTokenizer
import config
def train_one_epoch(model, dataloader, loss_function, optimizer, device):
    """
    训练一个 epoch。
    :param model: 输入法模型。
    :param dataloader: 数据加载器。
    :param loss_function: 损失函数。
    :param optimizer: 优化器。
    :param device: 设备。
    :return: 平均损失。
    """
    total_loss = 0
    model.train()
    for inputs, targets in tqdm(dataloader, desc='训练'):
        # 将数据移到设备
        inputs, targets = inputs.to(device), targets.to(device)
        optimizer.zero_grad()
        # 前向传播
        outputs = model(inputs)
        # 计算损失
        loss = loss_function(outputs, targets)
        # 反向传播
        loss.backward()
        # 更新参数
        optimizer.step()
        total_loss += loss.item()
```

<!-- PDF 第 38 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    avg_loss = total_loss / len(dataloader)
    return avg_loss
def train():
    """
    模型训练主函数。
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print('设备:', device)
    # 获取数据加载器
    dataloader = get_dataloader()
    # 加载 tokenizer 和模型
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
    model = InputMethodModel(vocab_size=tokenizer.vocab_size).to(device)
    loss_function = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(),
lr=config.LEARNING_RATE)
    # TensorBoard 日志
    writer = SummaryWriter(log_dir=config.LOG_DIR /
time.strftime('%Y-%m-%d_%H-%M-%S'))
    best_loss = float('inf')
    for epoch in range(1, config.EPOCHS + 1):
        print(f'========== Epoch: {epoch} ==========')
        # 训练一个 epoch
        avg_loss = train_one_epoch(model, dataloader, loss_function,
optimizer, device)
        print(f'Loss: {avg_loss:.4f}')
        # 记录到 TensorBoard
        writer.add_scalar('Loss/train', avg_loss, epoch)
        # 保存最优模型
        if avg_loss < best_loss:
            best_loss = avg_loss
```

<!-- PDF 第 39 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
            torch.save(model.state_dict(), config.MODELS_DIR / 'model.pt')
            print('模型保存成功！')
if __name__ == '__main__':
    train()
```

（2）自定义分词器  
本模块负责分词、词表构建等功能。  
```xml
# tokenizer.py
import jieba
from tqdm import tqdm
jieba.setLogLevel(jieba.logging.WARNING)
class JiebaTokenizer:
    """
    基于 jieba 的分词器，用于分词、编码和词表管理。
    """
    unk_token = '<unk>'
    @staticmethod
    def tokenize(sentence):
        """
        对句子进行分词。
        :param sentence: 输入句子。
        :return: 分词后的 token 列表。
        """
        # 调用 jieba 分词
        return jieba.lcut(sentence)
    @classmethod
    def build_vocab(cls, sentences, vocab_file):
        """
        构建词表并保存到文件。
        :param sentences: 句子列表。
        :param vocab_file: 保存词表的文件路径。
        """
```

<!-- PDF 第 40 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```xml
        unique_words = set()
        for sentence in tqdm(sentences, desc='分词'):
            # 收集所有唯一词
            for word in cls.tokenize(sentence):
            unique_words.add(word)
        # 将 <unk> 放在词表首位
        vocab_list = [cls.unk_token] + list(unique_words)
        # 保存词表到文件
        with open(vocab_file, 'w', encoding='utf-8') as f:
            for word in vocab_list:
            f.write(word + '\n')
    @classmethod
    def from_vocab(cls, vocab_file):
        """
        从文件加载词表。
        :param vocab_file: 词表文件路径。
        :return: JiebaTokenizer 实例。
        """
        with open(vocab_file, 'r', encoding='utf-8') as f:
            vocab_list = [line.strip() for line in f.readlines()]
        return cls(vocab_list)
    def __init__(self, vocab_list):
        """
        初始化 tokenizer。
        :param vocab_list: 词表列表。
        """
        self.vocab_list = vocab_list
        self.vocab_size = len(vocab_list)
        # 建立词到索引映射
        self.word2index = {word: index for index, word in
enumerate(vocab_list)}
        # 建立索引到词的映射
        self.index2word = {index: word for index, word in
enumerate(vocab_list)}
        # 获取未知词索引
        self.unk_token_index = self.word2index[self.unk_token]
    def encode(self, sentence):
```

<!-- PDF 第 41 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```
        """
        将句子编码为索引列表。
        :param sentence: 输入句子。
        :return: 索引列表。
        """
        tokens = self.tokenize(sentence)
        # 将 token 转为索引，未知词用 unk 索引替代
        return [self.word2index.get(token, self.unk_token_index) for tokenin tokens]
```

（3）自定义数据集  
```python
# dataset.py
import torch
from torch.utils.data import Dataset, DataLoader
import pandas as pd
import config
class InputMethodDataset(Dataset):
    """
    输入法数据集类，用于加载 JSONL 文件并生成张量。
    """
    def __init__(self, file_path):
        """
        初始化数据集。
        :param file_path: 数据文件路径（JSONL 格式）。
        """
        self.data = pd.read_json(file_path,
lines=True).to_dict(orient='records')
    def __len__(self):
        """
        获取数据集样本数量。
        :return: 样本数量。
        """
        return len(self.data)
    def __getitem__(self, index):
```

<!-- PDF 第 42 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        """
        获取指定索引的数据样本。
        :param index: 数据索引。
        :return: (input_tensor, target_tensor)
        """
        input_tensor = torch.tensor(self.data[index]['input'],
dtype=torch.long)
        target_tensor = torch.tensor(self.data[index]['target'],
dtype=torch.long)
        return input_tensor, target_tensor
def get_dataloader(train=True):
    """
    获取数据加载器。
    :param train: 是否加载训练集（True 加载训练集，False 加载测试集）。
    :return: DataLoader 对象。
    """
    file_name = 'indexed_train.jsonl' if train else 'indexed_test.jsonl'
    dataset = InputMethodDataset(config.PROCESSED_DATA_DIR / file_name)
    return DataLoader(dataset, batch_size=config.BATCH_SIZE,
shuffle=True)
if __name__ == '__main__':
    dataloader = get_dataloader()
    for input_tensor, target_tensor in dataloader:
        print(input_tensor.shape, target_tensor.shape)
        break
```

（4）模型定义  
```python
# model.py
import torch
from torch import nn
from torchinfo import summary
import config
class InputMethodModel(nn.Module):
    """
```

<!-- PDF 第 43 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    输入法预测模型，基于 RNN 的序列模型。
    """
    def __init__(self, vocab_size):
        """
        初始化模型。
        :param vocab_size: 词表大小。
        """
        super().__init__()
        # 嵌入层：将 token 索引映射为稠密向量
        self.embedding = nn.Embedding(num_embeddings=vocab_size,
embedding_dim=config.EMBEDDING_DIM)
        # RNN：处理序列数据，提取上下文特征
        self.rnn = nn.RNN(
            input_size=config.EMBEDDING_DIM,
            hidden_size=config.HIDDEN_SIZE,
            batch_first=True
        )
        # 全连接层：将隐藏状态映射到词表大小的概率分布
        self.linear = nn.Linear(in_features=config.HIDDEN_SIZE,
out_features=vocab_size)
    def forward(self, x):
        """
        前向传播。
        :param x: 输入张量，形状 (batch_size, seq_len)。
        :return: 模型输出，形状 (batch_size, vocab_size)。
        """
        # 嵌入层处理输入序列
        embed = self.embedding(x) # (batch_size, seq_len, embedding_dim)
        # RNN 处理嵌入向量序列
        output, _ = self.rnn(embed) # (batch_size, seq_len, hidden_size)
        # 取最后一个时间步的输出进行分类
        result = self.linear(output[:, -1, :]) # (batch_size, vocab_size)
        return result
if __name__ == '__main__':
    model = InputMethodModel(vocab_size=20000).to('cuda')
```

<!-- PDF 第 44 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    # 创建随机 dummy 输入用于展示模型结构
    dummy_input = torch.randint(
        low=0,
        high=20000,
        size=(config.BATCH_SIZE, config.SEQ_LEN),
        dtype=torch.long,
        device='cuda'
    )
    # 打印模型摘要
    summary(model, input_data=dummy_input)
```

（5）模型训练  
```python
# train.py
import time
import torch
from torch import nn
from torch.utils.tensorboard import SummaryWriter
from tqdm import tqdm
from dataset import get_dataloader
from model import InputMethodModel
from tokenizer import JiebaTokenizer
import config
def train_one_epoch(model, dataloader, loss_function, optimizer, device):
    """
    训练一个 epoch。
    :param model: 输入法模型。
    :param dataloader: 数据加载器。
    :param loss_function: 损失函数。
    :param optimizer: 优化器。
    :param device: 设备。
    :return: 平均损失。
    """
    total_loss = 0
    model.train()
```

<!-- PDF 第 45 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    for inputs, targets in tqdm(dataloader, desc='训练'):
        # 将数据移到设备
        inputs, targets = inputs.to(device), targets.to(device)
        optimizer.zero_grad()
        # 前向传播
        outputs = model(inputs)
        # 计算损失
        loss = loss_function(outputs, targets)
        # 反向传播
        loss.backward()
        # 更新参数
        optimizer.step()
        total_loss += loss.item()
    avg_loss = total_loss / len(dataloader)
    return avg_loss
def train():
    """
    模型训练主函数。
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print('设备:', device)
    # 获取数据加载器
    dataloader = get_dataloader()
    # 加载 tokenizer 和模型
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
    model = InputMethodModel(vocab_size=tokenizer.vocab_size).to(device)
    loss_function = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(),
lr=config.LEARNING_RATE)
    # TensorBoard 日志
```

<!-- PDF 第 46 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    writer = SummaryWriter(log_dir=config.LOG_DIR /
time.strftime('%Y-%m-%d_%H-%M-%S'))
    best_loss = float('inf')
    for epoch in range(1, config.EPOCHS + 1):
        print(f'========== Epoch: {epoch} ==========')
        # 训练一个 epoch
        avg_loss = train_one_epoch(model, dataloader, loss_function,
optimizer, device)
        print(f'Loss: {avg_loss:.4f}')
        # 记录到 TensorBoard
        writer.add_scalar('Loss/train', avg_loss, epoch)
        # 保存最优模型
        if avg_loss < best_loss:
            best_loss = avg_loss
            torch.save(model.state_dict(), config.MODELS_DIR / 'model.pt')
            print('模型保存成功！')
if __name__ == '__main__':
    train()
```

（6）模型预测  
本模块用于展示模型预测效果，具体效果如下：  
<!-- PDF 第 47 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 47 页配图](./images/nlp_p47_img50.jpg)

具体代码如下：  
```python
# predict.py
import torch
from model import InputMethodModel
from tokenizer import JiebaTokenizer
import config
def predict_batch(input_tensor, model):
    """
    对一个 batch 的输入进行预测。
    :param input_tensor: 输入张量，形状 (batch_size, seq_len)。
    :param model: 输入法模型。
    :return: 每个样本 top-5 的索引列表。
    """
    model.eval()
    with torch.no_grad():
```

<!-- PDF 第 48 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        # 前向传播获取输出 logits
        output = model(input_tensor) # (batch_size, vocab_size)
        # 选取 top-5 概率最高的 token 索引
        predict_ids = torch.topk(output, k=5, dim=-1).indices #
(batch_size, 5)
    return predict_ids.tolist()
def predict(text, model, tokenizer, device):
    """
    对单条文本进行预测。
    :param text: 用户输入文本。
    :param model: 输入法模型。
    :param tokenizer: 分词器。
    :param device: 设备。
    :return: top-5 预测结果词汇列表。
    """
    # 编码文本为 token 索引
    input_ids = tokenizer.encode(text)
    # 转换为张量并移动到设备
    input_tensor = torch.tensor([input_ids], dtype=torch.long,
device=device)
    # 调用 batch 预测
    topk_ids = predict_batch(input_tensor, model)[0]
    # 索引映射回词语
    return [tokenizer.index2word[topk_id] for topk_id in topk_ids]
def run_predict():
    """
    启动预测交互程序。
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    # 加载 tokenizer
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
```

<!-- PDF 第 49 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    # 创建并加载模型
    model = InputMethodModel(vocab_size=tokenizer.vocab_size).to(device)
    model.load_state_dict(torch.load(config.MODELS_DIR / 'model.pt'))
    print('请输入词语：（输入 q 或者 quit 退出系统）')
    text = ''
    while True:
        user_input = input('> ')
        if user_input in ['q', 'quit']:
            print('感谢使用！')
            break
        if not user_input:
            print('请输入词语！')
            continue
        # 更新历史输入
        text += user_input
        print('历史输入：', text)
        # 获取预测结果
        topk_tokens = predict(text, model, tokenizer, device)
        print('预测结果：', topk_tokens)
if __name__ == '__main__':
    run_predict()
```

（7）模型评估  
本模块用于评估模型效果，评估指标为 Top-1 准确率和 Top-5 准确率。  
![第 49 页配图](./images/nlp_p49_img51.jpg)

具体代码如下：  
```python
# evaluate.py
import torch
from tqdm import tqdm
```

<!-- PDF 第 50 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
from tokenizer import JiebaTokenizer
import config
from model import InputMethodModel
from dataset import get_dataloader
from predict import predict_batch
def evaluate(model, dataloader, device):
    """
    评估模型。
    :param model: 输入法模型。
    :param dataloader: 数据加载器。
    :param device: 设备。
    :return: (top1_acc, topk_acc)
    """
    total_count = 0
    top1_correct = 0
    topk_correct = 0
    model.eval()
    for inputs, targets in tqdm(dataloader, desc='评估'):
        inputs = inputs.to(device)
        targets = targets.tolist()
        # 获取 top-5 预测结果
        predicted_ids = predict_batch(inputs, model)
        # 统计 top-1 和 top-5 正确率
        for pred, target in zip(predicted_ids, targets):
            if pred[0] == target:
            top1_correct += 1
            if target in pred:
            topk_correct += 1
            total_count += 1
    top1_acc = top1_correct / total_count
    topk_acc = topk_correct / total_count
    return top1_acc, topk_acc
def run_evaluate():
    """
    运行评估流程。
```

<!-- PDF 第 51 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
    model = InputMethodModel(vocab_size=tokenizer.vocab_size).to(device)
    model.load_state_dict(torch.load(config.MODELS_DIR / 'model.pt'))
    dataloader = get_dataloader(train=False)
    # 执行评估
    top1_acc, topk_acc = evaluate(model, dataloader, device)
    # 输出评估结果
    print("======= 评估结果 =======")
    print(f"Top-1 准确率: {top1_acc:.4f}")
    print(f"Top-5 准确率: {topk_acc:.4f}")
    print("========================")
if __name__ == '__main__':
    run_evaluate()
```

（8）配置文件  
```python
# config.py
from pathlib import Path
# 项目根目录
ROOT_DIR = Path(__file__).parent.parent
# 数据路径
RAW_DATA_DIR = ROOT_DIR / 'data' / 'raw'
PROCESSED_DATA_DIR = ROOT_DIR / 'data' / 'processed'
# 模型和日志路径
MODELS_DIR = ROOT_DIR / 'models'
LOG_DIR = ROOT_DIR / 'logs'
# 训练参数
SEQ_LEN = 5 # 输入序列长度
BATCH_SIZE = 64 # 批大小
```

<!-- PDF 第 52 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```
EMBEDDING_DIM = 64 # 嵌入层维度
HIDDEN_SIZE = 128 # RNN 隐藏层维度
LEARNING_RATE = 1e-3 # 学习率
EPOCHS = 30 # 训练轮数
```

### 4.1.8 存在问题

#### 4.1.8.1 概述

尽管循环神经网络（RNN）在处理序列数据方面具有天然优势，但它在实际应用中面  
临一个非常严重的问题：长期依赖建模困难。这指的是：在训练过程中，当输入序列很长时，  
模型难以有效学习早期输入对最终输出的影响。  
![第 52 页配图](./images/nlp_p52_img52.jpg)

#### 4.1.8.2 问题分析

上述问题的根本原因在于训练过程中存在的梯度消失或梯度爆炸问题。  
在训练 RNN 时，采用的是时间反向传播（Backpropagation Through Time, BPTT）方法，  
在反向传播过程中，梯度需要在每个时间步上不断链式传递，下图为 RNN 在训练过程中的  
计算图：  
![第 52 页配图](./images/nlp_p52_img53.jpg)

高清大图：  
![第 52 页配图](./images/nlp_p52_img54.jpg)

RNN计算图.svg  
根据上述计算图，可以得出  
<!-- PDF 第 53 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 53 页公式](./images/nlp_p53_formula3.png)

![第 53 页公式](./images/nlp_p53_formula4.png)

展开早期时间步的某一条路径（例如 ）可以得到  
展开其中一环 （为简单起见，按照标量推导）  
![第 53 页公式](./images/nlp_p53_formula5.png)

现有 ，令  
![第 53 页公式](./images/nlp_p53_formula6.png)

所以，早期路径的展开可以写为：  
![第 53 页公式](./images/nlp_p53_formula7.png)

![第 53 页配图](./images/nlp_p53_img55.jpg)

![第 53 页公式](./images/nlp_p53_formula8.png)

所以若 也小于 1，那么经过 的多次连乘，早期路径（例如 ）的  
<!-- PDF 第 54 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

由于早期时间步的梯度值几乎为 0，所以总梯度 几乎只会受到最近时间步的输入影  
![第 54 页公式](./images/nlp_p54_formula9.png)

响，换句话说，在权重参数 更新（ ）时，早期输入的信息几乎不会对  
![第 54 页公式](./images/nlp_p54_formula10.png)

这就导致模型只能学到短期依赖，而无法学到长期依赖。  
另外，若 大于 1（大到 大于 1），那么经过 的多次连乘，  
![第 54 页公式](./images/nlp_p54_formula11.png)

这两个问题是制约 RNN 学习长期依赖的主要瓶颈。  

## 4.2 LSTM

### 4.2.1 概述

为了缓解 RNN 梯度消失或者梯度爆炸的问题，Hochreiter 和 Schmidhuber 于 1997 年  
提出了长短期记忆网络（Long Short-Term Memory, LSTM）。  

### 4.2.2 基础结构

LSTM 通过引入特殊的记忆单元（Memory Cell，图中的 ），有效提升了模型对长序  
列依赖关系的建模能力。其沿时间步展开后的结构如下图所示：  
![第 54 页配图](./images/nlp_p54_img56.jpg)

其内部结构如下图所示，核心结构是三个“门”，分别是遗忘门、输入门和输出门。  
![第 54 页配图](./images/nlp_p54_img57.jpg)

各部分具体说明如下：  
- 记忆单元（Memory Cell）  
<!-- PDF 第 55 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

记忆单元负责在序列中长期保存关键信息。它相当于一条“信息通道”，在多个时间步  
之间直接传递信息（记忆单元是缓解梯度消失和梯度爆炸问题的核心），如下图中的  。  
![第 55 页公式](./images/nlp_p55_formula12.png)

![第 55 页配图](./images/nlp_p55_img58.jpg)

- 遗忘门（Forget Gate）  
遗忘门决定当前时间步要忘记多少过去的记忆。  
例如在上一节的输入法智能提示案例中，假如历史输入为：“小帅是一名程序员，他每  
天都加班；”，然后当前时间步的输入为“小美”，意味着当前的主语变为了“小美”，后  
续应该生成和“小美”相关的内容，所以此时记忆单元就应该忘记之前的主语信息“小帅”。  
遗忘门会根据上一个时间步的隐藏状态 和当前时间步的输入 ，生成一个 0 到 1 之  
![第 55 页公式](./images/nlp_p55_formula13.png)

![第 55 页配图](./images/nlp_p55_img59.jpg)

遗忘门的计算公式为：  
![第 55 页配图](./images/nlp_p55_img60.jpg)

图中的⊙符号为阿达玛乘积（Hadamard product），表示逐元素相乘。  
- 输入门（Input Gate）  
<!-- PDF 第 56 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

输入门控制要从当前时间步的输入向记忆单元存入多少新的信息。例如上述案例中，当  
前时间步的输入为“小美”，所以此时记忆单元就应该存入新的主语信息“小美”。  
当前时间步的信息由当前输入 和上一个隐藏状态 计算而成，同时输入门也由当前  
![第 56 页公式](./images/nlp_p56_formula14.png)

![第 56 页配图](./images/nlp_p56_img61.jpg)

当前时间步的信息计算公式为：  
![第 56 页配图](./images/nlp_p56_img62.jpg)

输入门的计算公式为：  
![第 56 页配图](./images/nlp_p56_img63.jpg)

综上所述可以得到记忆单元更新的完整公式为：  
![第 56 页配图](./images/nlp_p56_img64.jpg)

- 输出门（Output Gate）  
输出门控制从记忆单元中读取多少信息作为当前时间步的隐藏状态进行输出。例如上述  
输入法智能提示案例中，记忆单元中存入新主语信息“小美”之后，当前时间步就应该从记  
忆单元中提取该主语信息，生成与“小美”相关的内容。  
输出门同样由当前时间步的输入 和上一个时间步 的隐藏状态计算而成，如下图所  
![第 56 页公式](./images/nlp_p56_formula15.png)

<!-- PDF 第 57 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 57 页配图](./images/nlp_p57_img65.jpg)

输出门的计算公式为：  
![第 57 页配图](./images/nlp_p57_img66.jpg)

当前时间步输出的隐藏状态计算公式为：  
![第 57 页配图](./images/nlp_p57_img67.jpg)

LSTM 的完整结构如下图所示  
![第 57 页配图](./images/nlp_p57_img68.jpg)

思考题：LSTM 为何能缓解梯度消失和梯度爆炸？  
LSTM 的计算图如下：  
<!-- PDF 第 58 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 58 页配图](./images/nlp_p58_img69.jpg)

高清大图：  
![第 58 页配图](./images/nlp_p58_img70.jpg)

LSTM计算图.svg  
LSTM 通过引入记忆单元（Memory Cell），在时间步之间提供了一条稳定的梯度传播  
路径。  
记忆单元的更新公式为  
![第 58 页公式](./images/nlp_p58_formula16.png)

的取值小于 1，但通常较接近于 1。这是因为 由遗忘门生成，在一般任务中，遗忘门倾向  
于“记得多、忘得少”，因此 的值通常较大。  
由于乘积中的每一项 较接近 1，整体衰减速度远小于传统 RNN 中隐藏状态链式传播  
时的指数衰减。这使得早期时间步的输入，能够通过记忆单元路径稳定地影响到最终的总梯  
度，从而有效参与参数的更新，保证了模型对长序列依赖的学习能力。  

### 4.2.3 多层结构

与 RNN 类似，LSTM 也可以通过堆叠多个层来构建更深的网络，以增强模型对序列特  
征的建模能力。  
在多层 LSTM 中，每一层 LSTM 的输出隐藏状态，会作为下一层 LSTM 的输入，同  
时每一层都维护独立的记忆单元。通过层层传递和提取信息，多层结构能够捕捉更复杂、更  
抽象的时序特征。  
具体结构如下图所示  
<!-- PDF 第 59 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 59 页配图](./images/nlp_p59_img71.jpg)

### 4.2.4 双向结构

对于 LSTM，同样可以通过双向机制，利用序列中的过去信息和未来信息，进一步提  
升模型的建模能力。  
在双向 LSTM 中，使用两套独立的 LSTM 网络：  
正向 LSTM 按时间顺序处理输入序列；  
反向 LSTM 按逆时间顺序处理输入序列。  
每个时间步同时得到两个隐藏状态，通常将它们进行拼接，形成最终的输出，具体结构  
如下图所示：  
![第 59 页配图](./images/nlp_p59_img72.jpg)

### 4.2.5 多层+双向结构

<!-- PDF 第 60 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

对于 LSTM 而言，多层结构和双向结构也可组合使用，每层都是一个双向 LSTM，如  
下图所示  
![第 60 页配图](./images/nlp_p60_img73.jpg)

### 4.2.6 API 使用

torch.nn.LSTM 是 PyTorch 中实现长短期记忆网络（Long Short-Term Memory, LSTM）  
的模块。它用于对序列数据建模，在自然语言处理（NLP）、时间序列预测等任务中广泛使  
用。该模块支持单层或多层 LSTM，可选择是否使用双向结构（bidirectional）。  
torch.nn.LSTM 与 torch.nn.RNN 的 API 十分相似，主要区别在于相较于 RNN，多了一  
个记忆单元需要处理。  

#### 4.2.6.1 参数说明

构造 RNN 层所需的参数如下：  
```python
torch.nn.LSTM(input_size, hidden_size, num_layers=1, bias=True,
batch_first=False, dropout=0.0, bidirectional=False, proj_size=0,
device=None, dtype=None)
```

各参数含义如下  
<!-- PDF 第 61 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

| 参数名 | 类型 | 说明 |
| --- | --- | --- |
| input_size | int | 每个时间步输入特征的维度（词向量维度） |
| hidden_size | int | 隐藏状态的维度 |
| num_layers | int | RNN 层数，默认为 1 |
| nonlinearity | str | 激活函数，'tanh'（默认）或 'relu' |
| bias | bool | 是否使用偏置项，默认 True |
| batch_first | bool | 输入张量是否是 (batch,seq,feature)，默认 False 表示 (seq,<br>batch,feature) |
| dropout | float | 除最后一层外，其余层之间的 dropout 概率 |
| bidirectional | bool | 是否为双向 RNN，默认 False |
| proj_size | int | 隐藏状态的投影输出维度；若为 0，则不使用 projection。<br>（详见官方文档） |
| device | torch.device or<br>str | 模块的初始化设备，如 'cuda','cpu' |
| dtype | torch.dtype | 模块初始化时的默认数据类型，如 torch.float32,torch.float64 |

#### 4.2.6.2 输入输出

示例代码如下  
```python
lstm = torch.nn.LSTM()
output, (h_n, c_n) = lstm(input, (h_0, c_0))
```

输入输出内容如下  
| 输<br>入 | input | 输入序列，形状为(seq_len,batch_size,input_size)，如果 batch_first=True，则<br>为 (batch_size,seq_len,input_size) |
| --- | --- | --- |
|  | h_0 | 可选，初始隐藏状态，形状为 (num_layers × num_directions, batch_size,<br>hidden_size) |
|  | c_0 | 可选，初始细胞状态，形状为 (num_layers × num_directions, batch_size,<br>hidden_size) |
| 输<br>出 | output | LSTM 层的输出，包含最后一层每个时间步的隐藏状态，形状为 (seq_len,<br>batch_size, num_directions ×hidden_size )，如果如果 batch_first=True，则为<br>(batch_size,seq_len,num_directions×hidden_size) |
|  | h_n | 最后一个时间步的隐藏状态，包含每一层的每个方向，形状为 (num_layers×<br>num_directions,batch_size,hidden_size) |
|  | c_n | 最后一个时间步的细胞状态，包含每一层的每个方向，形状为 (num_layers×<br>num_directions,batch_size,hidden_size) |

输入输出形状如下  
- 单层单向  
<!-- PDF 第 62 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 62 页配图](./images/nlp_p62_img74.jpg)

- 多层单向  
![第 62 页配图](./images/nlp_p62_img75.jpg)

- 单层双向  
<!-- PDF 第 63 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 63 页配图](./images/nlp_p63_img76.jpg)

- 多层双向  
![第 63 页配图](./images/nlp_p63_img77.jpg)

### 4.2.7 案例实操（AI 智评 V1.0）

#### 4.2.7.1 需求说明

本案例的目标是基于 LSTM 构建一个文本情感分类模型，对评论内容进行二分类判断  
（正面或负面）。  

#### 4.2.7.2 需求分析

1）数据集处理  
本案例的目标对用户评论文本进行性感分类，因此需使用带有情感标签（正面/负面）  
的评论数据集。  
数据集来源为 ChineseNLPCorpus，格式 CSV，具体结构如下  
<!-- PDF 第 64 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

| cat | label | review |
| --- | --- | --- |
| 书籍 | 1 | 感谢于歌先生为大家带来这么精彩的一本好书！ |
| 书籍 | 0 | 这本书纸质不怎样，内容也不怎样。 |
| 水果 | 1 | 苹果酸甜可口，大小适中，好吃。 |
| 水果 | 0 | 不是很大，比较甜，不会回购，感觉加运费后不划算。 |

本案例只需选取数据集中的 review 和 label 字段，构造输入-输出对即可。  
2）模型结构设计  
模型整体由以下三个主要部分组成：  
![第 64 页配图](./images/nlp_p64_img78.jpg)

- 嵌入层（Embedding）  
将输入的词或字索引映射为稠密向量表示，便于后续神经网络处理。  
- 长短期记忆网络（LSTM）  
用于建模输入序列的上下文信息，输出最后一个时间步的隐藏状态作为上下文表示。  
- 输出层（Linear）  
将 LSTM 的隐藏状态输出映射为一个标量，表示该评论为正面情感的倾向得分（经  
sigmod 函数后，大于 0.5 判定为正面情感，小于等于 0.5 判定为负面情感）。  
3）训练方案  
- 损失函数：  
使用 BCEWithLogitsLoss，结合了 sigmoid 激活和二分类交叉熵计算，数值稳定且适合  
二分类任务。  
- 优化器：  
使用 Adam 优化器进行参数更新，提升训练效率。  
4）评估方案  
模型训练完毕后，使用测试集统计正确率。  

#### 4.2.7.3 需求实现

1）项目结构  
项目结构如下  
<!-- PDF 第 65 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 65 页配图](./images/nlp_p65_img79.jpg)

2）完整代码  
完整代码如下  
（1）数据预处理  
```python
# process.py
import pandas as pd
from sklearn.model_selection import train_test_split
from tokenizer import JiebaTokenizer
import config
def process():
    """
    数据预处理主函数。
    """
    print("开始处理数据")
    # 1. 读取原始数据文件
    df = pd.read_csv(
        config.RAW_DATA_DIR / 'online_shopping_10_cats.csv',
        usecols=['review', 'label'],
        encoding='utf-8'
    )
```

<!-- PDF 第 66 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    # 2. 数据清洗：去除空值和空字符串
    df = df.dropna()
    df = df[df['review'].str.strip().ne('')]
    # 3. 划分训练集和测试集
    train_df, test_df = train_test_split(df, test_size=0.2,
random_state=42)
    # 4. 构建词表并保存
    JiebaTokenizer.build_vocab(
        train_df['review'].tolist(),
        config.PROCESSED_DATA_DIR / 'vocab.txt'
    )
    # 5. 加载词表
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
    # 6. 编码训练集并保存
    train_df['review'] = train_df['review'].apply(
        lambda x: tokenizer.encode(x, seq_len=config.SEQ_LEN)
    )
    train_df.to_json(
        config.PROCESSED_DATA_DIR / 'indexed_train.jsonl',
        orient='records',
        lines=True
    )
    # 7. 编码测试集并保存
    test_df['review'] = test_df['review'].apply(
        lambda x: tokenizer.encode(x, seq_len=config.SEQ_LEN)
    )
    test_df.to_json(
        config.PROCESSED_DATA_DIR / 'indexed_test.jsonl',
        orient='records',
        lines=True
    )
    print("数据处理完成")
if __name__ == '__main__':
    process()
```

<!-- PDF 第 67 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

（2）自定义分词器  
```xml
# tokenizer.py
import jieba
from tqdm import tqdm
jieba.setLogLevel(jieba.logging.WARNING)
class JiebaTokenizer:
    """
    基于 jieba 的分词器，用于分词、编码和词表管理。
    """
    unk_token = '<unk>'
    pad_token = '<pad>'
    @staticmethod
    def tokenize(sentence):
        """
        对句子进行分词。
        :param sentence: 输入句子。
        :return: 分词后的 token 列表。
        """
        return jieba.lcut(sentence)
    @classmethod
    def build_vocab(cls, sentences, vocab_file):
        """
        构建词表并保存到文件。
        :param sentences: 句子列表。
        :param vocab_file: 保存词表的文件路径。
        """
        unique_words = set()
        for sentence in tqdm(sentences, desc='分词'):
            # 收集所有唯一词
            for word in cls.tokenize(sentence):
            unique_words.add(word)
        # 将 pad 和 unk 放在词表开头
        vocab_list = [cls.pad_token, cls.unk_token] + list(unique_words)
```

<!-- PDF 第 68 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        # 保存词表到文件
        with open(vocab_file, 'w', encoding='utf-8') as f:
            for word in vocab_list:
            f.write(word + '\n')
    @classmethod
    def from_vocab(cls, vocab_file):
        """
        从文件加载词表。
        :param vocab_file: 词表文件路径。
        :return: JiebaTokenizer 实例。
        """
        with open(vocab_file, 'r', encoding='utf-8') as f:
            vocab_list = [line.strip() for line in f.readlines()]
        return cls(vocab_list)
    def __init__(self, vocab_list):
        """
        初始化 tokenizer。
        :param vocab_list: 词表列表。
        """
        self.vocab_list = vocab_list
        self.vocab_size = len(vocab_list)
        self.word2index = {word: index for index, word in
enumerate(vocab_list)}
        self.index2word = {index: word for index, word in
enumerate(vocab_list)}
        self.unk_token_index = self.word2index[self.unk_token]
        self.pad_token_index = self.word2index[self.pad_token]
    def encode(self, sentence, seq_len):
        """
        将句子编码为索引列表。
        :param sentence: 输入句子。
        :param seq_len: 序列长度。
        :return: 索引列表。
        """
        tokens = self.tokenize(sentence)
        indexes = [self.word2index.get(token, self.unk_token_index) for
token in tokens]
```

<!-- PDF 第 69 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```
        # 填充或截断
        if len(indexes) >= seq_len:
            return indexes[:seq_len]
        else:
            return indexes + [self.pad_token_index] * (seq_len -
len(indexes))
```

（3）自定义数据集  
```python
# dataset.py
import torch
from torch.utils.data import Dataset, DataLoader
import pandas as pd
import config
class ReviewAnalyzeDataset(Dataset):
    """
    评论情感分析数据集。
    """
    def __init__(self, file_path):
        """
        初始化数据集。
        :param file_path: 数据文件路径（JSONL 格式）。
        """
        # 加载 JSONL 数据到内存
        self.data = pd.read_json(file_path,
lines=True).to_dict(orient='records')
    def __len__(self):
        """
        获取数据集样本数。
        :return: 样本数量。
        """
        return len(self.data)
    def __getitem__(self, index):
        """
```

<!-- PDF 第 70 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        获取指定索引的样本。
        :param index: 样本索引。
        :return: (input_tensor, target_tensor)
        """
        # 构建输入和目标张量
        input_tensor = torch.tensor(self.data[index]['review'],
dtype=torch.long)
        target_tensor = torch.tensor(self.data[index]['label'],
dtype=torch.float)
        return input_tensor, target_tensor
def get_dataloader(train=True):
    """
    创建数据加载器。
    :param train: 是否加载训练集（True）或测试集（False）。
    :return: DataLoader 实例。
    """
    file_name = 'indexed_train.jsonl' if train else 'indexed_test.jsonl'
    # 创建数据集实例
    dataset = ReviewAnalyzeDataset(config.PROCESSED_DATA_DIR / file_name)
    # 返回 DataLoader
    return DataLoader(dataset, batch_size=config.BATCH_SIZE,
shuffle=True)
if __name__ == '__main__':
    # 简单测试数据加载器
    dataloader = get_dataloader()
    for input_tensor, target_tensor in dataloader:
        print(input_tensor.shape, target_tensor.shape)
        break
```

（4）模型定义  
```python
# model.py
import torch
from torch import nn
```

<!-- PDF 第 71 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
import config
from torchinfo import summary
class ReviewAnalyzeModel(nn.Module):
    """
    评论情感分析模型，基于 LSTM。
    """
    def __init__(self, vocab_size, padding_idx):
        """
        初始化模型。
        :param vocab_size: 词表大小。
        :param padding_idx: padding token 的索引。
        """
        super().__init__()
        # 嵌入层：将索引映射为词向量
        self.embedding = nn.Embedding(
            num_embeddings=vocab_size,
            embedding_dim=config.EMBEDDING_DIM,
            padding_idx=padding_idx
        )
        # LSTM 层：提取序列特征
        self.lstm = nn.LSTM(
            input_size=config.EMBEDDING_DIM,
            hidden_size=config.HIDDEN_DIM,
            batch_first=True
        )
        # 线性层：映射到单输出，用于二分类
        self.linear = nn.Linear(in_features=config.HIDDEN_DIM,
out_features=1)
    def forward(self, x):
        """
        前向传播。
        :param x: 输入张量，形状 (batch_size, seq_len)。
        :return: 模型输出张量，形状 (batch_size,)。
        """
        # 嵌入层处理
        embed = self.embedding(x) # (batch_size, seq_len, embedding_dim)
        # LSTM 处理序列
```

<!-- PDF 第 72 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        output, _ = self.lstm(embed) # (batch_size, seq_len, hidden_dim)
        # 取最后时间步隐藏状态用于分类
        result = self.linear(output[:, -1, :]).squeeze(dim=1) #
(batch_size,)
        return result
if __name__ == '__main__':
    model = ReviewAnalyzeModel(vocab_size=1000, padding_idx=0)
    # 创建 dummy 输入张量用于结构展示
    dummy_input = torch.randint(
        low=0,
        high=1000,
        size=(config.BATCH_SIZE, config.SEQ_LEN),
        dtype=torch.long
    )
    # 打印模型结构信息
    summary(model, input_data=dummy_input)
```

（5）模型训练  
```python
# train.py
import time
import torch
from torch.utils.tensorboard import SummaryWriter
from tqdm import tqdm
from dataset import get_dataloader
from tokenizer import JiebaTokenizer
import config
from model import ReviewAnalyzeModel
def train_one_epoch(model, dataloader, loss_function, optimizer, device):
    """
    训练一个 epoch。
    :param model: 模型。
```

<!-- PDF 第 73 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    :param dataloader: 数据加载器。
    :param loss_function: 损失函数。
    :param optimizer: 优化器。
    :param device: 设备。
    :return: 平均损失。
    """
    total_loss = 0
    model.train()
    for inputs, targets in tqdm(dataloader, desc='训练'):
        # 移动数据到设备
        inputs, targets = inputs.to(device), targets.to(device)
        optimizer.zero_grad()
        # 前向传播
        outputs = model(inputs)
        # 计算损失
        loss = loss_function(outputs, targets)
        # 反向传播
        loss.backward()
        # 参数更新
        optimizer.step()
        total_loss += loss.item()
    return total_loss / len(dataloader)
def train():
    """
    模型训练主函数。
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    dataloader = get_dataloader()
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
    model = ReviewAnalyzeModel(
```

<!-- PDF 第 74 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        vocab_size=tokenizer.vocab_size,
        padding_idx=tokenizer.pad_token_index
    ).to(device)
    loss_function = torch.nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(),
lr=config.LEARNING_RATE)
    writer = SummaryWriter(log_dir=config.LOG_DIR /
time.strftime('%Y-%m-%d_%H-%M-%S'))
    best_loss = float('inf')
    for epoch in range(1, config.EPOCHS + 1):
        print(f'========== Epoch: {epoch} ==========')
        avg_loss = train_one_epoch(model, dataloader, loss_function,
optimizer, device)
        print(f'Loss: {avg_loss:.4f}')
        writer.add_scalar('Loss/Train', avg_loss, epoch)
        if avg_loss < best_loss:
            best_loss = avg_loss
            torch.save(model.state_dict(), config.MODELS_DIR / 'model.pt')
            print('模型保存成功')
if __name__ == '__main__':
    train()
```

（6）模型预测  
```python
# predict.py
import torch
import config
from tokenizer import JiebaTokenizer
from model import ReviewAnalyzeModel
def predict_batch(input_tensor, model):
```

<!-- PDF 第 75 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    """
    对一个 batch 的输入进行预测。
    :param input_tensor: 输入张量，形状 (batch_size, seq_len)。
    :param model: 模型。
    :return: 概率列表。
    """
    model.eval()
    with torch.no_grad():
        # 前向传播获取 logits
        output = model(input_tensor)
        # 使用 sigmoid 将 logits 转换为概率
        probs = torch.sigmoid(output)
    return probs.tolist()
def predict(user_input, model, tokenizer, device):
    """
    对单条用户输入进行预测。
    :param user_input: 用户输入文本。
    :param model: 模型。
    :param tokenizer: 分词器。
    :param device: 设备。
    :return: 概率值。
    """
    # 编码并填充输入文本
    input_ids = tokenizer.encode(user_input, config.SEQ_LEN)
    # 转换为张量并移动到设备
    input_tensor = torch.tensor([input_ids], dtype=torch.long).to(device)
    # 获取预测概率
    probs = predict_batch(input_tensor, model)
    prob = probs[0]
    return prob
def run_predict():
    """
    启动预测交互程序。
```

<!-- PDF 第 76 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    # 加载 tokenizer
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
    # 创建并加载模型
    model = ReviewAnalyzeModel(
        vocab_size=tokenizer.vocab_size,
        padding_idx=tokenizer.pad_token_index
    ).to(device)
    model.load_state_dict(torch.load(config.MODELS_DIR / 'model.pt'))
    print('请输入要预测的评论：（输入 q 或 quit 退出）')
    while True:
        user_input = input('> ')
        if user_input in ['q', 'quit']:
            print('退出程序')
            break
        if not user_input:
            print('输入为空，请重新输入')
            continue
        # 预测结果
        prob = predict(user_input, model, tokenizer, device)
        if prob > 0.5:
            print(f'正面评价（置信度：{prob:.2f}）')
        else:
            print(f'负面评价（置信度：{1 - prob:.2f}）')
if __name__ == '__main__':
    run_predict()
```

（7）模型评估  
```python
# evaluate.py
import torch
from tokenizer import JiebaTokenizer
import config
```

<!-- PDF 第 77 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
from model import ReviewAnalyzeModel
from dataset import get_dataloader
from predict import predict_batch
def evaluate(model, dataloader, device):
    """
    模型评估。
    :param model: 模型。
    :param dataloader: 数据加载器。
    :param device: 设备。
    :return: 准确率。
    """
    total_count = 0
    correct_count = 0
    model.eval()
    for inputs, targets in dataloader:
        # 数据转移到设备
        inputs = inputs.to(device)
        targets = targets.tolist()
        # 获取预测概率
        probs = predict_batch(inputs, model)
        # 统计准确率
        for prob, target in zip(probs, targets):
            pred_label = 1 if prob > 0.5 else 0
            if pred_label == target:
            correct_count += 1
            total_count += 1
    return correct_count / total_count
def run_evaluate():
    """
    运行评估流程。
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
```

<!-- PDF 第 78 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    model = ReviewAnalyzeModel(
        vocab_size=tokenizer.vocab_size,
        padding_idx=tokenizer.pad_token_index
    ).to(device)
    model.load_state_dict(torch.load(config.MODELS_DIR / 'model.pt'))
    dataloader = get_dataloader(train=False)
    acc = evaluate(model, dataloader, device)
    print("========== 评估结果 ==========")
    print(f"准确率：{acc:.4f}")
    print("=============================")
if __name__ == '__main__':
    run_evaluate()
```

（8）配置文件  
```python
# config.py
# 项目根目录
from pathlib import Path
# 项目根目录
ROOT_DIR = Path(__file__).parent.parent
# 数据路径
RAW_DATA_DIR = ROOT_DIR / 'data' / 'raw'
PROCESSED_DATA_DIR = ROOT_DIR / 'data' / 'processed'
# 模型与日志路径
MODELS_DIR = ROOT_DIR / 'models'
LOG_DIR = ROOT_DIR / 'logs'
# 训练参数
SEQ_LEN = 128 # 输入序列长度
BATCH_SIZE = 64 # 批大小
EMBEDDING_DIM = 64 # 嵌入层维度
HIDDEN_DIM = 128 # LSTM 隐藏层维度
LEARNING_RATE = 1e-3 # 学习率
EPOCHS = 30 # 总训练轮数
```

<!-- PDF 第 79 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

### 4.2.8 存在问题

尽管 LSTM 相较传统 RNN 解决了长期依赖问题，性能大幅提升，但在实际应用中，  
仍存在一些明显的局限性和问题，主要包括：  
- 难以并行计算  
LSTM 的时间步之间具有强依赖性（后一个时间步的输入依赖前一个时间步的输出），  
导致无法进行大规模并行加速，训练和推理速度受限。  
- 参数量大，计算开销高  
每个 LSTM 单元内部包含多个门控机制（输入门、遗忘门、输出门），每个门都需要  
独立计算，导致参数数量和计算量远大于普通 RNN。  
在资源受限的场景下（如移动端、嵌入式设备），部署 LSTM 会面临挑战。  
- 长期依赖建模仍然有限  
虽然 LSTM 延缓了梯度消失问题，但并不能完全消除。当序列极长时，模型依然难以  
有效捕捉非常远距离的依赖关系。  

## 4.3 GRU

### 4.3.1 概述

Gated Recurrent Unit（GRU）是为了进一步简化 LSTM 结构、降低计算成本而提出的  
一种变体。GRU 保留了门控机制的核心思想，但相比 LSTM，结构更为简洁，参数更少，  
训练效率更高。  
在许多实际任务中，GRU 能在保持类似性能的同时，显著减少训练时间。  

### 4.3.2 基础结构

与 LSTM 相比，GRU 做出了以下改进：  
- 取消了 LSTM 中独立的记忆单元，只保留隐藏状态。  
- 通过两个门控结构控制信息流动：更新门（Update Gate）和 重置门（Reset Gate）。  
具体结构如下图所示：  
<!-- PDF 第 80 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 80 页配图](./images/nlp_p80_img80.jpg)

各部分说明如下：  
- 重置门（Reset Gate）  
重置门由上一个时间步的隐藏状态和当前时间步的输入计算得到：  
![第 80 页配图](./images/nlp_p80_img81.jpg)

计算公式如下：  
![第 80 页配图](./images/nlp_p80_img82.jpg)

重置门会在计算当前时间步信息（候选隐藏状态）时，作用在上一个时间步的隐藏状态，  
用于控制遗忘多少旧信息，如下图所示：  
![第 80 页配图](./images/nlp_p80_img83.jpg)

当前时间步的信息（候选隐藏状态）的计算公式为：  
![第 80 页配图](./images/nlp_p80_img84.jpg)

- 更新门（Update Gate）  
<!-- PDF 第 81 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

更新门也由上一时间步的隐藏状态和当前时间步的输入计算得到，如下图所示  
![第 81 页配图](./images/nlp_p81_img85.jpg)

计算公式为  
![第 81 页配图](./images/nlp_p81_img86.jpg)

更新门会在计算当前时间步最终的隐藏状态 时，分别作用在上一时刻的隐藏状态  
![第 81 页公式](./images/nlp_p81_formula17.png)

![第 81 页配图](./images/nlp_p81_img87.jpg)

最终隐藏状态的计算公式为：  
![第 81 页配图](./images/nlp_p81_img88.jpg)

完整结构如下下图所示  
<!-- PDF 第 82 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 82 页配图](./images/nlp_p82_img89.jpg)

### 4.3.3 多层结构

GRU 同样支持多层结构  
![第 82 页配图](./images/nlp_p82_img90.jpg)

### 4.3.4 双向结构

GRU 同样支持双向结构  
<!-- PDF 第 83 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 83 页配图](./images/nlp_p83_img91.jpg)

### 4.3.5 多层+双向结构

GRU 同样支持多层结构和双向结构  
![第 83 页配图](./images/nlp_p83_img92.jpg)

### 4.3.6 API 使用

torch.nn.GRU 是 PyTorch 中实现门控循环单元（Gated Recurrent Unit, GRU）的模块。  
它用于对序列数据建模，在自然语言处理（NLP）、时间序列预测等任务中广泛使用。该模  
块支持单层或多层 GRU，可选择是否使用双向结构（bidirectional）。  
<!-- PDF 第 84 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

torch.nn.GRU 与 torch.nn.RNN 的 API 几乎完全相同。  

#### 4.3.6.1 参数说明

构造 GRU 层所需的参数如下：  
```python
torch.nn.GRU(input_size, hidden_size, num_layers=1, bias=True,
batch_first=False, dropout=0.0, bidirectional=False, device=None,
dtype=None)
```

各参数含义如下  
| 参数名 | 类型 | 说明 |
| --- | --- | --- |
| input_size | int | 每个时间步输入特征的维度（词向量维度） |
| hidden_size | int | 隐藏状态的维度 |
| num_layers | int | RNN 层数，默认为 1 |
| bias | bool | 是否使用偏置项，默认 True |
| batch_first | bool | 输入张量是否是 (batch, seq, feature)，默认 False 表示<br>(seq,batch,feature) |
| dropout | float | 除最后一层外，其余层之间的 dropout 概率 |
| bidirectional | bool | 是否为双向 RNN，默认 False |
| device | torch.device or<br>str | 模块的初始化设备，如 'cuda','cpu' |
| dtype | torch.dtype | 模块初始化时的默认数据类型，如torch.float32 |

#### 4.3.6.2 输入输出

示例代码如下  
```python
gru= torch.nn.GRU()
output, h_n = gru(input, h_0)
```

输入输出内容如下  
| 输<br>入 | input | 输入序列，形状为(seq_len,batch_size,input_size)，如果 batch_first=True，则<br>为 (batch_size,seq_len,input_size) |
| --- | --- | --- |
|  | h_0 | 可选，初始隐藏状态，形状为 (num_layers × num_directions, batch_size,<br>hidden_size) |
| 输<br>出 | output | RNN 层的输出，包含最后一层每个时间步的隐藏状态，形状为 (seq_len,<br>batch_size,num_directions ×hidden_size )，如果如果 batch_first=True，则为<br>(batch_size,seq_len,num_directions×hidden_size) |
|  | h_n | 最后一个时间步的隐藏状态，包含每一层的每个方向，形状为 (num_layers×<br>num_directions,batch_size,hidden_size) |

<!-- PDF 第 85 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

输入输出形状如下  
- 单层单向  
![第 85 页配图](./images/nlp_p85_img93.jpg)

- 多层单向  
![第 85 页配图](./images/nlp_p85_img94.jpg)

- 单层双向  
<!-- PDF 第 86 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 86 页配图](./images/nlp_p86_img95.jpg)

- 多层双向  
![第 86 页配图](./images/nlp_p86_img96.jpg)

### 4.3.7 案例实操（AI 智评 V2.0）

将上一节使用 LSTM 实现的评论情感分析模型改为使用 GRU，并对比两者的效果，另  
外也改用 RNN 实现，对比其效果。  
1）项目结构  
项目结构如下：  
<!-- PDF 第 87 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

![第 87 页配图](./images/nlp_p87_img97.jpg)

2）完整代码  
（1）数据预处理  
```python
# process.py
import pandas as pd
from sklearn.model_selection import train_test_split
from tokenizer import JiebaTokenizer
import config
def process():
    print("开始处理数据")
    # 1.读取数据
    df = pd.read_csv(config.RAW_DATA_DIR / 'online_shopping_10_cats.csv',
usecols=['review', 'label'], encoding='utf-8')
    # 2.过滤数据
    df = df.dropna()
    df = df[df['review'].str.strip().ne('')]
    # 3.划分数据集
    train_df, test_df = train_test_split(df, test_size=0.2,
random_state=42)
    # 4.构建词表
```

<!-- PDF 第 88 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
    JiebaTokenizer.build_vocab(train_df['review'].tolist(),
config.PROCESSED_DATA_DIR / 'vocab.txt')
    # 5.构建 Tokenizer 对象
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
    # 6.构建训练集并保存
    train_df['review'] = train_df['review'].apply(lambda x:
tokenizer.encode(x, seq_len=config.SEQ_LEN))
    train_df.to_json(config.PROCESSED_DATA_DIR / 'indexed_train.jsonl',
orient='records', lines=True)
    # 7.构建测试集并保存
    test_df['review'] = test_df['review'].apply(lambda x:
tokenizer.encode(x, seq_len=config.SEQ_LEN))
    test_df.to_json(config.PROCESSED_DATA_DIR / 'indexed_test.jsonl',
orient='records', lines=True)
    print("数据处理完成")
if __name__ == '__main__':
    process()
```

（2）自定义分词器  
```xml
# tokenizer.py
import jieba
from tqdm import tqdm
jieba.setLogLevel(jieba.logging.WARNING)
class JiebaTokenizer:
    unk_token = '<unk>'
    pad_token = '<pad>'
    @staticmethod
    def tokenize(sentence):
        """
        分词
        :param sentence: 句子
```

<!-- PDF 第 89 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        :return: token 列表
        """
        return jieba.lcut(sentence)
    @classmethod
    def build_vocab(cls, sentences, vocab_file):
        """
        构建并保存词表
        :param sentences: 句子列表
        :param vocab_file: 词表文件路径
        """
        # 1.获取词表
        unique_words = set()
        for sentence in tqdm(sentences, desc='分词'):
            for word in cls.tokenize(sentence):
            unique_words.add(word)
        vocab_list = [cls.pad_token, cls.unk_token] + list(unique_words)
        # 2.保存词表
        with open(vocab_file, 'w', encoding='utf-8') as f:
            for word in vocab_list:
            f.write(word + '\n')
    def __init__(self, vocab_list):
        """
        初始化 tokenizer
        :param vocab_list: 词表列表
        """
        self.vocab_list = vocab_list # 此表列表(实例属性)
        self.vocab_size = len(vocab_list) # 词表大小(实例属性)
        self.word2index = {word: index for index, word in
enumerate(vocab_list)} # 词到索引(实例属性)
        self.index2word = {index: word for index, word in
enumerate(vocab_list)} # 索引到词(实例属性)
        self.unk_token_index = self.word2index[self.unk_token] # 未知词索引(实例属性)
        self.pad_token_index = self.word2index[self.pad_token]
    @classmethod
    def from_vocab(cls, vocab_file):
```

<!-- PDF 第 90 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        """
        加载词表并创建 Tokenizer 对象
        :param vocab_file: 词表文件
        :return: tokenizer 对象
        """
        with open(vocab_file, 'r', encoding='utf-8') as f:
            vocab_list = [line[:-1] for line in f.readlines()]
        return cls(vocab_list)
    def encode(self, sentence, seq_len):
        """
        编码
        :param sentence: 句子
        :param seq_len: 长度
        :return: 索引列表
        """
        tokens = self.tokenize(sentence)
        indexes = [self.word2index.get(token, self.unk_token_index) for
token in tokens]
        if len(indexes) >= seq_len:
            return indexes[:seq_len]
        else:
            return indexes + [self.pad_token_index] * (seq_len -
len(indexes))
```

（3）自定义数据集  
```python
# dataset.py
import torch
from torch.utils.data import Dataset, DataLoader
import pandas as pd
import config
class ReviewAnalyzeDataset(Dataset):
    """
    评论情感分析数据集。
    """
    def __init__(self, file_path):
        """
        初始化数据集。
```

<!-- PDF 第 91 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        :param file_path: 数据文件路径（jsonl 格式）
        """
        self.data = pd.read_json(file_path,
lines=True).to_dict(orient='records')
    def __len__(self):
        """
        返回数据集大小。
        :return: 数据集长度
        """
        return len(self.data)
    def __getitem__(self, index):
        """
        获取单条样本。
        :param index: 索引
        :return: (input_tensor, target_tensor)
        """
        input_tensor = torch.tensor(self.data[index]['review'],
dtype=torch.long)
        target_tensor = torch.tensor(self.data[index]['label'],
dtype=torch.float)
        return input_tensor, target_tensor
def get_dataloader(train: bool = True):
    """
    获取数据加载器。
    :param train: 是否加载训练集
    :return: DataLoader
    """
    file_name = 'indexed_train.jsonl' if train else 'indexed_test.jsonl'
    dataset = ReviewAnalyzeDataset(config.PROCESSED_DATA_DIR / file_name)
    return DataLoader(dataset, batch_size=config.BATCH_SIZE,
shuffle=True)
if __name__ == '__main__':
    dataloader = get_dataloader()
    for input_tensor, target_tensor in dataloader:
        print(f"输入形状: {input_tensor.shape}, 标签形状:
{target_tensor.shape}")
        break
```

<!-- PDF 第 92 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

（4）模型定义  
```python
# model.py
import torch
from torch import nn
import config
from torchinfo import summary
class ReviewAnalyzeModel(nn.Module):
    """
    评论情感分析模型：Embedding -> GRU -> Linear
    """
    def __init__(self, vocab_size, padding_idx):
        """
        初始化模型。
        :param vocab_size: 词表大小
        :param padding_idx: padding token 的索引
        """
        super().__init__()
        self.embedding = nn.Embedding(
            num_embeddings=vocab_size,
            embedding_dim=config.EMBEDDING_DIM,
            padding_idx=padding_idx
        )
        self.gru = nn.GRU(
            input_size=config.EMBEDDING_DIM,
            hidden_size=config.HIDDEN_DIM,
            batch_first=True
        )
        self.linear = nn.Linear(
            in_features=config.HIDDEN_DIM,
            out_features=1
        )
    def forward(self, x):
        """
        前向传播。
        :param x: 输入索引张量，形状 (batch_size, seq_len)
        :return: 输出 logits，形状 (batch_size,)
        """
```

<!-- PDF 第 93 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        embed = self.embedding(x) # 嵌入层输出: (batch_size, seq_len,
embedding_dim)
        gru_output, _ = self.gru(embed) # GRU 输出: (batch_size, seq_len,hidden_dim)
        final_output = gru_output[:, -1, :] # 取最后时间步输出
        logits = self.linear(final_output).squeeze(dim=1) # 线性层 +
squeeze: (batch_size,)
        return logits
if __name__ == '__main__':
    model = ReviewAnalyzeModel(vocab_size=1000, padding_idx=0)
    dummy_input = torch.randint(low=0, high=1000, size=(config.BATCH_SIZE,
config.SEQ_LEN), dtype=torch.long)
    summary(model, input_data=dummy_input)
```

（5）模型训练  
```python
# train.py
import time
import torch
from torch.utils.tensorboard import SummaryWriter
from tqdm import tqdm
from dataset import get_dataloader
from tokenizer import JiebaTokenizer
from model import ReviewAnalyzeModel
import config
def train_one_epoch(model, dataloader, loss_function, optimizer, device):
    """
    单轮训练。
    :param model: 模型
    :param dataloader: 数据加载器
    :param loss_function: 损失函数
    :param optimizer: 优化器
    :param device: 设备
    :return: 平均损失
    """
    model.train()
    total_loss = 0
    for input_tensor, target_tensor in tqdm(dataloader, desc='训练'):
        input_tensor = input_tensor.to(device)
```

<!-- PDF 第 94 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
        target_tensor = target_tensor.to(device)
        optimizer.zero_grad()
        outputs = model(input_tensor)
        loss = loss_function(outputs, target_tensor)
        loss.backward()
        optimizer.step()
        total_loss += loss.item()
    return total_loss / len(dataloader)
def train():
    """
    模型训练主逻辑。
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    dataloader = get_dataloader(train=True)
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
    model = ReviewAnalyzeModel(vocab_size=tokenizer.vocab_size,
            padding_idx=tokenizer.pad_token_index).to(device)
    loss_function = torch.nn.BCEWithLogitsLoss()
    optimizer = torch.optim.Adam(model.parameters(),
lr=config.LEARNING_RATE)
    writer = SummaryWriter(log_dir=config.LOG_DIR /
time.strftime('%Y-%m-%d_%H-%M-%S'))
    best_loss = float('inf')
    for epoch in range(1, config.EPOCHS + 1):
        print(f'========== Epoch: {epoch} ==========')
        avg_loss = train_one_epoch(model, dataloader, loss_function,
optimizer, device)
        print(f'Loss: {avg_loss:.4f}')
        writer.add_scalar('Loss/Train', avg_loss, epoch)
        # 保存最佳模型
        if avg_loss < best_loss:
            best_loss = avg_loss
            torch.save(model.state_dict(), config.MODELS_DIR / 'model.pt')
```

<!-- PDF 第 95 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
            print('模型保存成功')
if __name__ == '__main__':
    train()
```

（6）模型预测  
```python
# predict.py
import torch
from tokenizer import JiebaTokenizer
from model import ReviewAnalyzeModel
import config
def predict_batch(input_tensor, model):
    """
    对一个批次输入进行预测。
    :param input_tensor: 输入张量 (batch_size, seq_len)
    :param model: 模型
    :return: 概率列表
    """
    model.eval()
    with torch.no_grad():
        logits = model(input_tensor)
    probs = torch.sigmoid(logits)
    return probs.tolist()
def predict(user_input: str, model, tokenizer, device):
    """
    对单条用户输入进行预测。
    :param user_input: 用户输入字符串
    :param model: 模型
    :param tokenizer: 分词器
    :param device: 设备
    :return: 概率值
    """
    input_indexes = tokenizer.encode(user_input, config.SEQ_LEN)
    input_tensor = torch.tensor([input_indexes],
dtype=torch.long).to(device)
    probs = predict_batch(input_tensor, model)
    return probs[0]
```

<!-- PDF 第 96 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
def run_predict():
    """
    预测交互主逻辑。
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
    model = ReviewAnalyzeModel(vocab_size=tokenizer.vocab_size,
            padding_idx=tokenizer.pad_token_index).to(device)
    model.load_state_dict(torch.load(config.MODELS_DIR / 'model.pt'))
    print('请输入要预测的评论：（输入 q 或 quit 退出）')
    while True:
        user_input = input('> ').strip()
        if user_input in ['q', 'quit']:
            print('退出程序')
            break
        if not user_input:
            print('输入为空，请重新输入')
            continue
        prob = predict(user_input, model, tokenizer, device)
        if prob > 0.5:
            print(f'正面评价（置信度：{prob:.2f}）')
        else:
            print(f'负面评价（置信度：{1 - prob:.2f}）')
if __name__ == '__main__':
    run_predict()
```

（7）模型评估  
```python
# evaluate.py
import torch
from tokenizer import JiebaTokenizer
from model import ReviewAnalyzeModel
from dataset import get_dataloader
from predict import predict_batch
import config
```

<!-- PDF 第 97 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  
> 更多 Java –大数据 –前端 –python 人工智能资料下载，可百度访问：尚硅谷官网  

```python
def evaluate(model, dataloader, device):
    """
    模型评估。
    :param model: 模型
    :param dataloader: 数据加载器
    :param device: 设备
    :return: 准确率
    """
    model.eval()
    total_count = 0
    correct_count = 0
    for input_tensor, target_tensor in dataloader:
        input_tensor = input_tensor.to(device)
        target_tensor = target_tensor.tolist()
        probs = predict_batch(input_tensor, model)
        for prob, target in zip(probs, target_tensor):
            pred_label = 1 if prob > 0.5 else 0
            if pred_label == target:
            correct_count += 1
            total_count += 1
    return correct_count / total_count
def run_evaluate():
    """
    评估主流程。
    """
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    tokenizer = JiebaTokenizer.from_vocab(config.PROCESSED_DATA_DIR /'vocab.txt')
    model = ReviewAnalyzeModel(vocab_size=tokenizer.vocab_size,
            padding_idx=tokenizer.pad_token_index).to(device)
    model.load_state_dict(torch.load(config.MODELS_DIR / 'model.pt'))
    dataloader = get_dataloader(train=False)
    acc = evaluate(model, dataloader, device)
    print("========== 评估结果 ==========")
```

<!-- PDF 第 98 页 -->

> 尚硅谷大模型技术之 NLP  
> ———————————————————————————  
> ——  

```python
    print(f"准确率：{acc:.4f}")
    print("=============================")
if __name__ == '__main__':
    run_evaluate()
```

（8）配置文件  
```python
# config.py
# 配置文件，定义项目路径和超参数
from pathlib import Path
# 项目根目录
ROOT_DIR = Path(__file__).parent.parent
# 数据路径
RAW_DATA_DIR = ROOT_DIR / 'data' / 'raw'
PROCESSED_DATA_DIR = ROOT_DIR / 'data' / 'processed'
# 模型与日志路径
MODELS_DIR = ROOT_DIR / 'models'
LOG_DIR = ROOT_DIR / 'logs'
# 超参数
SEQ_LEN = 128 # 序列长度
BATCH_SIZE = 64 # 批次大小
EMBEDDING_DIM = 64 # 嵌入维度
HIDDEN_DIM = 128 # GRU 隐藏层维度
LEARNING_RATE = 1e-3 # 学习率
EPOCHS = 30 # 训练轮数
```

### 4.3.8 存在问题

GRU 在简化结构、提高训练效率方面表现优秀，但在超长依赖建模、灵活性和并行计  
算方面仍存在天然限制。
