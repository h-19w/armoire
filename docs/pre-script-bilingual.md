# Pre 讲稿 · 中英对照

> 用法：**黑体英文是你要念出口的**，下面的中文是意思，不用念。
> 每条不超过两句话——念完就点下一屏。

---

## 开场（30 秒）

**"The interface is only a window. Every number on it comes from the database — a view, a trigger, a cursor, or one of fifteen queries."**

> 界面只是一扇窗。每个数字都来自数据库：视图、触发器、游标，或十五条查询中的一条。

**"Flask and MySQL, no ORM. The SQL is written by hand, because the database is the point of this project."**

> Flask + MySQL，不用 ORM。SQL 全部手写，因为这门课的重点就是数据库。

---

## 第一部分：界面上的数据库（约 4 分钟）

### ① 仪表盘四个数字 → `SUM` / `COUNT` / 游标

**点：** 首页

**"Utilisation and total wears are a `SUM` and a `COUNT` over the item table. The four dormant pieces come from a stored procedure with a cursor — not from Python."**

> 利用率和总穿着次数是 `SUM` + `COUNT`。那 4 件"九十天没穿"是**游标存储过程**算出来的，不是 Python 算的。

---

### ② 换城市 → 三个 SQL 条件 ⭐

**点：** 仪表盘右上角 `Beijing ▾` → 选 `Singapore`

**"Pick a city and the suggestion re-runs against that city's weather. The rule is three predicates: temperature sets the season window, rain excludes casual shoes, and among what is left the least-worn piece wins."**

> 换城市，推荐会按那座城市的天气重算。规则是三个条件：温度决定季节范围，下雨排除休闲鞋，剩下的里面选穿得最少的。

**"No model, no API key — it is a rule you can read, and it says which condition decided."**

> 没有模型、没有 API key。规则是可以读的，而且它告诉你哪个条件起了作用。

---

### ③ 衣橱 → `WHERE` + owner ⭐⭐

**点：** Closet → 搜索框输入 `wool` → 再选 Season = Winter

**"The search is five `LIKE`s: name, colour, season, style and tags. And the owner is part of the `WHERE`, not a check afterwards."**

> 搜索是五个 `LIKE`（名字、颜色、季节、风格、标签）。**所有者写在 `WHERE` 里**，不是查出来再判断。

**"A record that belongs to somebody else answers 404, not 403 — so you cannot even tell whether it exists."**

> 别人的记录返回 404 而不是 403——连"存不存在"都猜不到。

---

### ④ 报表 → `GROUP BY` / `HAVING`

**点：** Reports → Print

**"This is `GROUP BY` ranked by the counts the trigger maintains, and `HAVING` keeps the ones worn at least twice. Both reports print — the print stylesheet drops the navigation."**

> 这是按触发器维护的次数排序的 `GROUP BY`，`HAVING` 留下至少穿过两次的。两份报表都能打印，打印样式会去掉导航。

---

### ⑤ Insights → 日期分组 + 两个分布

**点：** Insights

**"The calendar is the wear log grouped by date. The two distributions group by category and by colour — they count pieces, not wears."**

> 日历是把穿着记录按日期分组。两个分布按类别和颜色分组——统计的是件数，不是穿着次数。

**"Six pairs of shoes and one coat is information wear counts alone do not give."**

> 六双鞋和一件大衣，是光看穿着次数看不出来的信息。

---

## 第二部分：十五条查询（约 3 分钟）

> **口诀**：界面上能演示的，就指着说"这个数字就是它"；不能的，直接切 MySQL。
> 别硬说"页面上能看到"——老师一点就穿帮。

### 运算符三条

| 查询 | 点哪里 | 英文 | 中文 |
|---|---|---|---|
| **Q03 LIKE** | Closet 搜 `wool` | "One click, five `LIKE`s." | 一次搜索，五个 LIKE |
| **Q01 IN** | — 切 MySQL | "The `IN` list replaces three `OR`s." | IN 列表替代三个 OR |
| **Q02 BETWEEN** | — 切 MySQL | "Items between 50 and 200." | 价格在 50 到 200 之间 |

### 集合运算三条

| 查询 | 点哪里 | 英文 | 中文 |
|---|---|---|---|
| **Q04 UNION** | Dashboard 的 Most worn | "Outerwear, plus anything above the average." | 外套，加上高于平均值的一切 |
| **Q05 INTERSECT** | Closet 找 Charcoal Wool Coat（9 wears） | "Outerwear **and** above average — this one is both." | 既是外套又高于平均——就是它 |
| **Q06 EXCEPT** | Closet 指那三件 | "These three appear in no outfit." | 这三件没出现在任何穿搭里 |

