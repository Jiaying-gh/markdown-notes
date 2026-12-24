# API Documentation

## Background

In my work as a technical writer, I have translated both REST and RPC API documentation and organized an internal training session to introduce colleagues to the differences between the two API types and the key points of writing documentation for each. This article summarizes the core content.

---

## Core Differences Between the Two API Types

| Aspect | REST | RPC |
|---|---|---|
| Full name | Representational State Transfer | Remote Procedure Call |
| Design philosophy | **Resource**-oriented | **Action**-oriented |
| How operations work | Apply standard HTTP methods to resources | Call remote methods as you would call local functions |
| Typical URL | `GET /users/123` | `POST /getUserById` |
| Common protocols | HTTP/HTTPS | HTTP/HTTPS, gRPC, Thrift, etc. |
| Data formats | Usually JSON, XML | JSON, XML, Protocol Buffers, etc. |

In short:

- **REST** treats each piece of data on the server as a "resource" and operates on resources through standard HTTP methods (GET / POST / PUT / DELETE).
- **RPC** treats the functions provided by the server as individual "functions". The client calls a function by name and passes arguments, and the server returns the execution result.

---

## What Should API Documentation Include?

Whether the API is REST or RPC, good API documentation usually includes the following elements:

### Basic Information

- API overview: What the API does and which scenarios it is suitable for
- Authentication: API key, OAuth, token, etc.
- Base URL / Endpoint
- Rate Limiting

### Request Description

- HTTP method + endpoint (REST) or method name (RPC)
- Request parameters: parameter name, type, required or optional, default value, and value range
- Request example

### Response Description

- Response structure: the meaning and data type of each field
- Status codes and their meanings (e.g., 200/400/401/500 for REST)
- Error code descriptions
- Response examples (success + typical errors)

### Other

- Changelog
- Deprecation Notice
- Quick Start Guide

---

## Differences Between REST and RPC Documentation

When writing API documentation, you need to adjust the emphasis based on the API type:

### REST API Documentation

- **The resource model is central**: first clearly explain which resources exist (e.g., User, Order), then describe the operations on those resources.
- **The URL structure must be clear**: endpoint paths should reflect the hierarchy of resources (e.g., `/users/{id}/orders`).
- **Status codes matter**: REST relies on HTTP status codes to convey results, so the documentation must clearly list the response codes returned in each case.

### RPC API Documentation

- **The method signature is central**: describe each method's name, input parameters, and return value clearly.
- **Parameter validation rules must be detailed**: RPC calls often have many parameters, so spell out the required and optional parameters, which parameters are mutually exclusive, and the valid range of values for each.
- **Error handling**: different RPC frameworks have different error-return mechanisms (e.g., gRPC status codes and JSON-RPC error objects), so the documentation must explain the mechanism used by the specific framework.

---

## My Relevant Experience

- I have translated REST and RPC API documentation (Chinese → English) in my day-to-day work, covering multiple modules such as user management and device management.
- I organized an internal team training session introducing the differences between REST and RPC APIs and the documentation priorities for each, helping colleagues understand the design logic behind different API documentation.
