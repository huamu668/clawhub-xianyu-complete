# 闲鱼全能运营助手 v1.0.0

**Xianyu Complete - 闲鱼二手交易平台 AI Agent 运营技能**

一站式闲鱼店铺运营解决方案，整合内容创作、自动发布、日常维护、数据分析四大核心模块。

---

## 技能概述

| 模块 | 功能 | 价值 |
|------|------|------|
| **内容创作** (xianyu_content) | AI生成高点击率标题、文案、标签 | 提高曝光和转化 |
| **自动发布** (xianyu_publish) | 批量上架、定时发布、多账号管理 | 节省90%时间 |
| **日常维护** (xianyu_manage) | 自动擦亮、回复消息、订单管理 | 提升店铺活跃度 |
| **数据分析** (xianyu_metrics) | 曝光量、点击率、转化率追踪 | 数据驱动优化 |

**Trigger Keywords**: `闲鱼运营`, `xianyu`, `二手平台`, `闲鱼上架`, `闲鱼文案`, `闲鱼数据分析`, `闲鱼管理`

---

## 快速开始

### 安装依赖

```bash
# Playwright 用于浏览器自动化
pip install playwright
playwright install chromium

# 可选：OCR 用于图片识别
pip install paddlepaddle paddleocr
```

### 配置账号

```bash
# 创建账号配置目录
mkdir -p ~/.xianyu/accounts

# 添加账号（支持多账号）
# 配置文件：~/.xianyu/accounts/account_1.json
{
  "username": "your_username",
  "password": "your_password",
  "phone": "138xxxx",
  "cookie_file": "~/.xianyu/cookies/account_1_cookies.json"
}
```

### 开始使用

```bash
# 1. 内容创作 - 生成商品文案
python xianyu_content.py --product "iPhone 15 Pro" --price "6500" --condition "95新"

# 2. 自动发布 - 上架商品
python xianyu_publish.py --config product.yaml --account account_1

# 3. 日常维护 - 擦亮所有商品
python xianyu_manage.py --action refresh --account account_1

# 4. 数据分析 - 查看运营报告
python xianyu_metrics.py --report daily --account account_1
```

---

## 模块一：内容创作 (xianyu_content)

### 功能特性

- **智能标题生成**：基于闲鱼算法优化，包含热搜关键词
- **文案模板库**：20+ 高转化文案模板
- **标签推荐**：AI 分析商品属性，推荐精准标签
- **图片优化建议**：主图、详情图排版建议
- **价格策略**：市场比价，智能定价建议

### 使用示例

```bash
# 生成手机类商品文案
python xianyu_content.py \
  --category "手机" \
  --brand "Apple" \
  --model "iPhone 15 Pro" \
  --condition "95新" \
  --price "6500" \
  --original_price "8999" \
  --features "电池健康98%, 无划痕, 全套配件" \
  --reason "换机升级"

# 批量生成多商品文案
python xianyu_content.py \
  --input products.csv \
  --output content_batch.json
```

### 输出示例

```json
{
  "title": "【国行正品】iPhone 15 Pro 256G 原色钛金属 95新 全套配件",
  "content": "📱 机型：iPhone 15 Pro 256G 原色钛金属\n✅ 成色：95新，无明显使用痕迹\n🔋 电池：健康度98%\n📦 配件：原装盒+充电器+数据线+手机壳\n💡 出手原因：换15 Pro Max，故出\n📍 地点：北京，支持面交/顺丰\n\n⚡️ 不议价，爽快包邮！",
  "tags": ["iPhone15Pro", "苹果手机", "95新", "国行", "原色钛金属"],
  "price_suggestion": {
    "suggested_price": 6500,
    "market_low": 6200,
    "market_high": 6800,
    "competitiveness": "high"
  }
}
```

---

## 模块二：自动发布 (xianyu_publish)

### 功能特性

- **批量上架**：CSV/Excel 批量导入商品
- **定时发布**：预设发布时间，错峰上架
- **多账号管理**：支持多个闲鱼账号轮换
- **智能分类**：自动识别商品类别
- **库存同步**：与外部库存系统对接

### 使用示例

```bash
# 单商品发布
python xianyu_publish.py \
  --title "iPhone 15 Pro 256G" \
  --price 6500 \
  --content "product_desc.txt" \
  --images "./photos/" \
  --category "手机" \
  --location "北京" \
  --account account_1

# 批量发布
python xianyu_publish.py \
  --batch products.csv \
  --interval 300 \
  --account account_1

# 定时发布
python xianyu_publish.py \
  --batch products.csv \
  --schedule "2025-03-15 09:00" \
  --account account_1
```

### 商品配置模板 (product.yaml)

