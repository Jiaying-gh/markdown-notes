# API 文档

## 背景

在技术文档工作中，我翻译过 REST 和 RPC 两种类型的 API 文档，并组织过一次组内培训，向同事介绍两者的区别及各自的文档编写要点。本文将核心内容整理如下。

---

## 两种 API 的核心区别

| 维度 | REST | RPC |
|---|---|---|
| 全称 | Representational State Transfer | Remote Procedure Call |
| 设计理念 | 面向**资源**（Resource） | 面向**动作**（Action） |
| 操作方式 | 对资源执行标准的 HTTP 方法 | 像调用本地函数一样调用远程方法 |
| 典型 URL | `GET /users/123` | `POST /getUserById` |
| 常用协议 | HTTP/HTTPS | HTTP/HTTPS、gRPC、Thrift 等 |
| 数据格式 | 通常为 JSON、XML | JSON、XML、Protocol Buffers 等 |

简单来说：

- **REST** 把服务端的每一条数据看作一个「资源」，通过标准 HTTP 方法（GET / POST / PUT / DELETE）来操作资源。
- **RPC** 把服务端提供的功能看作一个个「函数」，客户端直接调用函数名并传参，服务端返回执行结果。

---

## API 文档应包含哪些内容

无论是 REST 还是 RPC，一份好的 API 文档通常包含以下要素：

### 基础信息

- API 概述：这个 API 是做什么的，适用于什么场景
- 认证方式：API Key、OAuth、Token 等
- 基础 URL / Endpoint
- 速率限制（Rate Limiting）

### 请求说明

- HTTP 方法 + 端点（REST）或 方法名（RPC）
- 请求参数：参数名、类型、是否必填、默认值、取值范围
- 请求示例

### 响应说明

- 响应结构：每个字段的含义和数据类型
- 状态码及含义（REST 的 200/400/401/500 等）
- 错误码说明
- 响应示例（正常 + 典型错误）

### 其他

- 变更日志（Changelog）
- 弃用说明（Deprecation Notice）
- 快速上手指南

---

## REST 与 RPC 文档的差异

编写 API 文档时，需要根据 API 类型调整侧重点：

### REST API 文档

- **资源模型是核心**：先讲清楚有哪些资源（如 User、Order），再说明对资源的操作。
- **URL 结构要清晰**：端点路径应体现资源的层级关系（如 `/users/{id}/orders`）。
- **状态码很重要**：REST 依赖 HTTP 状态码传达结果，文档需明确列出各种情况的返回码。

### RPC API 文档

- **方法签名是核心**：每个方法的名称、入参、返回值要描述清楚。
- **参数校验规则要详细**：RPC 调用往往参数较多，哪些必填、哪些互斥、有效值范围是什么，需逐一说清。
- **错误处理方式**：不同 RPC 框架的错误返回机制不同（如 gRPC 的 status code、JSON-RPC 的 error object），需根据具体框架说明。

---

## 我的相关经验

- 曾在日常工作中翻译 REST 和 RPC API 文档（中→英），涉及用户管理、设备管理等多个模块。
- 组织过一次组内培训，介绍 REST 与 RPC API 的区别及其文档的编写侧重点，帮助同事理解不同 API 文档背后的设计逻辑。
