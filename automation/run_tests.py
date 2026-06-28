"""测试执行入口 — 运行全部自动化测试用例"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pytest


def run_all_tests():
    """运行全部测试并生成报告"""
    args = [
        "testcases/",
        "-v",
        "--tb=short",
        "--color=yes",
        "--alluredir=../reports/allure-results",
        "--clean-alluredir",
    ]
    return pytest.main(args)


def run_smoke():
    """仅运行冒烟测试（P0级别）"""
    args = [
        "testcases/",
        "-v",
        "-m", "smoke",
        "--tb=short",
    ]
    return pytest.main(args)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Flask E-Commerce 自动化测试")
    parser.add_argument("--smoke", action="store_true", help="仅运行冒烟测试")
    parser.add_argument("--module", type=str, help="运行指定模块 (auth/products/cart/orders)")
    args = parser.parse_args()

    if args.smoke:
        exit_code = run_smoke()
    elif args.module:
        module_map = {
            "auth": "testcases/test_01_auth.py",
            "products": "testcases/test_02_products.py",
            "cart": "testcases/test_03_cart.py",
            "orders": "testcases/test_04_orders.py",
        }
        target = module_map.get(args.module)
        if target:
            exit_code = pytest.main([target, "-v", "--tb=short"])
        else:
            print(f"未知模块: {args.module}, 可选: {list(module_map.keys())}")
            exit_code = 1
    else:
        exit_code = run_all_tests()

    sys.exit(exit_code)
