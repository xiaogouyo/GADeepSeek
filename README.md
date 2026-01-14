# GADeepSeek AI插件使用文档

## 1. 项目简介

GADeepSeek AI插件是一款基于DeepSeek API的智能聊天机器人插件，专为OlivOS平台开发。该插件支持多平台兼容，可在QQ、Kaiheila等平台上运行，提供智能对话、角色扮演等功能。

### 主要功能特点
- 支持阿里云百炼平台API调用
- 支持多种模型配置
- 具备角色扮演能力（默认角色为"梦暖"）
- 支持群组和私聊模式
- 提供丰富的管理命令
- 可自定义触发关键词
- 支持会话历史记录管理

## 2. 安装与配置

### 2.1 安装插件

1. 确保已安装OlivOS运行环境
2. 将本插件放置到OlivOS的plugin/app目录下
3. 启动OlivOS，插件将自动加载

### 2.2 基础配置

插件首次启动后，会自动创建必要的目录和配置文件。主要配置文件位于`data/config/config.json`，您需要至少完成以下配置：

```json
{
  "api_key": "您的阿里云百炼平台API密钥",
  "api_endpoint": "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation",
  "default_model": "qwen-plus"
}
```

**重要提示**：必须配置有效的API密钥才能使用插件功能。

## 3. 目录结构

插件采用清晰的目录结构，便于管理和维护：

```
GADeepSeek/
├── __init__.py       # 插件初始化文件
├── app.json          # 插件元数据配置
├── main.py           # 插件主要代码
└── data/
    ├── config/       # 配置文件目录
    │   ├── config.json    # 主配置文件
    │   ├── history.json   # 对话历史记录
    │   ├── prompts.json   # 预设提示词
    │   └── trigger.json   # 触发关键词配置
    ├── logs/         # 日志文件目录
    │   ├── error_日期.log  # 错误日志
    │   └── info_日期.log   # 信息日志
    └── presets/      # 预设模板目录
```

## 4. 核心功能

### 4.1 智能对话

插件支持通过触发关键词来启动智能对话。默认的触发关键词为"梦暖"和"暖暖"，您可以通过配置文件或命令进行自定义。

### 4.2 角色扮演

插件内置了名为"梦暖"的猫娘角色设定，具备独特的性格特点和语言风格。您可以通过修改系统提示词来自定义角色的行为和语气。

### 4.3 API适配

插件支持适配阿里云百炼平台的多种API格式，包括：
- 文本生成API（text-generation/generation）
- 兼容模式API
- 聊天补全API

系统会根据配置的`api_endpoint`自动选择合适的请求和响应处理方式。

### 4.4 会话管理

插件会为每个群组和私聊会话维护独立的对话历史，支持：
- 自动保存和加载对话历史
- 手动重置对话上下文
- 配置最大历史记录数量

## 5. 使用方法

### 5.1 基础对话

在支持的平台上，通过在消息中包含触发关键词来与AI进行对话：

```
梦暖，你今天过得怎么样？
```

或直接使用触发关键词：

```
暖暖
```

### 5.2 控制命令

插件支持以下快捷控制命令（无需加`!`前缀）：

- **开启AI** / **启用助手**：开启当前会话的AI功能
- **关闭AI** / **停止助手**：关闭当前会话的AI功能
- **重置上下文**：清空当前会话的对话历史

### 5.3 扩展命令

所有扩展命令以`!`或`！`开头：

```
!help          # 查看帮助信息
!status        # 查看插件状态
!clear         # 清空当前会话历史
!test_api      # 测试API连接
!test_platform # 测试平台兼容性
```

### 5.4 管理员命令

以下命令需要管理员权限：

```
!set key value       # 设置配置参数
!preset action       # 管理预设提示词
!keywords action     # 管理触发关键词
```

## 6. 配置详解

### 6.1 主要配置项

