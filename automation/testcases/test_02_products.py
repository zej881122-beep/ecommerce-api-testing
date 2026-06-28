"""商品管理模块测试"""

import pytest


class TestGetProducts:
    """商品查询接口测试"""

    def test_get_all_products(self, client_no_auth):
        """TC-PROD-001: 获取全部商品列表"""
        result = client_no_auth.get_products()
        assert result["status_code"] == 200
        assert isinstance(result["json"], list)

    def test_get_single_product(self, client_no_auth):
        """TC-PROD-002: 获取单个商品详情"""
        result = client_no_auth.get_product(1)
        if result["status_code"] == 200:
            assert "name" in result["json"]
            assert "price" in result["json"]
        else:
            assert result["status_code"] == 404

    def test_get_nonexistent_product(self, client_no_auth):
        """TC-PROD-003: 获取不存在商品"""
        result = client_no_auth.get_product(99999)
        assert result["status_code"] == 404


class TestProductManagement:
    """商品管理接口测试（管理员权限）"""

    def test_add_product_as_admin(self, admin_client):
        """TC-PROD-004: 管理员新增商品"""
        if not admin_client.admin_token:
            pytest.skip("管理员Token未获取（可能admin账号不存在）")
        result = admin_client.add_product(
            name=f"Pytest商品_{pytest.config.option.session_id if hasattr(pytest.config.option, 'session_id') else 'test'}",
            price=99.99,
            stock=50
        )
        assert result["status_code"] in [201, 200], f"实际状态码: {result['status_code']}"

    def test_add_product_no_auth(self, client_no_auth):
        """TC-PROD-005: 无Token新增商品"""
        resp = client_no_auth.session.post(
            f"{client_no_auth.base_url}/products",
            json={"name": "x", "price": 1},
            timeout=10
        )
        assert resp.status_code == 401

    def test_add_product_missing_name(self, admin_client):
        """TC-PROD-006: 新增商品缺少name"""
        if not admin_client.admin_token:
            pytest.skip("管理员Token未获取")
        resp = admin_client.session.post(
            f"{admin_client.base_url}/products",
            json={"price": 99.99},
            headers=admin_client._headers(use_admin=True),
            timeout=10
        )
        assert resp.status_code in [400, 500]

    def test_edit_product_as_admin(self, admin_client):
        """TC-PROD-007: 管理员编辑商品"""
        if not admin_client.admin_token:
            pytest.skip("管理员Token未获取")
        result = admin_client.edit_product(1, name="Updated Name", price=159.99)
        assert result["status_code"] in [200, 404]

    def test_delete_product_as_admin(self, admin_client):
        """TC-PROD-008: 管理员删除商品"""
        if not admin_client.admin_token:
            pytest.skip("管理员Token未获取")
        # 先添加一个测试商品再删除
        add_result = admin_client.add_product(name="ToDelete", price=1.0)
        if add_result["status_code"] in [201, 200]:
            # 获取最新商品ID并删除
            products = admin_client.get_products()
            if products["json"]:
                last_id = products["json"][-1].get("id", products["json"][-1].get("product_id"))
                if last_id:
                    result = admin_client.delete_product(last_id)
                    assert result["status_code"] in [200, 204]
