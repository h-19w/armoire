# Member D 的环节（第一个讲，约 2 分半）

> 顺序：**D（界面）→ C（Flask 后台）→ A（ERD/视图/触发器）→ B（查询/测试/总结）**
> 你负责：**让人看懂这是什么产品**，然后把话筒交给 C。
> 英文全部是简单句，念的时候慢一点，一句一停。

---

## 时间分配（2:30）

| 段落 | 时长 |
|---|---|
| ① 开场 | 25 秒 |
| ② 落地页 + 登录 | 20 秒 |
| ③ 仪表盘 + 换城市 | 45 秒 |
| ④ 衣橱 + 上传 | 35 秒 |
| ⑤ 创建穿搭 | 25 秒 |
| ⑥ 交给 C | 10 秒 |

---

## ① 开场（25 秒）

**"Most people have a lot of clothes. But they still do not know what to wear."**

> 大多数人有不少衣服，但还是不知道穿什么。

**"Armoire is a wardrobe app. It remembers what you wear."**

> Armoire 是一个衣柜应用。它会记住你穿了什么。

**"I made the screens. The database has six tables, two views, seven triggers and one cursor. A and B will show you the database. First, I will show you the app."**

> 我做界面。数据库有六张表、两个视图、七个触发器、一个游标。A 和 B 会讲数据库。我先给你看这个应用。

**这句最重要**：一句话说明分工，你不用讲 SQL。

---

## ② 落地页 + 登录（20 秒）

**操作：** 停在落地页，先别登录。

**"Before you log in, you can see what the app does."**

> 登录之前，你就能看到这个应用是做什么的。

**点 Join ARMOIRE → 登录 demo_user_4**

**"We check the password and save your session. C will talk about this part."**

> 我们验证密码、保存会话。这部分 C 讲。

**别展开，马上进仪表盘。**

---

## ③ 仪表盘（45 秒）⭐ 最重要

**指着四个数字：**

**"This is your wardrobe in four numbers. Nine of twelve pieces have been worn. Four pieces have not been worn for ninety days."**

> 这是你衣柜的四个数字。12 件里有 9 件穿过。4 件九十天没穿过。

**"That last number comes from a small program inside the database. A will show it."**

> 最后这个数字来自数据库里的一个小程序，A 会展示。

**换城市——这是你最好的部分。**

**操作：** 点 `Beijing ▾` → 选 `Singapore`

**"Now I change the city. The app gets the weather for this city and picks a new outfit."**

> 现在我换城市。应用会查这个城市的天气，然后重新选一套。

**"It is hot and rainy in Singapore. So no coat, and no sneakers."**

> 新加坡很热还下雨。所以没有大衣，也没有运动鞋。

**点刷新图标：**

**"I can ask for another one. But it only uses clothes in my wardrobe."**

> 我可以再要一套。但它只从我的衣柜里选。

---

## ④ 衣橱 + 上传（35 秒）

**操作：** Closet → 搜索框输入 `wool`

**"I can search by name, colour, season, style or tag."**

> 我可以按名字、颜色、季节、风格或标签搜索。

**操作：** Add item → 上传一张白底照片 → 保存

**"If the background is white, the app cuts it out. Then the closet looks clean."**

> 如果背景是白的，应用会把它抠掉。这样衣橱看起来就干净。

**如果抠失败了，笑着说：**

**"If the background is not white, we keep the photo. That is better than a bad cut."**

> 如果背景不是白的，我们就保留原图。总比抠得很难看好。

---

## ⑤ 创建穿搭（25 秒）

**操作：** Outfits → New → 选几件 → 保存

**"An outfit is a group of my own clothes. I pick them here."**

> 一套穿搭就是我自己几件衣服的组合。我在这里选。

**"The database also checks that all the pieces belong to me. A will show you how."**

> 数据库还会检查这些衣服是不是都属于我。A 会讲怎么做。

**说完立刻交给 C。**

---

## ⑥ 交给 C（10 秒）

**"That is the app. Now C will show you what happens between the page and the database."**

> 这就是这个应用。接下来 C 会讲页面和数据库之间发生了什么。

**说完就停，不要补话。**

---

## ⚠️ 别人问数据库，你就这样答

| 老师问 | 你说 |
|---|---|
| SQL / join / 外连接 | **"That is B's part. He can show you the query."**（那是 B 的部分） |
| ERD / 触发器 / 视图 | **"That is A's part."**（那是 A 的部分） |
| Flask / CSRF / 限流 | **"That is C's part."**（那是 C 的部分） |

**不要硬答。** 分工说清楚，反而显得团队有组织。

---

## 可能问你（只关于界面）

**Q: Did you use a framework?**
> "No. One CSS file. The pages are made on the server."

**Q: Is there a dark mode?**
> "Yes. It is the same layout with different colours."

**Q: Does it work on a phone?**
> "Yes. The tables become lists, and the buttons get bigger."

**Q: Is the photo cut by AI?**
> "No. It looks at the border. If the border is light, it cuts. Else it keeps the photo."

---

## 上台前 60 秒

- [ ] 服务在跑，页面是**登出状态**
- [ ] 桌面有一张**白底**衣服图（JPG 或 PNG，小于 5 MB）
- [ ] 记住两句：开场那句、交给 C 那句
- [ ] 练一遍：Beijing → Singapore
