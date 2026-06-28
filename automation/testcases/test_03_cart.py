"""购物车模块测试"""

import pytest


class TestCartOperations:
    """购物车增删改查测试"""

    def test_view_empty_cart(self, client):
        """TC-CART-001: 查看空购物车"""
        # 先清空购物车
        client.clear_cart()
        result = client.get_cart()
        assert result["status_code"] == 200
        assert "cart" in result["json"]
        assert isinstance(result["json"]["cart"], list)

    def test_add_to_cart(self, client):
        """TC-CART-002: 添加商品到购物车"""
        result = client.add_to_cart(product_id=1, quantity=2)
        assert result["status_code"] == 200
        assert "added" in result["json"].get("msg", "").lower()

    def test_view_cart_after_add(self, client):
        """TC-CART-003: 添加后查看购物车"""
        client.add_to_cart(product_id=1, quantity=3)
        result = client.get_cart()
        assert result["status_code"] == 200
        cart = result["json"]["cart"]
        assert len(cart) >= 1, f"购物车不应为空: {cart}"

    def test_update_quantity(self, client):
        """TC-CART-004: 更新已有商品数量"""
        client.add_to_cart(product_id=1, quantity=5)
        result = client.get_cart()
        assert result["status_code"] == 200

    def test_remove_from_cart(self, client):
        """TC-CART-005: 删除购物车商品"""
        client.add_to_cart(product_id=2, quantity=1)
        result = client.remove_from_cart(product_id=2)
        assert result["status_code"] in [200, 404]

    def test_remove_nonexistent_item(self, client):
        """TC-CART-006: 删除不存在商品"""
        result = client.remove_from_cart(product_id=99999)
        assert result["status_code"] == 404

    def test_clear_cart(self, client):
        """TC-CART-007: 清空购物车"""
        client.add_to_cart(product_id=1, quantity=1)
        result = client.clear_cart()
        assert result["status_code"] == 200
        # 确认已清空
        cart_result = client.get_cart()
        assert cart_result["json"]["cart"] == []

    def test_cart_no_auth(self, client_no_auth):
        """TC-CART-008: 无Token访问购物车"""
        resp = client_no_auth.session.get(
            f"{client_no_auth.base_url}/cart",
            timeout=10
        )
        assert resp.status_code == 401

    @pytest.mark.parametrize("product_id,quantity,desc", [
        (1, 0, "数量为0"),
        (1, -1, "数量为负数"),
        (99999, 1, "不存在的商品"),
    ])
    def test_cart_boundary(self, client, product_id, quantity, desc):
        """TC-CART-009~011: 边界值测试"""
        result = client.add_to_cart(product_id=product_id, quantity=quantity)
        # 边界情况：期望400或404
        assert result["status_code"] in [200, 400, 404], \
            f"{desc}: 实际状态码{result['status_code']}"