```yaml
product:
  title: "【国行正品】iPhone 15 Pro 256G 原色钛金属"
  category: "手机"
  subcategory: "苹果"
  price: 6500
  original_price: 8999
  condition: "95新"
  content: |
    📱 机型：iPhone 15 Pro 256G
    ✅ 成色：95新
    🔋 电池：98%
    📦 配件：全套原装
  location: "北京市朝阳区"
  shipping:
    - "快递"
    - "自提"
  images:
    - "./photos/1.jpg"
    - "./photos/2.jpg"
    - "./photos/3.jpg"
  tags:
    - "iPhone15Pro"
    - "苹果手机"
    - "国行"
```

---

## 模块三：日常维护 (xianyu_manage)

### 功能特性

- **自动擦亮**：每天自动擦亮商品提升曝光
- **智能回复**：自动回复常见咨询
- **订单管理**：自动标记发货、提醒评价
- **违规检测**：自动检测商品是否违规
- **下架管理**：自动下架长期未售出商品

### 使用示例

```bash
# 擦亮所有商品
python xianyu_manage.py --action refresh --all --account account_1

# 擦亮特定商品
python xianyu_manage.py --action refresh --ids "123456,789012" --account account_1

# 自动回复设置
python xianyu_manage.py --action autoreply --enable --template default --account account_1

# 检查违规商品
python xianyu_manage.py --action check_violation --account account_1

# 清理滞销商品
python xianyu_manage.py --action cleanup --days 30 --account account_1
```

### 自动回复模板

```yaml
# ~/.xianyu/templates/reply_default.yaml
templates:
  price_inquiry:
    - "亲，标价就是实价，不议价哦~"
    - "已经很优惠了，爽快可以包邮！"

  condition_inquiry:
    - "成色如图，实拍无滤镜，所见即所得~"
    - "功能全好，无暗病，支持验机！"

  shipping_inquiry:
    - "默认顺丰包邮，当天发货~"
    - "支持自提，坐标：北京市朝阳区"

  availability:
    - "还在的，可以直接拍~"
    - "有货，拍下当天发！"
```

---

## 模块四：数据分析 (xianyu_metrics)

### 功能特性

- **曝光追踪**：商品曝光量趋势分析
- **点击分析**：点击率、浏览时长统计
- **转化追踪**：咨询量、成交率分析
- **竞品监控**：跟踪同类商品价格变化
- **智能建议**：基于数据的运营优化建议

### 使用示例

```bash
# 查看今日数据
python xianyu_metrics.py --report daily --account account_1

# 查看周报告
python xianyu_metrics.py --report weekly --account account_1

# 查看单品分析
python xianyu_metrics.py --item 123456 --account account_1

# 竞品监控
python xianyu_metrics.py --competitor "iPhone 15 Pro" --account account_1

# 导出数据
python xianyu_metrics.py --export --format csv --account account_1
```

### 数据报告示例

```json
{
  "report_date": "2025-03-10",
  "summary": {
    "total_items": 45,
    "active_items": 38,
    "exposure_today": 12580,
    "clicks_today": 342,
    "inquiries_today": 28,
    "orders_today": 5,
    "revenue_today": 32500
  },
  "top_performing": [
    {
      "item_id": "123456",
      "title": "iPhone 15 Pro",
      "exposure": 2340,
      "ctr": "12.5%",
      "conversion": "8.3%"
    }
  ],
  "recommendations": [
    "建议每天上午9-10点擦亮商品，可获得更高曝光",
    "iPhone 15 Pro 类目竞争激烈，建议适当降价",
    "您的回复速度较慢，建议开启自动回复"
  ]
}
```

---

## 完整工作流示例

### 场景：批量上架闲置电子产品

```bash
#!/bin/bash
# xianyu_workflow.sh

ACCOUNT="account_1"

# Step 1: 准备商品数据
cat > products.csv << EOF
name,category,brand,model,condition,price,original_price,features
iPhone 15 Pro,手机,Apple,iPhone 15 Pro,95新,6500,8999,电池98% 无划痕 全套
iPhone 14,手机,Apple,iPhone 14,9成新,4200,5999,电池95% 轻微使用痕迹
iPad Pro 12.9,平板,Apple,iPad Pro,99新,7200,8999,仅拆封 未使用
EOF

# Step 2: 批量生成文案
echo "正在生成商品文案..."
python xianyu_content.py --input products.csv --output content_batch.json

# Step 3: 批量发布（间隔5分钟防封号）
echo "开始批量发布..."
python xianyu_publish.py --batch content_batch.json --interval 300 --account $ACCOUNT

# Step 4: 设置自动维护
echo "设置自动擦亮..."
python xianyu_manage.py --action refresh --schedule "daily 09:00" --account $ACCOUNT

# Step 5: 开启数据监控
echo "启动数据监控..."
python xianyu_metrics.py --monitor --interval 3600 --account $ACCOUNT

echo "工作流完成！"
```

