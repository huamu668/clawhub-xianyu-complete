#!/usr/bin/env python3
"""
闲鱼日常维护模块 - 擦亮、回复、订单管理
"""
import argparse
import json
import time
import random
import schedule
from pathlib import Path
from datetime import datetime
from playwright.sync_api import sync_playwright


class XianyuManager:
    """闲鱼店铺管理器"""

    def __init__(self, account_config):
        self.config = account_config
        self.browser = None
        self.page = None

    def login(self):
        """登录闲鱼"""
        cookie_file = Path(self.config.get('cookie_file', '~/.xianyu/cookies/default.json')).expanduser()

        with sync_playwright() as p:
            self.browser = p.chromium.launch(headless=False)
            context = self.browser.new_context()

            if cookie_file.exists():
                cookies = json.loads(cookie_file.read_text())
                context.add_cookies(cookies)

            self.page = context.new_page()
            self.page.goto("https://www.xianyu.com")

            try:
                self.page.wait_for_selector("[data-testid='user-avatar']", timeout=5000)
                print("登录成功！")
            except:
                print("需要手动登录...")
                input("登录完成后按回车继续...")
                cookies = context.cookies()
                cookie_file.parent.mkdir(parents=True, exist_ok=True)
                cookie_file.write_text(json.dumps(cookies))

    def refresh_items(self, item_ids=None):
        """擦亮商品"""
        print("开始擦亮商品...")

        try:
            # 进入我的发布
            self.page.click("text=我的")
            time.sleep(2)
            self.page.click("text=我发布的")
            time.sleep(3)

            if item_ids:
                # 擦亮指定商品
                for item_id in item_ids:
                    try:
                        self.page.click(f"[data-item-id='{item_id}'] .refresh-btn")
                        time.sleep(1)
                        print(f"✅ 擦亮商品: {item_id}")
                    except:
                        print(f"❌ 擦亮失败: {item_id}")
            else:
                # 擦亮所有商品
                refresh_buttons = self.page.query_selector_all(".refresh-btn")
                for btn in refresh_buttons:
                    try:
                        btn.click()
                        time.sleep(random.randint(2, 5))
                    except:
                        pass
                print(f"✅ 已擦亮 {len(refresh_buttons)} 个商品")

        except Exception as e:
            print(f"擦亮失败: {e}")

    def auto_reply(self, templates=None):
        """自动回复消息"""
        print("检查新消息...")

        if not templates:
            templates = {
                "price": "亲，标价就是实价，不议价哦~",
                "condition": "成色如图，所见即所得~",
                "shipping": "默认顺丰包邮，当天发货~",
                "availability": "还在的，可以直接拍~"
            }

        try:
            # 进入消息页面
            self.page.click("text=消息")
            time.sleep(2)

            # 获取未读消息
            unread_items = self.page.query_selector_all(".unread")

            for item in unread_items:
                item.click()
                time.sleep(2)

                # 获取最后一条消息
                messages = self.page.query_selector_all(".message-content")
                if messages:
                    last_msg = messages[-1].inner_text()

                    # 关键词匹配回复
                    reply = None
                    if "价" in last_msg or "多少钱" in last_msg:
                        reply = templates.get("price")
                    elif "新" in last_msg or "成色" in last_msg:
                        reply = templates.get("condition")
                    elif "邮" in last_msg or "快递" in last_msg:
                        reply = templates.get("shipping")
                    elif "在" in last_msg:
                        reply = templates.get("availability")

                    if reply:
                        self.page.fill(".message-input", reply)
                        self.page.click(".send-btn")
                        print(f"✅ 自动回复: {reply}")

                time.sleep(1)

        except Exception as e:
            print(f"自动回复失败: {e}")

    def check_violations(self):
        """检查违规商品"""
        print("检查违规商品...")

        try:
            self.page.click("text=我的")
            time.sleep(2)
            self.page.click("text=我发布的")
            time.sleep(3)

            # 查找违规标记
            violations = self.page.query_selector_all(".violation-tag")
            if violations:
                print(f"⚠️ 发现 {len(violations)} 个违规商品")
                for v in violations:
                    title = v.query_selector(".item-title").inner_text()
                    print(f"  - {title}")
            else:
                print("✅ 未发现违规商品")

        except Exception as e:
            print(f"检查失败: {e}")

    def cleanup_items(self, days=30):
        """清理滞销商品"""
        print(f"清理 {days} 天未售出的商品...")

        try:
            self.page.click("text=我的")
            time.sleep(2)
            self.page.click("text=我发布的")
            time.sleep(3)

            items = self.page.query_selector_all(".item-card")
            removed = 0

            for item in items:
                try:
                    # 获取发布时间
                    time_text = item.query_selector(".publish-time").inner_text()
                    if "天前" in time_text:
                        days_ago = int(time_text.replace("天前", ""))
                        if days_ago >= days:
                            # 下架商品
                            item.query_selector(".delete-btn").click()
                            self.page.click("text=确定")
                            removed += 1
                            time.sleep(1)
                except:
                    pass

            print(f"✅ 已清理 {removed} 个滞销商品")

        except Exception as e:
            print(f"清理失败: {e}")

    def close(self):
        """关闭浏览器"""
        if self.browser:
            self.browser.close()


def main():
    parser = argparse.ArgumentParser(description='闲鱼日常维护工具')
    parser.add_argument('--account', required=True, help='账号配置名')
    parser.add_argument('--action', required=True,
                        choices=['refresh', 'autoreply', 'check_violation', 'cleanup'],
                        help='执行的操作')
    parser.add_argument('--ids', help='指定商品ID（逗号分隔）')
    parser.add_argument('--all', action='store_true', help='应用于所有商品')
    parser.add_argument('--days', type=int, default=30, help='清理天数')
    parser.add_argument('--schedule', help='定时执行')

    args = parser.parse_args()

    # 加载账号配置
    config_file = Path.home() / ".xianyu" / "accounts" / f"{args.account}.json"
    with open(config_file, 'r', encoding='utf-8') as f:
        account_config = json.load(f)

    manager = XianyuManager(account_config)

    try:
        manager.login()

        if args.action == 'refresh':
            item_ids = args.ids.split(',') if args.ids else None
            manager.refresh_items(item_ids)

        elif args.action == 'autoreply':
            manager.auto_reply()

        elif args.action == 'check_violation':
            manager.check_violations()

        elif args.action == 'cleanup':
            manager.cleanup_items(args.days)

    finally:
        manager.close()


if __name__ == "__main__":
    main()
