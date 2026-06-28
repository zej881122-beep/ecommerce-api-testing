"""全局配置文件"""

# 被测系统地址
BASE_URL = "http://localhost:5000"

# 测试账号（手动创建，或由 fixture 自动注册）
TEST_USER = {
    "username": "testrunner",
    "email": "testrunner@example.com",
    "password": "Test123456"
}

# 管理员账号（需要手动确保存在或使用种子数据）
ADMIN_USER = {
    "username": "admin",
    "password": "admin123"
}

# 请求超时 (秒)
REQUEST_TIMEOUT = 10

# 测试数据文件路径
TEST_DATA_FILE = "data/test_data.json"
