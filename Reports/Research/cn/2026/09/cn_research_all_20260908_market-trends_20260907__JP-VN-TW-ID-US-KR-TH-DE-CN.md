# Xu hướng thị trường CN — 2026-09-07 → 2026-09-07

**Sản phẩm:** Không thuộc sản phẩm nào — đo xã hội của thị trường (dùng chung cả danh mục)  
**Ngày báo cáo:** 2026-09-08  
**Kỳ dữ liệu:** 2026-09-07 → 2026-09-07  
**Nguồn:** google_news, news_outlet  
**Số tín hiệu quan sát được:** 276 (trong đó 0 dòng bị đánh nhiễu, giữ lại làm mẫu số)  
**Chưa phân loại được (nhóm Khác):** 205/276 (74.3%) — số của chính lượt chạy này, không phải số đo cũ  
**Bộ luật chủ đề:** phiên bản u6  
**Phân tích bởi:** scripts/market_trends_build.py (tự động — bước tính không có bàn tay người)  
**Yêu cầu bởi:** Leader MKT - LuongTD  
**Phạm vi:** đo *thị trường đang quan tâm gì*, không gắn với sản phẩm nào

---

## Chốt

- Ba nhóm chủ đề chiếm nhiều tín hiệu nhất kỳ này: **Công nghệ · AI · sản phẩm số** · **Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới** · **Chính trị · chính quyền · bầu cử**
- Hội tụ đa nguồn cao nhất: **Công nghệ · AI · sản phẩm số** — 2 nguồn độc lập, tổng 28 dòng (google_news (9 dòng), news_outlet (19 dòng))
- ⚠ **1 tín hiệu thuộc nhóm nên cân nhắc hoãn lịch truyền thông** (tang thương / thảm hoạ / xung đột) — xem mục cuối trước khi lên lịch đăng
- ⚠ **205/276 tín hiệu (74%) chưa phân loại được** — dòng "ba nhóm dẫn đầu" ở trên đã bỏ nhóm này, nên nó chỉ nói phần mà bộ luật hiện tại nhận ra, KHÔNG phải toàn cảnh. Nếu đang theo một ngành mà bộ luật chưa có nhóm cho nó, ngành đó nằm hết trong đây: thêm nhóm vào `config/topic_taxonomy_universal.json` rồi dựng lại. Nguồn chỉ cho tên trơ (bách khoa mở, video thịnh hành) thì tỷ lệ này cao là bình thường.

## 1. Tỷ trọng chủ đề — tính RIÊNG theo từng nguồn

> Mỗi nguồn là một dân số riêng với cơ chế lấy mẫu riêng nên **không cộng chung**. Mọi tỷ lệ kèm mẫu số; mẫu số dưới 30 chỉ ghi số tuyệt đối.

| Nhóm chủ đề | google_news | news_outlet |
|---|---|---|
| Khác / chưa phân loại | 162/186 (87.1%) | 43/90 (47.8%) |
| Công nghệ · AI · sản phẩm số | 9/186 (4.8%) | 19/90 (21.1%) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 1/186 (0.5%) | 17/90 (18.9%) |
| Chính trị · chính quyền · bầu cử | 4/186 (2.2%) | 4/90 (4.4%) |
| Giáo dục · thi cử · tuyển sinh | 3/186 (1.6%) | 1/90 (1.1%) |
| Sức khoẻ · dịch bệnh · y tế | 2/186 (1.1%) | 1/90 (1.1%) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2/186 (1.1%) | 1/90 (1.1%) |
| Xã hội · dân sinh · hạ tầng · giao thông | 1/186 (0.5%) | 1/90 (1.1%) |
| Kinh tế · tài chính · giá cả · việc làm | 0/186 (0.0%) | 2/90 (2.2%) |
| Chiến tranh · xung đột · an ninh quốc tế | 1/186 (0.5%) | 0/90 (0.0%) |
| Tôn giáo · lễ hội · ngày lễ | 1/186 (0.5%) | 0/90 (0.0%) |
| Thể thao | 0/186 (0.0%) | 1/90 (1.1%) |
| **Tổng mục quan sát** | 186 | 90 |

