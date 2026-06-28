"""认证模块测试 — 用户注册与登录"""

import pytest
import json
import os
import time
from config.settings import TEST_USER


class TestUserRegistration:
    """用户注册接口测试"""

    def test_register_success(self, client_no_auth):
        """TC-AUTH-001: 正常注册新用户"""
        unique_id = str(int(time.time() * 1000))[-8:]
        result = client_no_auth.register(
            username=f"reg_{unique_id}",
            email=f"reg_{unique_id}@test.com",
            password="Pass123456"
        )
        assert result["status_code"] == 201
        assert "successfully" in result["json"].get("msg", "")

    def test_register_duplicate_username(self, client):
        """TC-AUTH-002: 重复用户名注册"""
        result = client.register(
            username=TEST_USER["username"],
            email="different@test.com",
            password="Pass123"
        )
        assert result["status_code"] == 400
        assert "already exists" in result["json"].get("msg", "")

    def test_register_duplicate_email(self, client):
        """TC-AUTH-003: 重复邮箱注册"""
        result = client.register(
            username="different_user",
            email=TEST_USER["email"],
            password="Pass123"
        )
        assert result["status_code"] == 400
        assert "already exists" in result["json"].get("msg", "")

    @pytest.mark.parametrize("payload,desc", [
        ({"email": "t@t.com", "password": "Test123"}, "缺少username"),
        ({"username": "noemail", "password": "Test123"}, "缺少email"),
        ({"username": "nopass", "email": "n@t.com"}, "缺少password"),
    ])
    def test_register_missing_fields(self, client_no_auth, payload, desc):
        """TC-AUTH-004~006: 缺少必填字段"""
        resp = client_no_auth.session.post(
            f"{client_no_auth.base_url}/auth/register",
            json=payload, timeout=10
        )
        assert resp.status_code in [400, 500], f"{desc}: 期望400/500, 实际{resp.status_code}"


class TestUserLogin:
    """用户登录接口测试"""

    def test_login_success(self, client):
        """TC-LOGIN-001: 正确账号密码登录"""
        result = client.login(TEST_USER["username"], TEST_USER["password"])
        assert result["status_code"] == 200
        assert "access_token" in result["json"]
        assert len(result["json"]["access_token"]) > 20

    def test_login_wrong_password(self, client):
        """TC-LOGIN-002: 错误密码登录"""
        result = client.login(TEST_USER["username"], "wrongpassword")
        assert result["status_code"] == 401
        assert "Invalid" in result["json"].get("msg", "")

    def test_login_nonexistent_user(self, client_no_auth):
        """TC-LOGIN-003: 不存在的用户登录"""
        result = client_no_auth.login("nobody_99999", "xxx")
        assert result["status_code"] == 401

    def test_login_empty_username(self, client_no_auth):
        """TC-LOGIN-004: 空用户名登录"""
        resp = client_no_auth.session.post(
            f"{client_no_auth.base_url}/auth/login",
            json={"username": "", "password": "xxx"},
            timeout=10
        )
        assert resp.status_code in [400, 401, 500]
