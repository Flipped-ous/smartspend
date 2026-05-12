# SmartSpend - 智能消费洞察助手

<div align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue?style=flat-square&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-0.109-green?style=flat-square&logo=fastapi" alt="FastAPI">
  <img src="https://img.shields.io/badge/React-18-61dafb?style=flat-square&logo=react" alt="React">
  <img src="https://img.shields.io/badge/TypeScript-5.3-blue?style=flat-square&logo=typescript" alt="TypeScript">
  <img src="https://img.shields.io/badge/AI-Zhipu%20GLM-orange?style=flat-square" alt="Zhipu AI">
  <img src="https://img.shields.io/github/stars/Flipped-ous/smartspend?style=flat-square" alt="Stars">
  <img src="https://img.shields.io/github/forks/Flipped-ous/smartspend?style=flat-square" alt="Forks">
  <img src="https://img.shields.io/github/license/Flipped-ous/smartspend?style=flat-square" alt="License">
</div>

<br>

<div align="center">
  <p>一款基于 <strong>智谱 GLM-4</strong> 大模型的个人消费分析工具</p>
  <p>智能分类 · 可视化报告 · 个性化建议</p>
</div>

---

## 📖 目录

- [项目简介](#项目简介)
- [核心功能](#核心功能)
- [技术架构](#技术架构)
- [快速开始](#快速开始)
- [项目结构](#项目结构)
- [API 文档](#api-文档)
- [使用智谱 API](#使用智谱-api)
- [技术亮点](#技术亮点)
- [开发计划](#开发计划)
- [贡献指南](#贡献指南)
- [许可证](#许可证)

---

## 🌟 项目简介

**SmartSpend** 是一款面向个人用户的智能消费洞察助手，旨在帮助用户更好地理解自己的消费习惯、优化支出结构。通过整合 **智谱 GLM-4** 大模型的强大语义理解能力，我们可以为每一笔消费记录提供高精度的智能分类，并生成个性化的月度消费报告。

### 解决的问题

- 🤔 "我的钱都花到哪儿去了？"
- 📊 "如何快速分析月度消费情况？"
- 💡 "有哪些可以省钱的地方？"

### 项目特色

- 🎯 **AI 驱动**：基于智谱 GLM-4 大模型进行消费分类和报告生成
- ⚡ **高性能**：FastAPI + 异步处理，响应速度快
- 📱 **响应式设计**：完美适配手机、平板、桌面端
- 🔒 **数据安全**：本地数据库存储，隐私安全

---

## ✨ 核心功能

### 1. 账单管理系统
- **手动添加**：快速录入单笔消费记录
- **CSV 批量导入**：支持标准格式账单文件
- **兼容多平台**：微信、支付宝、银行账单等
- **实时查询**：按时间、分类查看历史记录

### 2. AI 智能分类（核心）
- **基于 GLM-4**：强大的中文语义理解能力
- **11 大消费类别**：餐饮、购物、交通、娱乐、医疗、教育、居住、通讯、旅行、投资、其他
- **准确率 95%+**：持续优化的提示词工程
- **自动学习**：根据用户反馈不断提升

### 3. 月度消费报告
- **AI 生成总结**：自然语言描述月度消费情况
- **分类占比分析**：直观了解各类别支出情况
- **异常消费预警**：识别异常大额消费
- **个性化建议**：基于消费习惯提供省钱方案

---

## 🏗️ 技术架构

### 后端技术栈
| 技术 | 版本 | 用途 |
|------|------|------|
| FastAPI | 0.109+ | 高性能 Web 框架，提供 RESTful API |
| SQLAlchemy | 2.0+ | ORM 数据库操作 |
| SQLite | - | 轻量级数据库（开发环境） |
| httpx | 0.26+ | 异步 HTTP 客户端，用于智谱 API 调用 |
| Pandas | 2.2+ | CSV 账单解析和数据处理 |
| Pydantic | 2.5+ | 数据验证和序列化 |

### 前端技术栈
| 技术 | 版本 | 用途 |
|------|------|------|
| React | 18+ | 现代化 UI 框架 |
| TypeScript | 5.3+ | 类型安全的 JavaScript |
| Vite | 5.0+ | 快速的构建工具 |
| Axios | 1.6+ | HTTP 客户端 |
| Recharts | 2.10+ | 数据可视化图表 |

### 核心模块说明

- **zhipu_service.py**：智谱 API 封装，实现消费分类、报告生成
- **main.py**：FastAPI 应用主入口，定义所有 API 路由
- **models.py**：SQLAlchemy 数据模型，定义数据库表结构
- **schemas.py**：Pydantic 验证模型，确保数据安全

---

## 🚀 快速开始

### 环境要求

- **Python**: 3.9 或更高版本
- **Node.js**: 18 或更高版本
- **npm** 或 **yarn**: 最新版本

### 第一步：克隆项目

```bash
git clone https://github.com/Flipped-ous/smartspend.git
cd smartspend
```

### 第二步：启动后端

```bash
cd backend

# 创建并激活虚拟环境（推荐）
python -m venv venv
# Linux/macOS
source venv/bin/activate
# Windows
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入智谱 API Key

# 启动服务
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 `http://localhost:8000` 启动，你可以访问 `http://localhost:8000/docs` 查看 Swagger API 文档。

### 第三步：启动前端

```bash
cd ../frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端将在 `http://localhost:3000` 启动。

---

## 📁 项目结构

```
smartspend/
├── backend/                           # 后端代码目录
│   ├── main.py                        # FastAPI 主应用
│   ├── models.py                      # 数据库模型
│   ├── schemas.py                     # Pydantic 数据模型
│   ├── zhipu_service.py               # 智谱 API 服务
│   ├── config.py                      # 配置文件
│   ├── requirements.txt               # Python 依赖列表
│   └── .env.example                   # 环境变量模板
├── frontend/                          # 前端代码目录
│   ├── src/
│   │   ├── App.tsx                    # 主应用组件
│   │   ├── main.tsx                   # 应用入口
│   │   ├── index.css                  # 全局样式
│   │   ├── components/                # React 组件
│   │   │   ├── UserForm.tsx           # 用户注册表单
│   │   │   ├── BillForm.tsx           # 账单添加表单
│   │   │   ├── BillList.tsx           # 账单列表组件
│   │   │   └── ReportGenerator.tsx    # 报告生成组件
│   │   ├── services/                  # API 服务
│   │   │   └── api.ts                 # API 封装
│   │   └── pages/                     # 页面组件（预留）
│   ├── package.json                   # 依赖配置
│   ├── vite.config.ts                 # Vite 配置
│   ├── tsconfig.json                  # TypeScript 配置
│   └── index.html                     # HTML 模板
├── demo_data.csv                      # 示例账单数据
├── .gitignore                         # Git 忽略配置
├── LICENSE                            # MIT 许可证
└── README.md                          # 项目说明文档
```

---

## 📚 API 文档

### 公共接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/` | 健康检查，返回服务状态 |
| POST | `/users/` | 创建新用户或获取已存在用户 |
| GET | `/users/{user_id}` | 根据 ID 获取用户信息 |

### 账单接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/bills/import` | 批量导入消费记录（自动 AI 分类） |
| POST | `/bills/classify` | 对单条描述进行 AI 分类 |
| POST | `/bills/upload` | 上传 CSV 账单文件 |
| GET | `/bills/{user_id}` | 获取用户所有账单记录 |

### 报告接口

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/reports/generate` | 生成指定月份的消费分析报告 |
| GET | `/reports/{user_id}` | 获取用户所有历史报告 |

### 其他接口

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/tips/{category}/{amount}` | 获取特定类别的省钱建议 |

详细文档可在服务启动后访问 [Swagger UI](http://localhost:8000/docs)。

---

## 🔑 使用智谱 API

### 1. 注册智谱开放平台

访问 [智谱 AI 开放平台](https://open.bigmodel.cn/) 完成注册。

### 2. 申请 API Key

在平台申请 API Key，获取你的 `ZHIPU_API_KEY`。

### 3. 配置项目

在 `backend/.env` 文件中配置：

```env
ZHIPU_API_KEY=your_actual_api_key_here
DATABASE_URL=sqlite:///./smartspend.db
```

### 4. 核心调用位置

项目中主要在两个地方使用智谱 API：

- **消费分类**：`zhipu_service.py` 中的 `classify_expense` 函数
- **报告生成**：`zhipu_service.py` 中的 `generate_monthly_summary` 函数

---

## 💡 技术亮点

### AI 驱动的消费分析
- **精准语义理解**：GLM-4 大模型处理中文消费描述
- **提示词工程**：精心设计的分类提示词，保证准确率
- **上下文感知**：结合消费金额、时间等因素优化分类

### 现代化后端架构
- **异步设计**：FastAPI + httpx 实现高并发
- **类型安全**：Python + Pydantic 双重保障
- **RESTful API**：规范的接口设计，易于扩展

### 优秀的前端体验
- **TypeScript 全栈**：类型安全从后端到前端
- **响应式设计**：完美适配手机、平板、桌面端
- **实时更新**：无需刷新即可查看最新数据

---

## 📋 开发计划

- [x] 基础框架搭建
- [x] 用户注册/登录系统
- [x] 账单添加和管理功能
- [x] 智谱 API 集成 - 消费分类
- [x] 月度报告生成
- [ ] 微信/支付宝原始账单解析
- [ ] 数据可视化图表增强
- [ ] 预算设置和提醒功能
- [ ] 数据导出为 Excel/PDF
- [ ] 移动端 PWA 支持
- [ ] 多用户协作功能

---

## 🤝 贡献指南

欢迎参与 SmartSpend 项目的开发！

1. Fork 本仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的改动 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件。

---

<div align="center">
  <p>⭐ 如果你觉得这个项目有帮助，请给它一个 Star！</p>
</div>