## 2. Mục nổi nhất theo từng nguồn

### google_news

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 胡塞武装称沙特战机空袭也门焦夫省哈兹姆地区 | Khác / chưa phân loại | — | 胡塞武装称沙特战机空袭也门焦夫省哈兹姆地区 |
| 2 | 王毅：中国和墨西哥关系不应受第三方影响 | Khác / chưa phân loại | — | 王毅：中国和墨西哥关系不应受第三方影响 |
| 3 | 国家外汇管理局：8月末我国外汇储备规模升至34383亿美元 | Khác / chưa phân loại | — | 国家外汇管理局：8月末我国外汇储备规模升至34383亿美元 |
| 4 | 二十年猫鼠游戏，与谁交锋？ | Khác / chưa phân loại | — | 二十年猫鼠游戏，与谁交锋？ |
| 5 | 广州市残障演员亮相广东省残运会闭幕式 | Khác / chưa phân loại | — | 广州市残障演员亮相广东省残运会闭幕式 |
| 6 | “有力人生不将就”重症肌无力医患深度交流会举行 | Khác / chưa phân loại | — | “有力人生不将就”重症肌无力医患深度交流会举行 |
| 7 | 俄外交部：关闭德国驻圣彼得堡总领馆和在俄歌德学院 | Chính trị · chính quyền · bầu cử | — | 俄外交部：关闭德国驻圣彼得堡总领馆和在俄歌德学院 |
| 8 | 平陆运河“过路费”标准明确 | Khác / chưa phân loại | — | 平陆运河“过路费”标准明确 |
| 9 | 共3600亿元！8家中央金融企业大动作，释放重要信号 | Khác / chưa phân loại | — | 共3600亿元！8家中央金融企业大动作，释放重要信号 |
| 10 | 山东烟台蓬莱区借电影热映推动文旅转型升级 | Khác / chưa phân loại | — | 山东烟台蓬莱区借电影热映推动文旅转型升级 |
| 11 | 两岸青年以球会友 2026渝台青年三人制篮球邀请赛在重庆开赛 | Khác / chưa phân loại | — | 两岸青年以球会友 2026渝台青年三人制篮球邀请赛在重庆开赛 |
| 12 | 基因突变加剧慢性荨麻疹 科研揭示背后发病机制 | Khác / chưa phân loại | — | 基因突变加剧慢性荨麻疹 科研揭示背后发病机制 |
| 13 | 美总统特使称美代表团访俄乌取得“实质性进展” | Khác / chưa phân loại | — | 美总统特使称美代表团访俄乌取得“实质性进展” |
| 14 | 第二十六届中国国际投资贸易洽谈会亮点抢先看 | Khác / chưa phân loại | — | 第二十六届中国国际投资贸易洽谈会亮点抢先看 |
| 15 | 小企业干出大智能——第二十一届中国国际中小企业博览会见闻 | Khác / chưa phân loại | — | 小企业干出大智能——第二十一届中国国际中小企业博览会见闻 |
| 16 | 《再回首》唱哭全场，姜育恒南昌演唱会还秀了句“做兴嫩” | Khác / chưa phân loại | — | 《再回首》唱哭全场，姜育恒南昌演唱会还秀了句“做兴嫩” |
| 17 | 3分钟紧急施救、组织全覆盖专题培训，益阳交通全力服务省运会 | Khác / chưa phân loại | — | 3分钟紧急施救、组织全覆盖专题培训，益阳交通全力服务省运会 |
| 18 | 伊朗革命卫队称发射多枚导弹打击了美军航母和驱逐舰，美军舰在受损后被迫撤离冲突地区 | Khác / chưa phân loại | — | 伊朗革命卫队称发射多枚导弹打击了美军航母和驱逐舰，美军舰在受损后被迫撤离冲突地区 |
| 19 | 福建莆田：众志成城 灾后重建 | Khác / chưa phân loại | — | 福建莆田：众志成城 灾后重建 |
| 20 | 19999元起售！华为三折叠新机Mate XT 2发布 | Khác / chưa phân loại | — | 19999元起售！华为三折叠新机Mate XT 2发布 |

