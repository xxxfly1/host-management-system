# 主机管理系统 (Host Management System)

[![Python Version](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/downloads/)
[![Django Version](https://img.shields.io/badge/django-4.2-green.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Code style](https://img.shields.io/badge/code%20style-black-black.svg)](https://github.com/psf/black)

## 📋 项目简介

企业级主机管理系统，用于管理企业内部的主机、城市、机房等基础设施资源。系统提供主机密码自动轮转、定时任务调度、数据统计分析等核心功能，满足企业 IT 基础设施管理的安全性和自动化需求。

### ✨ 核心功能

- 🔐 **密码安全管理**

    - Root 密码 Fernet 对称加密存储

    - 每 8 小时自动轮转主机密码

    - 密码修改历史追踪

- 📊 **资源管理**

    - 主机、城市、机房完整 CRUD 操作

    - 主机 Ping 可达性实时探测

    - 多维度资源关联管理

- ⏰ **定时任务**

    - 自动密码轮转（8 小时间隔）

    - 每日主机数量统计（12:30 执行）

    - Celery 异步任务处理

- 📈 **数据统计**

    - 按城市和机房维度统计

    - 历史数据持久化存储

    - 统计分析报表生成

- 🚀 **API 接口**

    - RESTful 风格 API

    - 完整的增删改查接口

    - 请求耗时监控中间件

## 🛠 技术栈

### 后端框架

- **Django 4.2** - 高性能 Web 框架

- **Django REST Framework 3.14** - API 开发框架

- **Celery 5.3** - 分布式任务队列

- **Redis 7.0** - 消息代理和缓存

### 数据库

- **MySQL 8.0** - 主数据库

- **SQLite** - 开发测试数据库

### 安全加密

- **Cryptography (Fernet)** - 对称加密算法

## 📦 安装与部署

### 环境要求

- Python 3.9+

- MySQL 8.0+（生产环境）

- Redis 7.0+

- Git

### 本地开发部署

#### 1. 克隆项目

```bash
git clone https://github.com/xxxfly1/host-management-system.git
cd host-management-system
```

#### 2. 创建虚拟环境

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### 3. 安装依赖

```bash
pip install -r requirements.txt
```

#### 4. 配置数据库

创建 MySQL 数据库：

```sql
CREATE DATABASE host_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

配置 `settings.py`：

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'host_management',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

#### 5. 环境变量配置

创建 `.env` 文件：

```bash
# Django 配置
DJANGO_SECRET_KEY=your-secret-key-here
DEBUG=True

# 数据库配置
DB_PASSWORD=your-db-password

# 加密密钥（生成方法见下文）
ENCRYPTION_KEY=your-fernet-key-here

# Redis 配置
REDIS_PASSWORD=your-redis-password
```

生成加密密钥：

```python
python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
```

#### 6. 数据库迁移

```bash
python manage.py makemigrations hosts
python manage.py migrate
python manage.py createsuperuser
```

#### 7. 启动服务

```bash
# 终端 1: 启动 Redis
redis-server

# 终端 2: 启动 Celery Worker (Windows)
celery -A host_management worker --loglevel=info --pool=solo

# 终端 3: 启动 Celery Beat
celery -A host_management beat --loglevel=info

# 终端 4: 启动 Django
python manage.py runserver
```


## 📚 API 文档

### 基础 URL

```text
http://localhost:8000/api/
```

### 城市管理 `/api/cities/`

|方法|端点|描述|权限|
|---|---|---|---|
|GET|/api/cities/|获取城市列表|公开|
|POST|/api/cities/|创建城市|认证|
|GET|/api/cities/{id}/|获取城市详情|公开|
|PUT|/api/cities/{id}/|更新城市|认证|
|DELETE|/api/cities/{id}/|删除城市|认证|
请求示例：

```bash
# 创建城市
curl -X POST http://localhost:8000/api/cities/ \
  -H "Content-Type: application/json" \
  -d '{"name":"北京","code":"BJ"}'
```

响应示例：

```json
{
  "id": 1,
  "name": "北京",
  "code": "BJ"
}
```

### 机房管理 `/api/idcs/`

|方法|端点|描述|
|---|---|---|
|GET|/api/idcs/|获取机房列表|
|POST|/api/idcs/|创建机房|
|GET|/api/idcs/{id}/|获取机房详情|
|PUT|/api/idcs/{id}/|更新机房|
|DELETE|/api/idcs/{id}/|删除机房|
请求示例：

```bash
# 创建机房
curl -X POST http://localhost:8000/api/idcs/ \
  -H "Content-Type: application/json" \
  -d '{"name":"亦庄数据中心","city":1,"address":"北京亦庄经济技术开发区"}'
```

### 主机管理 `/api/hosts/`

|方法|端点|描述|
|---|---|---|
|GET|/api/hosts/|获取主机列表|
|POST|/api/hosts/|创建主机|
|GET|/api/hosts/{id}/|获取主机详情|
|PUT|/api/hosts/{id}/|更新主机|
|DELETE|/api/hosts/{id}/|删除主机|
|GET|/api/hosts/{id}/ping/|Ping 探测|
请求示例：

```bash
# 创建主机
curl -X POST http://localhost:8000/api/hosts/ \
  -H "Content-Type: application/json" \
  -d '{
    "hostname": "web-server-01",
    "ip": "192.168.1.100",
    "idc": 1
  }'

# Ping 探测
curl http://localhost:8000/api/hosts/1/ping/
```

响应示例：

```json
{
  "id": 1,
  "hostname": "web-server-01",
  "ip": "192.168.1.100",
  "idc": 1,
  "idc_name": "亦庄数据中心",
  "city_name": "北京",
  "last_password_change": "2024-01-15T10:30:00Z",
  "created_at": "2024-01-01T00:00:00Z"
}
```

Ping 响应：

```json
{
  "host_id": 1,
  "ip": "192.168.1.100",
  "reachable": true
}
```

## 🔧 配置说明

### 定时任务配置

在 `settings.py` 中配置：

```python
CELERY_BEAT_SCHEDULE = {
    # 每 8 小时修改密码
    'change-passwords-every-8-hours': {
        'task': 'hosts.tasks.change_all_host_passwords',
        'schedule': 28800.0,  # 8 小时
    },
    # 每天 12:30 统计
    'daily-host-statistics': {
        'task': 'hosts.tasks.daily_host_statistics',
        'schedule': crontab(minute=30, hour=12),
    },
}
```

### 时区配置

```python
TIME_ZONE = 'Asia/Shanghai'
USE_TZ = True
CELERY_TIMEZONE = 'Asia/Shanghai'
CELERY_ENABLE_UTC = False
```

### 日志配置

```python
LOGGING = {
    'version': 1,
    'handlers': {
        'file': {
            'class': 'logging.FileHandler',
            'filename': 'celery.log',
        },
    },
    'loggers': {
        'celery': {
            'handlers': ['file'],
            'level': 'INFO',
        },
    },
}
```

## 📁 项目结构

```text
host-management-system/
├── host_management/           # 项目配置目录
│   ├── __init__.py
│   ├── celery.py             # Celery 配置
│   ├── settings.py           # Django 配置
│   ├── urls.py               # 主路由
│   └── wsgi.py
├── hosts/                    # 主应用
│   ├── migrations/           # 数据库迁移
│   ├── __init__.py
│   ├── admin.py             # Admin 配置
│   ├── apps.py              # 应用配置
│   ├── middleware.py        # 自定义中间件
│   ├── models.py            # 数据模型
│   ├── serializers.py       # DRF 序列化器
│   ├── tasks.py             # Celery 任务
│   ├── urls.py              # 应用路由
│   ├── utils.py             # 工具函数（加密）
│   └── views.py             # 视图函数
├── requirements.txt          # Python 依赖
├── .env.example             # 环境变量示例
├── .gitignore               # Git 忽略文件
└── README.md                # 项目文档
```

## 🔒 安全特性

### 密码加密

- 使用 Fernet 对称加密算法

- 密钥通过环境变量管理

- 加密数据存储在 BinaryField

### 请求监控

- 自定义中间件记录请求耗时

- 响应头包含处理时间

- 日志记录所有 API 调用

### 数据保护

- 敏感信息不记录日志

- 支持环境变量配置

- 数据库连接加密

## 🧪 测试

```bash
# 运行所有测试
python manage.py test

# 运行特定应用测试
python manage.py test hosts

# 生成测试覆盖率报告
pip install coverage
coverage run manage.py test
coverage report
coverage html
```

## 📊 监控与日志

### Celery 监控

```bash
# 查看活跃任务
celery -A host_management inspect active

# 查看注册任务
celery -A host_management inspect registered

# 实时监控
celery -A host_management events
```

### 日志文件

- `celery.log` - Celery 任务日志

- `django.log` - Django 应用日志

- `celerybeat-schedule` - 定时任务调度记录