### 连接三条 ⭐（老师专门要求）

| 查询 | 点哪里 | 英文 | 中文 |
|---|---|---|---|
| **Q08 LEFT JOIN** | **报告第 3 章，指那三行空的** | "Three rows have no outfit. An inner join would have dropped exactly these — which is why it must be an outer join." | 三行没有穿搭。内连接会正好丢掉它们——所以必须外连接 |
| **Q09 RIGHT JOIN** | Wear log 对比 Outfits | "Every outfit, including the ones never worn." | 每套穿搭，包括从没穿过的 |
| **Q07 INNER JOIN** | — 切 MySQL | "One row per item, joined to its category." | 每件衣服一行，连上它的类别 |
| **Q09b FULL** | Outfits → 某套的 pieces | "MySQL has no FULL OUTER; LEFT UNION RIGHT is the standard emulation." | MySQL 没有 FULL OUTER，用 LEFT UNION RIGHT 模拟 |

### 嵌套三条

| 查询 | 点哪里 | 英文 | 中文 |
|---|---|---|---|
| **Q10 高于平均** | Dashboard Most worn | "Above the average — a subquery in the `WHERE`." | 高于平均——WHERE 里的子查询 |
| **Q11 NOT IN** | 同那三件 | "`NOT IN` the outfit table." | 不在穿搭表里 |
| **Q12 类别最多** | Insights → By category 最上面 | "The top bar is the category with the most pieces." | 最上面那条就是件数最多的类别 |

### 分组两条

| 查询 | 点哪里 | 英文 | 中文 |
|---|---|---|---|
| **Q14 HAVING** | Outfits 列表的 Times worn | "`HAVING` keeps outfits worn at least twice." | HAVING 留下穿过至少两次的 |
| **Q13 类别统计** | — 切 MySQL | "`COUNT`, `AVG(price)` and `SUM(wear_count)`, grouped by category." | 按类别分组统计件数、均价、总次数 |

### 切到 MySQL 时的衔接话术（背下来）

**"The interface shows the result; these four need the SQL itself — let me run them."**

> 界面显示的是结果，这四条要看 SQL 本身——我直接跑。

---

## 如果被问住（三句）

| 情况 | 说这个 |
|---|---|
| **没听懂** | "Sorry, could you rephrase that? I want to make sure I answer the right thing." |
| **记不清数字** | "I don't remember the exact figure, but it is in `sql/queries.sql` — I can show you."（**直接打开文件给他看**） |
| **没做** | "We did not build that. We chose X instead, and it is listed as future work."（**承认 + 原因 = 加分**） |

---

## Q&A 六问（英文答案）

**Why no ORM?**
> "The assignment is about SQL. An ORM would hide the joins, the triggers and the cursor — the three things we are marked on."

**Where are the outer joins, and why?**
> "Q08 left-joins items to outfits, so items nobody styled still appear. Q09 right-joins outfits to wear records, so outfits never worn still appear. An inner join would drop the empty cases, which are the answer."

**How is another user's data protected?**
> "The owner is a predicate in every query, and a record belonging to someone else returns 404, not 403."

**Why a trigger instead of updating in Python?**
> "One write, one place. Every path that inserts a wear record — the form, the quick button, a manual insert — updates the counts identically."

**Is the background removal AI?**
> "No. It floods inward from every light border pixel and then cleans the edge. If the border is not mostly light, the photo is kept as it is."

**What broke, and what did you do?**
> "A user with clothes but no wear records divided by zero on the dashboard. The fix guards the denominator, and a regression test renders that exact case without touching the database."

---

## 分工（如果被问）

> "A did the schema, the queries and the views. B did the reports and the data set. C did the Flask routes and the security. I did the interface and the design system."

> A 做表结构、查询和视图；B 做报表和数据集；C 做 Flask 路由和安全；我做界面和设计系统。

---

## 最后 30 秒

**"Three things we chose on purpose: no ORM, because hand-written SQL is what we were asked to demonstrate; no AI service, so the suggestion is a rule you can read and the app works offline; and one stylesheet, so the whole interface is one design system."**

> 三个刻意的选择：不用 ORM，因为要展示的就是手写 SQL；不接 AI 服务，所以推荐是可读的规则、断网也能用；一套样式表，所以整个界面是一个设计系统。
