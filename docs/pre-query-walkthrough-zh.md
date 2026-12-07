# 15 条 SQL 的现场演示对照表（已核对实际界面）

✅ = 界面上真的能演示　　✗ = 界面做不到，必须在 MySQL 里跑

---

## 1. 运算符查询

| 查询 | 她说的页面 | 实际 | 怎么操作 | 说什么 |
|---|---|---|---|---|
| **Q01 IN** | 衣橱筛选 Accessories / Casual Shoes / Formal Shoes | **✗** | 衣橱**没有类别筛选**，搜索也不搜类别。必须在 MySQL 跑 | "The IN list takes the place of three ORs." |
| **Q02 BETWEEN** | 衣橱看价格 | **✗** | 界面**不显示价格**，也没有价格区间筛选。MySQL 跑 | "Between 50 and 200." |
| **Q03 LIKE** | 搜 Trousers 或 wool | **✅** | 衣橱搜索框输入 **wool**（命中 tags）或 **trousers** | "The search is five LIKEs — name, colour, season, style and tags." |

---

## 2. 集合运算

| 查询 | 页面 | 实际 | 怎么操作 | 说什么 |
|---|---|---|---|---|
| **Q04 UNION** | 仪表盘最常穿 + 外套 | ✅ 部分 | 仪表盘右侧 **Most worn** 列表 | "Outerwear, plus anything worn more than the average." |
| **Q05 INTERSECT** | 衣橱里的 Charcoal Wool Coat | ✅ | 衣橱里找到 **Charcoal Wool Coat**，角标 **9 wears** | "Outerwear **and** above average — this one is both." |
| **Q06 EXCEPT** | 衣橱 + 穿搭构建 | ✅ | 指衣橱里那三件：Black Silk Scarf / Cream Wide-leg Trousers / Grey Wool Scarf | "These three appear in no outfit — the EXCEPT result." |

---

## 3. 连接查询

| 查询 | 页面 | 实际 | 怎么操作 | 说什么 |
|---|---|---|---|---|
| **Q07 INNER JOIN** | 衣橱，每件显示类别 | **✗** | 卡片只显示 **名字 / 颜色·季节 / 穿着次数**，**不显示类别**。MySQL 跑 | "One row per item, joined to its category." |
| **Q08 LEFT OUTER** | 衣橱 + 穿搭构建 | ✅ | 报告第 3 章 Q08 表格，**指那三行空的** | "An inner join would have dropped exactly these three rows." |
| **Q09 RIGHT OUTER** | 穿着记录 + 穿搭列表 | ✅ | 打开 **Wear log**，对比 **Outfits** 里从没出现的穿搭 | "Every outfit, including the ones with no wear record." |
| **Q09b FULL OUTER** | 穿搭构建 / 穿搭单品页 | ✅ | 打开 **Outfits → 某套 → pieces**，看多对多 | "MySQL has no FULL OUTER; LEFT UNION RIGHT is the standard emulation." |

---

## 4. 嵌套查询

| 查询 | 页面 | 实际 | 怎么操作 | 说什么 |
|---|---|---|---|---|
| **Q10 高于平均** | 仪表盘最常穿 | ✅ | **Most worn** 里有穿 13、11、9 次的 | "Above the average wear count — a subquery in the WHERE." |
| **Q11 NOT IN** | 衣橱 + 穿搭构建 | ✅ | 同上那三件衣服 | "NOT IN the outfit table." |
| **Q12 类别最多** | Insights 类别分布 | ✅ | **Insights → By category**，最上面那条 | "The category with the most pieces — the top bar." |

---

## 5. 分组与 HAVING

| 查询 | 页面 | 实际 | 怎么操作 | 说什么 |
|---|---|---|---|---|
| **Q13 类别统计** | Insights 类别分布 | **✗ 部分** | 分布图只有**件数**；**平均价格和总穿着次数界面没有**。MySQL 跑 | "COUNT, AVG(price) and SUM(wear_count), grouped by category." |
| **Q14 常穿穿搭** | 穿搭报表 + 穿着记录 | ✅ | **Outfits** 列表的 **Times worn** 列；或报表页 | "HAVING keeps outfits worn at least twice." |

---

## 结论：15 条里 11 条能在界面上讲，4 条要在 MySQL 里跑

**必须在 Workbench 跑的 4 条**：

- Q01（IN，类别）
- Q02（BETWEEN，价格）
- Q07（INNER JOIN，类别）
- Q13（平均价格 / 总穿着次数）

**建议的衔接话术**（从界面切到 MySQL 时）：

> "The interface shows the result, but these four need the SQL itself — let me
> run them."

---

## 如果要让 Q07 也能在界面演示（可选，5 分钟）

衣橱卡片加一个类别，变成 `Accessories · Black · All`。

这样 Q07 就能指着说"每张卡片都带着类别，因为查询 JOIN 了 category 表"。

**代价**：改模板一行 + 重启。**收益**：15 条里能演示的从 11 条变 12 条。