---

## 高级功能

### 1. 多账号矩阵运营

```bash
# 配置多个账号
accounts:
  - account_1: 主账号（高信誉）
  - account_2: 副账号1
  - account_3: 副账号2

# 轮换发布
python xianyu_publish.py --batch products.csv --rotate-accounts --interval 600
```

### 2. 智能定价策略

```python
# 根据市场自动调价
pricing_strategy:
  mode: "competitive"  # competitive | aggressive | conservative
  min_profit: 10%      # 最低利润率
  check_interval: 3600 # 每小时检查一次
  auto_adjust: true    # 自动调价
```

### 3. 防封号策略

```yaml
safety_settings:
  # 发布频率限制
  max_publish_per_hour: 5
  max_publish_per_day: 20

  # 操作间隔随机化
  action_delay_min: 3
  action_delay_max: 10

  # 休息时间
  rest_hours: ["23:00-07:00"]

  # 行为模拟
  simulate_human: true
  random_browsing: true
```

---

## 技术架构

```
┌─────────────────────────────────────────────────────────┐
│                    闲鱼全能运营助手                      │
├─────────────────────────────────────────────────────────┤
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────────────┐ │
│  │  内容创作    │ │  自动发布    │ │     日常维护        │ │
│  │  xianyu_    │ │  xianyu_    │ │    xianyu_manage    │ │
│  │  content    │ │  publish    │ │                     │ │
│  └──────┬──────┘ └──────┬──────┘ └──────────┬──────────┘ │
│         │               │                   │            │
│         └───────────────┼───────────────────┘            │
│                         │                                │
│  ┌──────────────────────┴────────────────────────┐      │
│  │              浏览器自动化层 (Playwright)        │      │
│  │         Chrome / Chromium / Edge              │      │
│  └──────────────────────┬────────────────────────┘      │
│                         │                                │
│  ┌──────────────────────┴────────────────────────┐      │
│  │                数据存储层                      │      │
│  │    SQLite (本地) / MySQL (云端) / CSV         │      │
│  └───────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────┘
```

---

## 文件结构

```
xianyu-complete/
├── SKILL.md                          # 本文件
├── README.md                         # 使用说明
├── requirements.txt                  # Python依赖
├── config/
│   ├── accounts/                     # 账号配置
│   ├── templates/                    # 文案模板
│   └── settings.yaml                 # 全局设置
├── scripts/
│   ├── xianyu_content.py            # 内容创作
│   ├── xianyu_publish.py            # 自动发布
│   ├── xianyu_manage.py             # 日常维护
│   └── xianyu_metrics.py            # 数据分析
├── utils/
│   ├── browser.py                   # 浏览器封装
│   ├── captcha.py                   # 验证码处理
│   └── logger.py                    # 日志工具
└── data/
    ├── logs/                        # 运行日志
    ├── exports/                     # 数据导出
    └── cookies/                     # Cookie存储
```

---

## 注意事项

### 风险提示

1. **账号安全**
   - 建议先用小号测试
   - 不要频繁操作（防封号）
   - 定期更换密码

2. **合规使用**
   - 遵守闲鱼平台规则
   - 不要发布违规商品
   - 真实描述商品信息

3. **技术限制**
   - 需要处理滑块验证码
   - 可能需要人工介入登录
   - 界面更新可能导致脚本失效

### 最佳实践

- **新账号养号**：新账号先手动操作1-2周再使用自动化
- **发布频率**：每天不超过20个商品，间隔5分钟以上
- **商品质量**：重视商品描述和图片质量
- **及时回复**：保持高回复率提升账号权重

---

## 故障排除

### 常见问题

1. **登录失败**
   ```bash
   # 检查Cookie是否过期
   python xianyu_login.py --account account_1 --refresh
   ```

2. **验证码拦截**
   ```bash
   # 开启人工辅助模式
   python xianyu_publish.py --manual-captcha --account account_1
   ```

3. **发布失败**
   ```bash
   # 检查日志
   tail -f ~/.xianyu/logs/error.log
   ```

---

## 更新日志

### v1.0.0 (2025-03-10)

- 整合四大核心模块
- 支持多账号管理
- 添加数据分析功能
- 实现防封号策略

---

## 参考链接

- 闲鱼官方: https://www.xianyu.com
- Playwright: https://playwright.dev
- GitHub: https://github.com/yourusername/xianyu-complete

---

*闲鱼全能运营助手 - 让二手交易更简单* 🐟