### news_outlet

| # | Mục | Nhóm chủ đề | Số đo | Ngữ cảnh |
|---|---|---|---|---|
| 1 | 胡塞武装称沙特战机空袭也门焦夫省哈兹姆地区 | Khác / chưa phân loại | — | 胡塞武装称沙特战机空袭也门焦夫省哈兹姆地区 · 据也门胡塞武装方面消息，当地时间9月7日，沙特方面战机对也门焦夫省哈兹姆地区发动空袭。 |
| 2 | 2026 荣耀全球开发者大会日程公布，MagicOS 11 定档 9 月 15 日晚 | Công nghệ · AI · sản phẩm số | — | 2026 荣耀全球开发者大会日程公布，MagicOS 11 定档 9 月 15 日晚 · IT之家 9 月 7 日消息，2026 荣耀全球开发者大会将于 9 月 15 日在深圳举行 |
| 3 | “无糖”≠零糖零卡！含甜味剂饮料喝多也伤身 | Khác / chưa phân loại | — | “无糖”≠零糖零卡！含甜味剂饮料喝多也伤身 · 现在大家都很注意饮食健康，市面上也有不少所谓的无糖饮料打着零糖、零卡的旗号。很多人认为，既然是“无糖”饮料，那就意味着完全不含糖和热 |
| 4 | Steam 今年已为 Valve 带来 150 亿美元收入，《极限竞速：地平线 6》领跑新作 | Khác / chưa phân loại | — | Steam 今年已为 Valve 带来 150 亿美元收入，《极限竞速：地平线 6》领跑新作 · IT之家 9 月 7 日消息，对于 Valve 来说，2026 年显然又是一个“赚 |
| 5 | 定动力、装“耳朵”、防风险 我国牵头制定多项汽车国际标准 | Khác / chưa phân loại | — | 定动力、装“耳朵”、防风险 我国牵头制定多项汽车国际标准 · 记者今天从国家标准委了解到，由我国牵头完成的纯电动汽车整车领域首个国际标准，《电动车辆道路运行特性-第1部分：乘用车和 |
| 6 | 【视频】华为Mate XT2 三折叠首发开箱体验，全新展翼折叠屏，体验全方位提升 | Khác / chưa phân loại | — | 【视频】华为Mate XT2 三折叠首发开箱体验，全新展翼折叠屏，体验全方位提升 · 全新发布的展翼式三折叠华为Mate XT2 体验如何？随IT之家的镜头一起来看一下吧。 点击关 |
| 7 | 俄宣布关闭德国驻圣彼得堡总领馆及俄境内歌德学院 | Chính trị · chính quyền · bầu cử | — | 俄宣布关闭德国驻圣彼得堡总领馆及俄境内歌德学院 · 中新社莫斯科9月7日电 (记者 田冰)俄罗斯外交部7日通报说，针对德国方面关闭俄驻波恩总领事馆和位于柏林的“俄罗斯之家”的行为， |
| 8 | OpenAI GPT-6 Astra 模型自主通关 3D 解谜游戏《传送门》：耗时 24 小时，成本 571 美元 | Công nghệ · AI · sản phẩm số | — | OpenAI GPT-6 Astra 模型自主通关 3D 解谜游戏《传送门》：耗时 24 小时，成本 571 美元 · IT之家 9 月 7 日消息，一名 AI 和大语言模型爱好者 |
| 9 | 伊朗经济部设立经济战争指挥部 | Khác / chưa phân loại | — | 伊朗经济部设立经济战争指挥部 · 伊朗方面6日消息，伊朗经济部已设立“经济战争指挥部”，旨在集中研判战争造成的经济问题，并协调有关部门加快制定和落实解决方案。 |
| 10 | 玄戒 O3 8+256G 4799 → 4049 元：小米 13.3 英寸平板 9 Pro Max 首发赠 599 元触 | Khác / chưa phân loại | — | 玄戒 O3 8+256G 4799 → 4049 元：小米 13.3 英寸平板 9 Pro Max 首发赠 599 元触控笔 · 小米平板 9 Pro Max 今日正式发布，搭载玄 |
| 11 | 泰国前8个月入境客流同比下降超3% | Khác / chưa phân loại | — | 泰国前8个月入境客流同比下降超3% · 中新社曼谷9月7日电 (记者 李映民)泰国旅游和体育部7日公布的数据显示，今年前8个月，泰国共接待外国游客2093.51万人次，同比下降3. |
| 12 | Hyper 预览 HyperJuice 5K Qi2 半固态电池移动电源，20W / 15W 输出 | Khác / chưa phân loại | — | Hyper 预览 HyperJuice 5K Qi2 半固态电池移动电源，20W / 15W 输出 · IT之家 9 月 7 日消息，配件外设制造商 Hyper 在 IFA 202 |
| 13 | 中新健康｜滴眼液抽检不合格，珍视明回应 | Khác / chưa phân loại | — | 中新健康｜滴眼液抽检不合格，珍视明回应 · 中新网北京9月7日电(罗春昊) 9月7日，针对旗下产品“妥布霉素地塞米松滴眼液”抽检不合格，珍视明相关负责人回应中新健康称，“产品性状和 |
| 14 | 小米汽车：澎程系列 4 分钟锁单突破 1 万台 | Khác / chưa phân loại | — | 小米汽车：澎程系列 4 分钟锁单突破 1 万台 · IT之家 9 月 7 日消息，小米汽车刚刚宣布，小米澎程系列 4 分钟锁单突破 10,000 台 。 据介绍，小米澎程定制新车今 |
| 15 | 驻华使节沪苏行活动在上海启幕 | Chính trị · chính quyền · bầu cử | — | 驻华使节沪苏行活动在上海启幕 · 中新社上海9月7日电 （许婧 娄瀚锟 张亨伟）“走进人民城市：中国之治与全球互鉴”驻华使节沪苏行活动启动仪式7日在上海举行。来自白俄罗斯、西班牙、 |
| 16 | 预售 24.99 万起，比亚迪大汉 EV 旗舰轿车到店 32 城 | Công nghệ · AI · sản phẩm số | — | 预售 24.99 万起，比亚迪大汉 EV 旗舰轿车到店 32 城 · IT之家 9 月 7 日消息，比亚迪今日宣布，王朝 9 系旗舰轿车大汉全国 32 座城市展车陆续到店。 具体包 |
| 17 | 探营世赛集训基地：全英文高难度比拼 物流与货运代理项目全力备战 | Thể thao | — | 探营世赛集训基地：全英文高难度比拼 物流与货运代理项目全力备战 · 中新网上海9月7日电 (雷莹 许婧)第48届世界技能大赛即将在上海拉开帷幕。7日，记者来到物流与货运代理项目的上 |
| 18 | 广汽集团称坚决不造“速成车”：不赶工期、不压验证，每一辆车都要经得起时间考验 | Khác / chưa phân loại | — | 广汽集团称坚决不造“速成车”：不赶工期、不压验证，每一辆车都要经得起时间考验 · IT之家 9 月 7 日消息，广汽集团今晚发文，称 坚决不造“速成车”，只下“笨功夫” —— 不赶 |
| 19 | “昆蒙框架”实施进展全球审议昆明对话会举行 | Khác / chưa phân loại | — | “昆蒙框架”实施进展全球审议昆明对话会举行 · 中新社昆明9月7日电 (记者 阮煜琳 韩帅南)《昆明—蒙特利尔全球生物多样性框架》(下称“昆蒙框架”)实施进展全球审议昆明对话会7日 |
| 20 | 联发科技带来曦力 G99+ 移动平台，支持 5500Mbps LPDDR5X 内存 | Khác / chưa phân loại | — | 联发科技带来曦力 G99+ 移动平台，支持 5500Mbps LPDDR5X 内存 · IT之家 9 月 7 日消息，联发科技 (MediaTek) 现已在其官网公布曦力 (Hel |

## 3. Hội tụ đa nguồn (tầng chủ đề)

> Xét ở tầng CHỦ ĐỀ, không ở tầng tên mục: tên xu hướng giữa hai nền tảng gần như không bao giờ trùng chữ vì một bên là truy vấn tìm kiếm, một bên là cụm hội thoại.

> Một nguồn chỉ được tính là **ủng hộ** khi có từ 3 dòng trở lên (hoặc ≥1% số mục của chính nguồn đó). Dòng lan nhãn và dòng truy vấn từ khoá KHÔNG được bỏ phiếu — nếu không thì "bốn nguồn cùng đẩy" có thể chỉ là bảy dòng, trong đó một dòng là một bài hỏi đáp hằng tuần của cộng đồng.

| Nhóm chủ đề | Số nguồn ủng hộ | Tổng dòng | Nguồn nào (số dòng) |
|---|---|---|---|
| Công nghệ · AI · sản phẩm số | 2 | 28 | google_news (9 dòng), news_outlet (19 dòng) |
| Chính trị · chính quyền · bầu cử | 2 | 8 | google_news (4 dòng), news_outlet (4 dòng) |
| Giáo dục · thi cử · tuyển sinh | 2 | 4 | google_news (3 dòng), news_outlet (1 dòng) |
| Sức khoẻ · dịch bệnh · y tế | 2 | 3 | google_news (2 dòng), news_outlet (1 dòng) |
| Tiêu dùng · ẩm thực · du lịch · thời trang · mua sắm | 2 | 3 | google_news (2 dòng), news_outlet (1 dòng) |
| Doanh nghiệp · thương hiệu · sáp nhập · sản phẩm mới | 1 | 17 | news_outlet (17 dòng) |
| Kinh tế · tài chính · giá cả · việc làm | 1 | 2 | news_outlet (2 dòng) |
| Xã hội · dân sinh · hạ tầng · giao thông | 1 | 1 | news_outlet (1 dòng) |
| Thể thao | 1 | 1 | news_outlet (1 dòng) |

## 4. Tín hiệu nên cân nhắc hoãn lịch truyền thông

> Đây là cờ **vận hành**, không phải kiểm duyệt: khi bảng tin của một thị trường đang bị tang thương hoặc thảm hoạ chiếm chỗ, bài đăng vui đúng ngày đó là rủi ro không đáng.

| Nguồn | Mục | Ngữ cảnh |
|---|---|---|
| google_news | 伊朗警告韩国勿介入霍尔木兹海峡 首尔宣布放缓派兵筹备 | 伊朗警告韩国勿介入霍尔木兹海峡 首尔宣布放缓派兵筹备 |

## 5. Ghi chú phương pháp

- Tín hiệu được khử trùng lặp trong CÙNG một nguồn theo (thị trường, ngày, tên chuẩn hoá); **không** khử trùng lặp xuyên nguồn, vì trùng xuyên nguồn chính là tín hiệu hội tụ cần đo.
- Nhãn chủ đề do máy gán bằng bộ luật đa ngôn ngữ, chạy trên **tên mục + câu ngữ cảnh** (tiêu đề tin/mô tả). Nhóm `Khác` là kết quả hợp lệ, không phải lỗi.
- Nguồn chỉ cho một cái TÊN mà không có câu ngữ cảnh (bách khoa mở, video thịnh hành) được lan nhãn từ tiêu đề tin của CÙNG thị trường khi tên đó xuất hiện bên trong tiêu đề; cột `topic_source` trong bảng dữ liệu phân biệt `direct` (đo trực tiếp) và `inherited` (suy ra).
- Nguồn nào không cho số đo (ví dụ bảng trend của X không có lượt nhắc) thì xếp theo hạng; hạng là THỨ TỰ, không phải khối lượng — không cộng, không lấy trung bình.
- Bảng này chỉ mô tả **cái gì đang được quan tâm**, không kết luận **vì sao**, và không kết luận tác động tới bất kỳ chỉ số kinh doanh nào.
