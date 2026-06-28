"""订单管理模块测试"""

import pytest


class TestOrderFlow:
    """订单完整流程测试"""

    def test_place_order_empty_cart(self, client):
        """TC-ORDER-001: 空购物车下单"""
        client.clear_cart()
        result = client.place_order()
        assert result["status_code"] == 400
        assert "empty" in result["json"].get("msg", "").lower()

    def test_place_order_success(self, client):
        """TC-ORDER-002: 正常下单"""
        # 确保购物车有商品
        client.add_to_cart(product_id=1, quantity=2)
        result = client.place_order()
        assert result["status_code"] == 201
        assert "order_id" in result["json"], f"缺少order_id: {result['json']}"
        assert "successfully" in result["json"].get("msg", "").lower()

    def test_cart_cleared_after_order(self, client):
        """TC-ORDER-003: 下单后购物车已清空"""
        client.add_to_cart(product_id=1, quantity=1)
        client.place_order()
        result = client.get_cart()
        assert result["json"]["cart"] == [], \
            f"下单后购物车应为空，实际: {result['json']['cart']}"

    def test_get_order_history(self, client):
        """TC-ORDER-004: 查看订单历史"""
        result = client.get_order_history()
        assert result["status_code"] == 200
        assert "orders" in result["json"]
        assert isinstance(result["json"]["orders"], list)

    def test_get_order_detail(self, client):
        """TC-ORDER-005: 查看订单详情"""
        # 先下一个订单
        client.add_to_cart(product_id=1, quantity=1)
        order_result = client.place_order()
        assert order_result["status_code"] == 201
        order_id = order_result["json"]["order_id"]

        # 查详情
        result = client.get_order_detail(order_id)
        assert result["status_code"] == 200
        # 订单详情可能直接在根对象，也可能嵌套在 "order" 中
        order_data = result["json"].get("order", result["json"])
        assert order_data.get("id") == order_id or result["json"].get("id") == order_id

    def test_get_nonexistent_order(self, client):
        """TC-ORDER-006: 查看不存在的订单"""
        result = client.get_order_detail(order_id=99999)
        assert result["status_code"] == 404

    def test_place_order_no_auth(self, client_no_auth):
        """TC-ORDER-007: 无Token下单"""
        resp = client_no_auth.session.post(
            f"{client_no_auth.base_url}/orders",
            timeout=10
        )
        assert resp.status_code == 401

    def test_multiple_orders(self, client):
        """TC-ORDER-008: 连续两次下单"""
        # 第一次
        client.add_to_cart(product_id=1, quantity=1)
        r1 = client.place_order()
        assert r1["status_code"] == 201
        id1 = r1["json"]["order_id"]

        # 第二次
        client.add_to_cart(product_id=2, quantity=1)
        r2 = client.place_order()
        assert r2["status_code"] == 201
        id2 = r2["json"]["order_id"]

        assert id1 != id2, f"两次订单ID应不同: {id1} == {id2}"
