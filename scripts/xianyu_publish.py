#!/usr/bin/env python3
"""
闲鱼自动发布模块 - 批量上架商品
"""
import argparse
import json
import yaml
import time
import random
from pathlib import Path
from playwright.sync_api import sync_playwright


class XianyuPublisher:
    """闲鱼商品发布器"""

    def __init__(self, account_config):
        self.config = account_config
        self.browser = None
        self.page = None

    def login(self):
        """登录闲鱼"""
        print(f"正在登录账号: {self.config.get('username')}")

        # 检查Cookie文件
        cookie_file = Path(self.config.get('cookie_file', '~/.xianyu/cookies/default.json')).expanduser()

        with sync_playwright() as p:
            self.browser = p.chromium.launch(headless=False)
            context = self.browser.new_context()

            # 加载Cookie（如果存在）
            if cookie_file.exists():
                cookies = json.loads(cookie_file.read_text())
                context.add_cookies(cookies)
                print("已加载Cookie")

            self.page = context.new_page()
            self.page.goto("https://www.xianyu.com")

            # 检查是否已登录
            try:
                self.page.wait_for_selector("[data-testid='user-avatar']", timeout=5000)
                print("登录成功！")
            except:
                print("需要手动登录，请在浏览器中完成登录...")
                input("登录完成后按回车继续...")

                # 保存Cookie
                cookies = context.cookies()
                cookie_file.parent.mkdir(parents=True, exist_ok=True)
                cookie_file.write_text(json.dumps(cookies))
                print(f"Cookie已保存至: {cookie_file}")

    def publish_item(self, product):
        """发布单个商品"""
        print(f"正在发布: {product.get('title', '未知商品')}")

        try:
            # 点击发布按钮
            self.page.click("text=发布")
            time.sleep(2)

            # 上传图片
            images = product.get('images', [])
            if images:
                for img_path in images[:9]:  # 最多9张图
                    self.page.set_input_files("input[type='file']", img_path)
                    time.sleep(1)

            # 填写标题
            self.page.fill("input[placeholder*='标题']", product.get('title', ''))

            # 填写描述
            self.page.fill("textarea", product.get('content', ''))

            # 选择分类
            self.page.click("text=选择分类")
            time.sleep(1)
            self.page.click(f"text={product.get('category', '数码')}")

            # 填写价格
            self.page.fill("input[placeholder*='价格']", str(product.get('price', 0)))

            # 选择成色
            condition = product.get('condition', '95新')
            self.page.click(f"text={condition}")

            # 发布
            self.page.click("text=发布")

            # 等待发布成功
            self.page.wait_for_selector("text=发布成功", timeout=10000)
            print("✅ 发布成功！")

            return True

        except Exception as e:
            print(f"❌ 发布失败: {e}")
            return False

    def batch_publish(self, products, interval=300):
        """批量发布"""
        success_count = 0

        for i, product in enumerate(products):
            print(f"\n[{i+1}/{len(products)}] 开始发布...")

            if self.publish_item(product):
                success_count += 1

            # 间隔发布（防封号）
            if i < len(products) - 1:
                delay = interval + random.randint(10, 60)
                print(f"等待 {delay} 秒后发布下一个...")
                time.sleep(delay)

        print(f"\n批量发布完成！成功: {success_count}/{len(products)}")

    def close(self):
        """关闭浏览器"""
        if self.browser:
            self.browser.close()


def load_products_from_yaml(yaml_file):
    """从YAML加载商品配置"""
    with open(yaml_file, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    return config.get('products', [])


def load_products_from_json(json_file):
    """从JSON加载商品配置"""
    with open(json_file, 'r', encoding='utf-8') as f:
        return json.load(f)


def main():
    parser = argparse.ArgumentParser(description='闲鱼自动发布工具')
    parser.add_argument('--account', required=True, help='账号配置名')
    parser.add_argument('--batch', help='批量商品文件 (JSON/YAML)')
    parser.add_argument('--title', help='商品标题')
    parser.add_argument('--price', type=int, help='价格')
    parser.add_argument('--content', help='商品描述文件')
    parser.add_argument('--images', help='图片目录')
    parser.add_argument('--category', default='数码', help='商品分类')
    parser.add_argument('--interval', type=int, default=300, help='发布间隔(秒)')
    parser.add_argument('--schedule', help='定时发布时间')

    args = parser.parse_args()

    # 加载账号配置
    config_file = Path.home() / ".xianyu" / "accounts" / f"{args.account}.json"
    if not config_file.exists():
        print(f"账号配置不存在: {config_file}")
        return

    with open(config_file, 'r', encoding='utf-8') as f:
        account_config = json.load(f)

    publisher = XianyuPublisher(account_config)

    try:
        # 登录
        publisher.login()

        # 加载商品列表
        if args.batch:
            if args.batch.endswith('.yaml') or args.batch.endswith('.yml'):
                products = load_products_from_yaml(args.batch)
            else:
                products = load_products_from_json(args.batch)

            # 批量发布
            publisher.batch_publish(products, args.interval)
        else:
            # 单商品发布
            product = {
                "title": args.title or "测试商品",
                "price": args.price or 100,
                "category": args.category,
                "content": args.content or "这是一个测试商品",
                "images": []
            }

            if args.content and Path(args.content).exists():
                product['content'] = Path(args.content).read_text(encoding='utf-8')

            if args.images:
                img_dir = Path(args.images)
                product['images'] = list(img_dir.glob("*.jpg")) + list(img_dir.glob("*.png"))

            publisher.publish_item(product)

    finally:
        publisher.close()


if __name__ == "__main__":
    main()
