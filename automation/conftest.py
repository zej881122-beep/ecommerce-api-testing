"""Pytest 全局 Fixtures — 提供 API 客户端和测试数据"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pytest
from utils.api_client import APIClient
from config.settings import TEST_USER


@pytest.fixture(scope="module")
def client():
    """创建 API 客户端并登录"""
    api = APIClient()
    # 注册测试用户（可能已存在）
    api.register(TEST_USER["username"], TEST_USER["email"], TEST_USER["password"])
    # 登录
    result = api.login(TEST_USER["username"], TEST_USER["password"])
    assert result["status_code"] == 200, f"登录失败: {result}"
    return api


@pytest.fixture(scope="module")
def admin_client():
    """创建管理员 API 客户端"""
    from config.settings import ADMIN_USER
    api = APIClient()
    result = api.login_as_admin(ADMIN_USER["username"], ADMIN_USER["password"])
    assert result["status_code"] == 200 or result["status_code"] == 401, \
        f"管理员登录异常: {result}"
    return api


@pytest.fixture(scope="module")
def client_no_auth():
    """创建无认证的 API 客户端"""
    return APIClient()
