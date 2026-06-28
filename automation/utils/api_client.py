"""API 请求客户端 — 封装JWT认证和通用请求方法"""

import requests
from config.settings import BASE_URL, REQUEST_TIMEOUT


class APIClient:
    """Flask E-Commerce API 客户端"""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.token = None
        self.admin_token = None

    # ========== Token 管理 ==========

    def login(self, username: str, password: str) -> dict:
        """登录并获取 JWT Token"""
        resp = self._post("/auth/login", json={
            "username": username,
            "password": password
        })
        if resp.status_code == 200:
            self.token = resp.json().get("access_token")
        return self._parse(resp)

    def login_as_admin(self, username: str, password: str) -> dict:
        """管理员登录"""
        resp = self._post("/auth/login", json={
            "username": username,
            "password": password
        })
        if resp.status_code == 200:
            self.admin_token = resp.json().get("access_token")
        return self._parse(resp)

    def set_token(self, token: str):
        self.token = token

    # ========== 认证模块 ==========

    def register(self, username: str, email: str, password: str) -> dict:
        resp = self._post("/auth/register", json={
            "username": username,
            "email": email,
            "password": password
        })
        return self._parse(resp)

    # ========== 商品模块 ==========

    def get_products(self) -> dict:
        return self._parse(self._get("/products"))

    def get_product(self, product_id: int) -> dict:
        return self._parse(self._get(f"/products/{product_id}"))

    def add_product(self, name: str, price: float, **kwargs) -> dict:
        payload = {"name": name, "price": price, **kwargs}
        return self._parse(self._post("/products", json=payload, use_admin=True))

    def edit_product(self, product_id: int, **kwargs) -> dict:
        return self._parse(self._put(f"/products/{product_id}", json=kwargs, use_admin=True))

    def delete_product(self, product_id: int) -> dict:
        return self._parse(self._delete(f"/products/{product_id}", use_admin=True))

    # ========== 购物车模块 ==========

    def get_cart(self) -> dict:
        return self._parse(self._get("/cart", use_auth=True))

    def add_to_cart(self, product_id: int, quantity: int = 1) -> dict:
        return self._parse(self._post("/cart", json={
            "product_id": product_id,
            "quantity": quantity
        }, use_auth=True))

    def remove_from_cart(self, product_id: int) -> dict:
        return self._parse(self._delete(f"/cart/{product_id}", use_auth=True))

    def clear_cart(self) -> dict:
        return self._parse(self._delete("/cart/clear", use_auth=True))

    # ========== 订单模块 ==========

    def place_order(self) -> dict:
        return self._parse(self._post("/orders", use_auth=True))

    def get_order_history(self) -> dict:
        return self._parse(self._get("/orders/history", use_auth=True))

    def get_order_detail(self, order_id: int) -> dict:
        return self._parse(self._get(f"/orders/{order_id}", use_auth=True))

    # ========== 底层 HTTP 方法 ==========

    def _get(self, path: str, use_auth: bool = False, use_admin: bool = False):
        return self.session.get(
            f"{self.base_url}{path}",
            headers=self._headers(use_auth, use_admin),
            timeout=REQUEST_TIMEOUT
        )

    def _post(self, path: str, json=None, use_auth: bool = False, use_admin: bool = False):
        return self.session.post(
            f"{self.base_url}{path}",
            json=json,
            headers=self._headers(use_auth, use_admin),
            timeout=REQUEST_TIMEOUT
        )

    def _put(self, path: str, json=None, use_auth: bool = False, use_admin: bool = False):
        return self.session.put(
            f"{self.base_url}{path}",
            json=json,
            headers=self._headers(use_auth, use_admin),
            timeout=REQUEST_TIMEOUT
        )

    def _delete(self, path: str, use_auth: bool = False, use_admin: bool = False):
        return self.session.delete(
            f"{self.base_url}{path}",
            headers=self._headers(use_auth, use_admin),
            timeout=REQUEST_TIMEOUT
        )

    def _headers(self, use_auth: bool = False, use_admin: bool = False) -> dict:
        headers = {"Content-Type": "application/json"}
        if use_admin and self.admin_token:
            headers["Authorization"] = f"Bearer {self.admin_token}"
        elif use_auth and self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    def _parse(self, response) -> dict:
        """统一解析响应"""
        result = {
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "elapsed_ms": round(response.elapsed.total_seconds() * 1000, 2),
        }
        try:
            result["json"] = response.json()
        except Exception:
            result["json"] = None
            result["text"] = response.text
        return result
