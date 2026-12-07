# Member D 的环节（第一个讲，约 2 分半）

> 顺序：**D（界面）→ C（Flask 后台）→ A（ERD/视图/触发器）→ B（查询/测试/总结）**
> 你是开场，负责：**让人看懂这是什么产品**，然后把话筒交给 C。

---

## 时间分配（2:30）

| 段落 | 时长 | 目的 |
|---|---|---|
| ① 开场 + 产品是什么 | 25s | 一句话说清 |
| ② 落地页 + 登录 | 20s | 建立可信度 |
| ③ 仪表盘（含换城市） | 45s | **全场最有画面感的一段** |
| ④ 衣橱 + 上传 | 35s | 展示"电子衣橱" |
| ⑤ 创建穿搭 | 25s | 展示多对多 |
| ⑥ 交接给 C | 10s | 把话筒递出去 |

---

## ① 开场（25 秒）

**"Every wardrobe has the same problem: plenty of clothes, no idea what to wear. ARMOIRE is a wardrobe that keeps its own count."**

> 每个衣柜都有同一个问题：衣服很多，但不知道穿什么。ARMOIRE 是一个自己会记账的衣柜。

**"I built the interface. Behind it are six tables, two views, seven triggers and one cursor — A and B will show you those. First, what a user actually sees."**

> 我做界面。界面背后是六张表、两个视图、七个触发器和一个游标——A 和 B 会展示那些。先看用户实际看到什么。

**这句很重要**：一句话划清边界，说明你不讲 SQL 是因为分工，不是因为不会。

---

## ② 落地页 + 登录（20 秒）

**操作**：停在落地页，不要立刻登录。

**"A visitor sees what the product does before signing in — the proposition, the four pieces, the numbers."**

> 访客在登录前就能看懂产品做什么。

**点 Join ARMOIRE → 登录 demo_user_4**

**"Passwords are hashed, sessions are server-side, and C will cover that side."**

> 密码是哈希的、会话在服务端——这部分 C 讲。

**别展开安全**，那是 C 的。

---

## ③ 仪表盘（45 秒）⭐ 最重要

**先指四个数字。**

**"Utilisation: nine of twelve pieces have been worn. Four have not been out in ninety days. And a hint of what is behind this: that number comes from a stored procedure with a cursor."**

> 利用率：12 件里 9 件穿过。4 件九十天没动过。剧透一句：最后这个数是一个游标存储过程算的。

**然后换城市——这是你的高光。**

**操作**：点 `Beijing ▾` → 选 `Singapore`

**"Pick a city and the suggestion re-runs against that city's weather. Temperature sets the season window, rain excludes the casual shoes, and the least-worn piece wins the tie."**

> 换城市，推荐按那座城市的天气重算：温度定季节范围、下雨排除休闲鞋、剩下的选穿得最少的。

**"No AI service — it is a rule you can read, and it tells you which condition decided."**

> 没有 AI 服务。规则是可以读的，而且它告诉你哪个条件起的作用。

**点刷新图标**：

**"And this steps to another combination from the same closet — it never invents a piece."**

> 这个会换另一套组合，但只用衣柜里有的，不会凭空造。

---

## ④ 衣橱 + 上传（35 秒）

**操作**：Closet → 搜索框输入 `wool` → 选 Season = Winter

**"The closet is a grid, and the search covers name, colour, season, style and tags."**

> 衣橱是网格，搜索覆盖名字、颜色、季节、风格、标签。

**操作**：Add item → 上传白底图 → 保存

**"On upload, a plain-background photo is cut out, so the closet reads as objects rather than snapshots."**

> 上传时白底照片会被抠图，所以衣橱看起来是"物件"，不是"照片"。

**如果图抠失败**（边缘不干净）：**笑着承认**——

> "It only cuts when the border is mostly light; otherwise it keeps the photo, which is better than a ragged edge."

> 只有边缘大部分是浅色才抠，否则保留原图——总比抠得毛毛糙糙好。

---

## ⑤ 创建穿搭（25 秒）

**操作**：Outfits → New → 选几件 → 保存

**"An outfit is a set of your own pieces. This screen is the only place the many-to-many link is written — and A will show the constraint that keeps an outfit and its pieces with one owner."**

> 一套穿搭就是你自己几件衣服的组合。这个页面是唯一写入"多对多"关系的地方——保证穿搭和单品属于同一个人的约束，A 会讲。

**这句是给 A 的引子**，说完立刻交接。

---

## ⑥ 交接（10 秒）

**"That is the interface. C will show what happens between this page and the database."**

> 界面就是这些。接下来 C 讲页面和数据库之间发生了什么。

**说完就坐/退**，不要补话。

---

## ⚠️ 不要讲的内容（留给别人）

| 内容 | 归谁 |
|---|---|
| SQL 语句、JOIN 类型、外连接 | **B** |
| ERD、视图、触发器、游标的实现 | **A** |
| Flask 路由、会话、CSRF、限流 | **C** |

**如果老师在你这一段就问 SQL**，正确回应：

> "That is B's part — he can show you the exact query. From the interface side, what you see is the result."

> 那是 B 的部分，他能给你看具体查询。从界面这边，你看到的是结果。

**不要硬答**——分工明确反而显得团队组织得好。

---

## 可能被问你（界面范围内）

**Q: 前端用什么框架？**
> "No framework. One stylesheet, server-rendered templates. No client-side data fetching, so the security boundary stays in one place."

**Q: 为什么有日间/夜间？**
> "It is the same layout with different token values — day and night are one design system, not two."

**Q: 手机上能用吗？**
> "Yes. Tables become labelled rows below 720px, inputs go to 16px so iOS does not zoom, and the grids drop to two columns."

**Q: 这些图是 AI 生成的吗？**
> "The cut-out is a flood fill from the light border, not a model. If the border is not mostly light, the photo is kept unchanged."

---

## 上台前 60 秒检查

- [ ] 服务在跑，浏览器打开 `127.0.0.1:5000`
- [ ] **处于登出状态**（第一屏必须是落地页）
- [ ] 桌面上有一张白底衣物图
- [ ] 记住两句话：开场那句、交接那句
- [ ] 记住换城市的操作路径（Beijing → Singapore）