| 配置项 | 类型 | 默认值 | 说明 |
|-------|------|-------|------|
| api_key | 字符串 | 无 | 阿里云百炼平台API密钥 |
| api_endpoint | 字符串 | 无 | API端点URL |
| default_model | 字符串 | "qwen-plus" | 默认使用的模型 |
| max_history | 整数 | 5 | 最大历史记录条数 |
| max_tokens | 整数 | 1000 | 最大生成 tokens 数 |
| temperature | 浮点数 | 0.7 | 生成文本的随机性，值越大越随机 |
| enable_group | 布尔值 | true | 是否启用群聊功能 |
| enable_private | 布尔值 | true | 是否启用私聊功能 |
| Administrator_prompts | 布尔值 | true | 是否开启管理员模式 |
| master | 数组 | [] | 管理员用户ID列表 |
| trigger_keywords | 数组 | [" 梦暖", "暖暖"] | 触发关键词列表 |

### 6.2 高级配置

| 配置项 | 类型 | 默认值 | 说明 |
|-------|------|-------|------|
| private | 布尔值 | false | 是否启用私有模式 |
| partition | 布尔值 | false | 是否启用分段发送长消息 |
| Think_deep | 布尔值 | false | 是否开启思维链模式 |
| enable_search_extension | 布尔值 | false | 是否开启特定领域增强搜索功能 |
| enable_source | 布尔值 | false | 是否显示搜索来源信息。当设置为true时，返回数据中将包含搜索来源的具体信息，通过search_info参数返回；设置为false时，只显示"（信息来源于网络）"标记但不包含具体来源。
| global_prompts | 字符串 | "" | 全局预设提示词 |
| persona | 字符串 | "" | 角色预设提示词 |
| ignore_keywords | 数组 | [] | 需要忽略的关键词列表 |
| private_user | 数组 | [] | 私有模式下允许访问的用户ID列表 |
| private_group | 数组 | [] | 私有模式下允许访问的群组ID列表 |

## 7. 命令参考

### 7.1 帮助命令

```
!help
```
显示所有可用命令的列表和简要说明。

### 7.2 状态命令

```
!status
```
显示当前插件的运行状态，包括API配置、模式、功能开关等信息。

### 7.3 测试命令

```
!test_api
```
测试API连接是否正常。

```
!test_platform
```
测试当前平台的兼容性。

### 7.4 配置命令

```
!set key value
```
设置配置项，示例：
```
!set temperature 0.8
!set max_tokens 2000
!set enable_group false
```

### 7.5 预设管理命令

```
!preset add/update/delete/list type name content
```
管理预设提示词，示例：
```
!preset add global 系统提示 "你是一个助手"
!preset list global
!preset delete user 用户预设
```

### 7.6 关键词管理命令

```
!keywords add/delete/list keyword
```
管理触发关键词，示例：
```
!keywords add 小暖
!keywords list
!keywords delete 梦暖
```

## 8. 平台兼容性

插件支持多种平台和SDK：
- OneBot SDK（QQ平台）
- 其他兼容OlivOS的平台

插件包含平台兼容性检测功能，可以自动适应不同平台的消息格式和API。

## 9. 常见问题

### 9.1 API调用失败

如果遇到API调用失败的情况，请检查：
1. API密钥是否正确配置
2. 网络连接是否正常
3. API端点URL是否正确

常见错误码：
- 401：API密钥错误
- 404：API端点URL错误
- 400：请求参数错误

### 9.2 消息未触发回复

如果发送的消息没有触发AI回复，请检查：
1. 是否包含正确的触发关键词
2. 当前会话是否启用了AI功能
3. 消息是否包含被忽略的关键词

### 9.3 如何自定义角色

要自定义AI角色，可以：
1. 修改`main.py`中的`role_card`定义
2. 使用`!set persona "角色描述"`命令设置角色预设
3. 使用`!preset add global 角色设定 "详细描述"`命令添加全局预设

## 10. 日志管理

插件会自动记录运行日志，包括：
- 错误日志：记录API调用失败、处理消息错误等
- 信息日志：记录插件运行状态、消息处理等

日志文件位于`data/logs/`目录下，按日期命名。

## 11. 注意事项

1. 请妥善保管您的API密钥，避免泄露
2. 大量的API调用可能产生费用，请留意您的API使用量
3. 自定义配置时请确保格式正确，避免语法错误
4. 插件支持的平台可能会因更新而有所变化

## 更新记录

- v1.0：初始版本，支持基础对话功能和角色扮演

---

**GADeepSeek AI插件** - 让AI对话更加智能和有趣！

© 2025 OlivOS团队 版权所有