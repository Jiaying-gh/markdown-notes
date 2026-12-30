# 扩展语法

## 表格
### 创建表格
使用三个或更多连字符创建表头，使用竖线分隔列。

下表展示了渲染后的效果。

|树木 |生长周期|
|------|------------|
|橡树   |每年      |
|柠檬 |每半年 |

### 对齐列
要将列左对齐、右对齐或居中对齐，请在连字符的左侧、右侧或两侧添加冒号“:”。

|树木   |生长周期  |叶片大小|
|:-------|:------------:|--------:|
|橡树     |每年        |大    |
|柠檬   |每半年   |小    |

### 在表格中添加其他元素
你可以在表格中添加代码、链接和强调。

|树木   |生长周期  |链接|
|:-------|:------------:|--------:|
|橡树     |每年        |`This is an example code block`|
|柠檬   |每半年   |[柠檬树](https://uscitrusnursery.com/cdn/shop/articles/lemon-tree_1c2bd620-e725-4c4b-afec-d6cb651a6f4c.jpg?v=1765117676)|

!!!tip "提示"
    想通过图形界面快速创建表格，可以试试 [Markdown Tables Generator][]。

!!!note "说明"
    请至少用一个空行将表格与前面的内容隔开，否则表格无法渲染为表格。

## 围栏代码块
在代码块前后各放三个反引号。

```
{
    "name": "jiaying",
    "job": "technical writer",
    "email": "sisuzanel@163.com"
}
```
## 语法高亮
这样可以让围栏代码块中的元素以彩色渲染，实现高亮显示。

在开头的三个反引号后指定语言。

```json
{
    "name": "jiaying",
    "job": "technical writer",
    "email": "sisuzanel@163.com"
}
```

## 脚注
要添加脚注引用，请在一对方括号内加上脱字符和标识符。
要添加脚注，请再使用一个脱字符和数字，放在方括号内，后接冒号和脚注文本。

!!!example "示例"
    这一行有一个脚注。[^1]

<a id="heading-ids"></a>

## 标题 ID
将自定义 ID 用花括号括起来，放在标题所在行的末尾。 

!!!note "说明"
    - 标题 ID 中不要包含空格。
    - 要在 MkDocs 中使用标题 ID，请先使用 foliantcontrib.customids 插件。

### 链接到标题 ID
创建一个标准链接，在井号“#”后紧跟标题 ID

!!!example "示例"
    要了解如何创建标题 ID，请参阅[标题 ID](#heading-ids)。

## 定义列表
要创建定义列表，请在第一行输入术语。在下一行输入冒号、一个空格，然后输入定义。

!!!example "示例"
    Markdown
    : 一种轻量级标记语言

    VS code
    : 一款编程编辑器

## 删除线
在文字前后各加两个波浪号“~”。

!!!example "示例"
    你可以使用 ~~删除线~~ 删除这些文字。

## 任务列表
 要创建任务列表，请在任务列表项前加上短横线（-）和带一个空格的方括号（[ ]）。

!!!example "示例"
    - [ ] 把 Extended.md 推送到 GitHub
    - [ ] 设计我的作品集结构

### 勾选任务列表
要勾选任务列表项，请在方括号中放入一个 x。

!!!example "示例"
    - [x] 把 Extended.md 推送到 GitHub
    - [ ] 设计我的作品集结构

## 表情符号
- 把表情符号复制粘贴到 md 文件中。
- 输入表情符号简码。  
  请参阅[表情符号简码列表][]。

!!!example "示例"
    很高兴认识你！:smiley:  
    你觉得三体人真的存在吗？:alien:  
    我们去做美甲怎么样？:nail_care:

## 文字高亮
 要为文字添加高亮，请在文字前后各加两个等号（==）。

!!!example "示例"
    这是一条 ==非常重要== 的说明。

## 下标
要创建下标，请在字符前后各加一个波浪号（~）。

!!!example "示例"
    用 5V ~AC~ 给手机充电。

!!!note "说明"
    有些应用使用这种语法表示删除线。

## 上标
 要创建上标，请在字符前后各加一个脱字符（^）。

!!!example "示例"
    E=MC^2^.

[^1]: 这是一个 Markdown 脚注。   
    `This is a footnote`


[Markdown Tables Generator]: https://www.tablesgenerator.com/markdown_tables
[表情符号简码列表]: https://www.markdownguide.org/extended-syntax/

