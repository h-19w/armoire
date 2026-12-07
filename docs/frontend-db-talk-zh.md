# 我的部分：前端怎么体现数据库（讲解稿）

老师看的是数据库。你要证明的是：**界面上看到的每一个数字，背后都有一条 SQL。**

---

## 一、开场先把这句话说清楚（30 秒）

> "The interface is only a window. Every number on it comes from the database —
> a view, a trigger, a cursor, or one of the fifteen queries."

中文：*界面只是一扇窗，每个数字都来自数据库。*

---

## 二、按界面走：五个地方，每个都有对应 SQL

### ① 仪表盘四个数字（30 秒）

> "Utilisation and total wears come from `clothing_item` with a `SUM` and a
> `COUNT`. The 'not worn in 90 days' number comes from a **stored procedure with
> a cursor**, not from Python."

**指着说**：75% / 12 / 4 / 51

**关键点**：4 这个数字是**游标逐行判断**出来的，不是前端算的。

---

### ② 今日推荐 + 换城市（40 秒）⭐ 最容易讲出彩

> "Pick a city and the suggestion re-runs against that city's temperature and
> condition. The rule is three SQL predicates: season window by temperature,
> rain excludes casual shoes, and among what remains the least-worn piece wins.
> No model, no API key."

**操作**：Beijing → Singapore，指着衣服变了。

> "Singapore is 29 degrees and raining — the coat is gone, the sneakers excluded."

**如果老师问"这是 AI 吗"**：
> "No. It is a rule you can read, and it says which condition decided."

---

### ③ 衣橱列表：搜索和筛选（30 秒）

> "Search and the three filters are a `WHERE` clause. The owner is part of that
> `WHERE`, not a check afterwards — so a record belonging to someone else is
> answered with 404, not 403."

**操作**：搜 "coat"，再选 Winter。

**这句要说**：*"owner is part of the SQL predicate"* —— 这是安全分。

---

### ④ 报表页（30 秒）

> "This is `GROUP BY` with `HAVING`, ranked by the counts the trigger maintains.
> Both reports print — the print stylesheet drops the navigation."

**操作**：点 Print，给老师看打印预览。

---

### ⑤ Insights（30 秒）

> "The calendar is the wear log grouped by date. The two distributions are
> `GROUP BY` over category and colour — they count pieces, not wears, because
> six pairs of shoes and one coat is information wear counts alone do not give."

---

## 三、关于那 15 条 SQL 本身

**现在的状况**：它们是 `sql/queries.sql` 里的文本，界面里没有页面能点开看。

**答辩时怎么办，两个方案：**

### 方案 A（现在就能用，0 成本）

打开报告第 3 章，或者 MySQL Workbench，说：

> "The fifteen queries are in the report, section 3. Let me show you the three
> that must be outer joins."

然后翻到 Q08，指着那三行空白说：

> "These three rows have no outfit — the scarf, the cream trousers, the grey
> scarf belong to no outfit. An inner join would have dropped exactly these
> rows, which is why it has to be an outer join."

**这句话是全场最值钱的一句。**

### 方案 B（要 45 分钟，风险自负）

做一个 `/reports/queries` 页面：左边列 15 条，点一条看 SQL 原文 + 结果。

**安全前提**：只能跑写死的 15 条，绝不接受输入——否则破坏你们的注入防护。

---

## 四、如果被问到"前端做了哪些"（30 秒）

> "One stylesheet, no framework. The theme is a set of tokens, so day and night
> swap values instead of duplicating every component. The layout is one column
> width, responsive down to a phone, and the pages are server-rendered — no
> client-side data fetching, which keeps the security boundary in one place."

---

## 五、你的三句话总结

1. "**Every number is a query.**"（每个数字都是查询）
2. "**The owner is in the WHERE clause, not checked afterwards.**"（权限在 SQL 里）
3. "**Outer join because the question is about what is missing.**"（外连接回答"没有"）

---

## 六、分工怎么说（如果被问）

> "A did the schema, the queries and the views. B did the reports and the
> data set. C did the Flask routes and the security. I did the interface and
> the design system."

（按你们真实分工调整，别背错人。）
