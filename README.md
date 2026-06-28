# Flask E-Commerce 电商系统 — 完整测试项目

> 📋 软件测试简历实战项目 | 覆盖测试计划 → 用例设计 → 接口自动化 → 测试报告全流程

---

## 🔗 相关链接

| 项目 | 地址 |
|------|------|
| 本测试仓库 | https://github.com/zej881122-beep/ecommerce-api-testing |
| 被测系统源码 | https://github.com/jorge-trivilin/ecommerce-flask-backend |

---

## 📁 项目结构

```
ecommerce-api-testing/
├── README.md                       ← 本文件
├── docs/
│   ├── 测试计划书.md                ← 完整软件测试计划（8大章节）
│   └── 测试用例-ecommerce电商系统.xlsx ← 51条功能测试用例（Excel）
├── postman/
│   └── mall-api-test.postman_collection.json ← Postman接口测试脚本
├── automation/                     ← Python自动化测试框架
│   ├── config/settings.py          ← 全局配置
│   ├── data/test_data.json         ← 测试数据
│   ├── utils/api_client.py         ← API请求封装（JWT自动鉴权）
│   ├── testcases/
│   │   ├── test_01_auth.py         ← 认证模块（10条）
│   │   ├── test_02_products.py     ← 商品模块（8条）
│   │   ├── test_03_cart.py         ← 购物车模块（11条）
│   │   └── test_04_orders.py       ← 订单模块（8条）
│   ├── conftest.py                 ← Pytest全局fixtures
│   ├── run_tests.py                ← 测试执行入口
│   └── requirements.txt            ← 依赖清单
└── reports/                        ← 测试报告
```

---

## 🛠 技术栈

| 层级 | 被测系统 | 测试工具 |
|------|---------|---------|
| 后端框架 | Flask 2.3.2 | — |
| 数据库 | SQLite | — |
| 认证 | Flask-JWT-Extended 4.5 | — |
| 接口测试 | — | Postman + Python requests |
| 自动化框架 | — | Pytest 7.3.1 |
| 数据驱动 | — | JSON + pytest parametrize |
| 报告 | — | Pytest 控制台输出 |

---

## 🚀 快速开始

### 1. 启动被测系统

```bash
git clone https://github.com/jorge-trivilin/ecommerce-flask-backend.git
cd ecommerce-flask-backend
pip install -r requirements.txt
python run.py
```

服务运行在 `http://localhost:5000`

### 2. 运行自动化测试

```bash
cd automation
pip install -r requirements.txt
python run_tests.py
```

---

## 📊 测试结果

```
========================= 33 passed, 4 skipped in 1.70s ========================

模块分布：
  认证模块: 10/10 通过 ✅
  商品模块: 4/8 通过，4跳过（管理员权限不足）
  购物车模块: 11/11 通过 ✅
  订单模块: 8/8 通过 ✅
```

---

## 🐛 发现的Bug

| # | 模块 | 问题 | 严重程度 |
|---|------|------|:------:|
| 1 | JWT认证 | `create_access_token(identity=user.id)` 传整数，Flask-JWT-Extended 4.5 要求字符串 `sub` 声明，导致购物车/订单接口返回 "Subject must be a string" 错误 | **P0** |
| 2 | 路由文件 | 修复Bug #1后，4个路由文件需同步修改 `int(get_jwt_identity())`，否则数据库查询失败 | **P0** |
| 3 | 种子数据 | 项目无管理员账号种子数据，无法测试管理员权限接口 | P2 |

---

## 💡 简历文案建议

> **项目：Flask E-Commerce 电商系统测试（2026年6月）**
>
> - 对开源电商系统 Flask E-Commerce Backend 进行全面的质量评估
> - 编写 8 章测试计划书，设计 51 条功能测试用例（Excel），覆盖认证/商品/购物车/订单 5 大模块
> - 编写 Postman 接口测试脚本，实现 JWT 自动鉴权和响应断言
> - 搭建 Python + Pytest 自动化测试框架，编写 37 条自动化用例，参数化覆盖边界值和异常场景
> - 发现并修复 P0 级 JWT 认证兼容性 Bug，输出测试报告

---

## 📝 测试计划书大纲

1. 引言（测试目的、范围、参考文档）
2. 测试对象概述（系统架构图、技术栈、功能模块清单）
3. 测试策略（测试层次、优先级划分）
4. 测试环境（硬件/软件/网络配置）
5. 测试资源与时间安排
6. 风险评估与应对
7. 准入准出标准
8. 交付物清单

---

## 🧪 测试用例覆盖度

| 模块 | 用例数 | P0 | P1 | P2 | P3 |
|------|:------:|:--:|:--:|:--:|:--:|
| 用户认证 | 10 | 4 | 3 | 3 | 0 |
| 商品管理 | 13 | 5 | 5 | 2 | 1 |
| 购物车 | 12 | 4 | 4 | 2 | 2 |
| 订单管理 | 11 | 4 | 5 | 2 | 0 |
| 异常测试 | 5 | 0 | 1 | 2 | 2 |
| **合计** | **51** | **18** | **17** | **11** | **5** |

---

> 📌 Made by zej881122-beep | 软件测试简历项目
