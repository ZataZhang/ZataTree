---
title: "功能埋点怎么做：从一个导出按钮到可信的产品指标"
description: "以异步报表导出为例，拆解埋点方案、前后端采集、身份关联、指标 SQL 和数据验收，并用 PostHog、Booking.com 和 Spotify 的公开案例说明指标如何定义、数据为何失真、采集链路怎样迁移。"
date: 2026-11-26T09:00:00+08:00
slug: feature-event-tracking
image: images/index/index.svg
categories:
    - 工程实践
tags:
    - 可观测性
draft: false
---

报表导出上线后，后台显示按钮被点了 300 次，任务表里有 180 个成功任务。这个功能的成功率是 60% 吗？

先得问清两个数字的计数单位。一个用户连点三次，可以只创建一个任务。一个任务生成成功，用户可能早就离开了页面。反过来，用户可能通过 API 发起导出，根本没经过按钮。300 次点击和 180 个成功任务来自不同的集合，直接相除解释不了任何一段转化。

功能埋点是在产品的关键时刻记录可分析的事件。设计从一个要做的产品决策开始，接着定义计数对象、观察窗口和事实来源。先看三个真实案例，再用异步报表导出走完一遍。开头的数字和后文的导出功能是教学示例。

## 三个真实案例：指标定义、实验告警和事件迁移

### PostHog：漏掉一次回放分析，可能少算一个激活组织

PostHog 的增长团队要找出哪些早期动作能预测公司三个月后还在使用某项产品。它观察多组候选行为，按公司归集后与产品平均留存对照。对会话回放，团队最终选择了「分析至少五条回放，并至少修改一次回放列表筛选条件」。不同产品需要完成的动作和窗口也不同。[PostHog 工程复盘，含 SQL 和原图](https://posthog.com/product-engineers/activation-metrics) · [PostHog 公布的各产品激活定义](https://newsletter.posthog.com/p/wtf-is-activation-and-why-should)

![PostHog 回放激活规则图，14 天内满足两项行为，随后观察三个月后的使用](images/index/case-posthog.svg)

*按 PostHog 公布的会话回放规则重绘。图中是指标定义和观察顺序，来源未公开这项漏报的影响规模。*

| 产品 | 团队公开的激活条件 | 窗口 |
| --- | --- | --- |
| 实验 | 启动至少 1 个实验 | 14 天 |
| 会话回放 | 分析至少 5 条回放，并至少修改 1 次列表筛选 | 14 天 |
| 产品分析 | 接入第一条团队事件、建 1 个看板并保存 3 个分析结果 | 30 天 |

他们复查时发现，`recording analyzed` 事件触发不正常，使本应计入激活的团队被低估。举例来说，组织真实分析了五条回放，其中一条漏报，仓库只收到四条。激活规则一旦按次数设阈值，一条缺失就可能改变整个组织的判定。公开复盘给出了漏报方向和选指标的方法，未披露漏报修复前后的激活率。留存比较也只能说明候选事件的预测关系。[PostHog 关于回放事件漏报的说明](https://newsletter.posthog.com/p/wtf-is-activation-and-why-should)

### Booking.com：只看分流访客，会漏掉目标指标的采集异常

KDD 2019 的研究展示了 Booking.com 的一个实验告警。两组配置均为 50%，报告中访客粗看接近对半，目标服务请求却大幅集中在实验组。平台因此标记了该指标的数据有效性问题。[Fabijan 等，KDD 2019，图 3 与 §5.2](https://exp-platform.com/Documents/2019_KDDFabijanGupchupFuptaOmhoverVermeerDmitriev.pdf#page=5)

![Booking.com 告警重绘，实验组占 50.34% 的实验访客，但占 86.59% 的目标服务请求](images/index/case-booking.svg)

*按论文图 3 重绘。上下两行各以自己的总数为分母，百分比表示两组各自占比。*

| 分组 | 预期访客占比 | 实验访客 | 目标服务请求 |
| --- | ---: | ---: | ---: |
| 对照组 | 50% | 31,167（49.66%） | 22（13.41%） |
| 实验组 | 50% | 31,594（50.34%） | 142（86.59%） |

访客和请求是两种计数单位。图中的请求占比可以定位「差异更集中在哪一层」，但这些汇总数据无法判断每位访客发了几次请求，也无法给出业务转化率或实际丢失量。论文把它作为遥测丢失告警样例，图中未交代这次告警的具体技术根因。团队可以把同类检查放进实验看板，同时展示分流人数、进入分析的人数和目标事件计数，按分组查看差异从哪一步开始。

同一篇论文还有一个给出根因的独立例子。Microsoft Teams 测试跳过首次运行页面时，全量实验分析未出现样本比例失配（SRM），按首次运行页面事件筛选后的分析却出现了。作者追溯到客户端批量上报，旧设计加载慢，控制组用户更容易提前退出，导致相关事件更容易丢失。团队后来用登录后更早触发的事件确定是否有资格进入分析。在导出功能实验里同样要小心，按「成功收到按钮曝光事件」筛选人群，可能把加载较慢的那一组多筛掉一些。[同一论文 §5.4](https://exp-platform.com/Documents/2019_KDDFabijanGupchupFuptaOmhoverVermeerDmitriev.pdf)

### Spotify：离线重传之后，按几小时去重已经不够

Spotify 的事件平台最初对多数移动端事件采用发出即走的方式。弱网、离线或设备长时间不上线，会让客户端事件缺失或晚到。同一条路径需要串联多种事件，缺其中一段就可能看不到完整路径。Spotify 在迁移复盘中披露，当时需要处理 600 多种旧事件，峰值流量已由每秒约 150 万增长到接近 800 万。这段流量变化说明平台面临的规模，不能用于估算迁移带来的性能提升。[Spotify Engineering 迁移复盘与原始架构图](https://engineering.atspotify.com/2021/10/changing-the-wheels-on-a-moving-bus-spotify-event-delivery-migration)

![Spotify 旧客户端继续走旧管道，经转换进入新管道，新 SDK 直连新管道](images/index/case-spotify.svg)

*按 Spotify 工程博客图 3 简化重绘。迁移期间，旧客户端的事件有一条转换后进入新平台的路径。*

| 环节 | 改造前 | 改造后 |
| --- | --- | --- |
| 客户端送达 | 多数移动端事件发出即走 | 接收失败可暂存在客户端，并按策略重传 |
| 去重 | 回看窗口以小时计 | 用事件消息 ID 去重，窗口可跨数周 |
| 旧版本接入 | 旧客户端持续使用原链路 | 转换旧数据后导入新平台，部分字段可能不完整 |

这里值得借鉴的是把重试期限、去重窗口和旧端寿命一起设计。如果移动端可能离线三天，仓库只记住过去一天见过的事件 ID，晚到重传就可能被当成新行为。迁移时也可以先让旧数据经兼容层进入新报表，并给来源与字段缺失打标，再逐步切换生产端。Spotify 复盘未提供统一的迁移前后丢失率，因此无法据此估算实际改善幅度。


## 先定义哪几个数字能推动决策

假设团队要判断下一版该改入口、修成功率，还是改进用户取文件的流程。四个问题分别对应四种统计口径。

| 要回答的问题 | 分母 | 分子 | 计数单位 |
| --- | --- | --- | --- |
| 有权限的人有没有看到入口？ | 发布范围内有导出权限的活跃用户 | 其中实际看到入口的人 | 用户 |
| 看到后有没有尝试？ | 实际看到入口的用户 | 其中在曝光后 24 小时内发起导出的用户 | 用户 |
| 系统能不能按时产出？ | 已接受且有完整观察窗口的任务 | 其中在接受后 24 小时内成功的任务 | 任务 |
| 生成后有没有人取文件？ | 成功且有完整观察窗口的任务 | 其中在成功后 24 小时内收到文件请求的任务 | 任务 |

第一行还要定义「活跃」和「有权限」的时间点。比如以用户在统计周首次访问报表页时的权限和灰度状态确定资格。用今天的权限表回算上周，会把本周升级的账号误算进历史分母。如果系统没有历史资格数据，第二行的曝光转化仍可以计算，第一行暂时无法准确回答。

团队还可以看 B2B 工作区采用率。分母是有资格且活跃的工作区，分子是其中至少完成一次导出的工作区。三个同事在一个工作区导了十份报表，在这张看板上只算一个采用单位。采用、转化和交付分别回答不同问题，名字里应写清人、工作区或任务。

![导出漏斗的行为阶段和统计单位](images/index/measurement.svg)

*入口阶段按用户计数，执行和取文件阶段按任务计数。每段漏斗各有分母。*

## 埋点表写清每个事件在哪一刻发生

产品、工程和数据同学可以共同维护一张埋点表（tracking plan）。每条事件写清用途、触发条件、上报端、必填字段、去重规则和维护人。Amplitude 的方案同样要求定义采集什么、为什么采集、由哪个来源上报。小团队用一份随代码评审的 YAML 或 Markdown 就能起步。[Amplitude Tracking Plan 文档](https://amplitude.com/docs/data/create-tracking-plan)

| 事件 | 触发条件 | 来源 | 主体或关联键 |
| --- | --- | --- | --- |
| `report_export_entry_viewed` | 有效且可操作的入口进入视口，例如可见面积达到一半并持续一秒 | 前端 | `user_id`、`workspace_id`、`page_view_id` |
| `report_export_submitted` | 用户确认格式，界面准备提交请求 | 前端 | `user_id`、`request_id` |
| `report_export_accepted` | 服务端事务提交并创建导出任务 | API | `job_id`、`request_id` |
| `report_export_succeeded` | 文件已可取用，任务状态提交为成功 | Worker | `job_id` |
| `report_export_failed` | 任务进入最终失败状态，自动重试已结束 | Worker | `job_id`、`failure_code` |
| `report_export_file_requested` | 下载服务通过授权并收到文件请求 | 下载服务 | `job_id` |

入口停留时长和可见比例是本文示例的曝光判定，具体阈值按页面交互设定。同一次页面访问中，滚动离开又回来时，可按页面访问 ID 和入口去重。页面刷新后算新一次曝光，用户漏斗再按用户去重。

下载服务若只签发链接，事件语义应写成「链接已签发」。要统计实际文件请求，需要文件服务或 CDN 提供可关联的记录。收到请求也刚好只证明收到请求，文件传完、保存和打开是后续事实。

事件名用稳定的业务对象加动作，把差异放在属性里。工具栏入口和详情页入口可以共用 `report_export_submitted`，通过 `entry_point` 区分。把按钮文案写进事件名，下次改 UI 就得迁移看板。Segment 的对象加动作惯例提供了一个命名参考，团队统一大小写、时态和词汇表即可。[Segment 的事件命名方法](https://gopages.segment.com/rs/667-MPQ-382/images/segment-on-customer-data-ebook.pdf)

### 一条事件长什么样

```json
{
  "event_name": "report_export_succeeded",
  "event_id": "a6d3c25c-2b27-41cd-8ce7-d292daf3b588",
  "schema_version": 1,
  "occurred_at": "2026-11-26T01:02:12Z",
  "source": "export_worker",
  "environment": "production",
  "user_id": "u_123",
  "workspace_id": "ws_456",
  "properties": {
    "job_id": "job_789",
    "format": "csv",
    "entry_point": "report_toolbar"
  }
}
```

`user_id` 指发起人，由创建任务时的服务端上下文保存，Worker 落成功状态时从任务读取。另一个字段 `received_at` 由接收端写入，便于区分事件发生时间和到达时间。统一按 UTC 存时间，报表再按业务时区切日。分析窗口用发生时间，延迟告警用收发时间差；客户端时钟漂移时，跨端漏斗还要依赖请求关联。

`format` 和 `entry_point` 用有限枚举。失败原因也用 `permission_denied`、`storage_timeout` 一类稳定的错误码。点击时的版本、计划或实验组有历史分析价值，按需要随事件记录当时值，或者关联带生效时间的维表。用户当前属性适合描述当前状态，历史分组依赖当时值。[Amplitude 对事件属性与用户属性的定义](https://www.amplitude.com/docs/data/user-properties-and-events)

### 三种 ID 各有用途

- **`event_id`** 标识同一条遥测记录，批量上传或重试沿用原 ID，下游据此去重。
- **`request_id`** 在本例中标识一次用户提交意图，前端与 API 共同携带。若用它实现业务幂等，服务端按用户或工作区及请求键建立约束，重试返回原任务。
- **`job_id`** 标识一条业务任务，关联接受、成功、失败与取文件。用户主动再导出一次可以生成新的任务。

即使遥测按 `event_id` 去重，如果两个 Worker 对同一个任务分别生成了两条事件，它们仍可能有不同的 ID。应使用原子状态更新让一个 Worker 赢得状态转换，或在事务中对任务与状态转换设置唯一约束。分析层也用 `job_id` 统计任务量。

### 把事件定义写到能直接开工

埋点表适合开会对齐，交给研发时还需要一条可执行的契约。下面是可以放进仓库评审的 YAML 示例。团队可从它生成类型或校验规则，也可以先用它写验收用例。

```yaml
event: report_export_succeeded
schema_version: 1
owner: reporting
producer: export_worker
trigger: 文件已可取用且任务成功状态提交
occurrence: 每个任务第一次进入成功状态时
business_key: [workspace_id, job_id]
required_context: [event_id, occurred_at, user_id, workspace_id]
properties:
  job_id:
    type: string
    required: true
  format:
    type: string
    values: [csv, xlsx]
    required: true
  entry_point:
    type: string
    values: [report_toolbar, report_details, api]
    required: true
used_by:
  - report_export_success_within_24h
```

评审时拿两个反例跑契约。文件已经写入对象存储，数据库事务回滚，成功事件应为零。发布器重试同一条记录，收到的载荷可以有两份，报表里的成功任务仍是一个。补上这两个例子，接手人就能知道「成功」和「一次」分别指什么。

事件还要写清数据缺失时怎么处理。比如旧端没有 `entry_point`，现有报表可显示为「未知来源」，同时保留这个分组的占比。把所有缺失值默认为工具栏，会在迁移期凭空抬高工具栏的转化。

## 前端看用户动作，服务端记录业务结果

![异步导出的采集和入库链路](images/index/pipeline.svg)

*前端记录看到和提交。业务服务记录受理，Worker 记录终态。分析端用请求和任务 ID 串起来。*

| 采集方式 | 适合回答 | 容易踩的坑 |
| --- | --- | --- |
| 自动采集 | 页面访问、控件点击和探索性路径 | UI 改动会影响基于元素的定义，采集范围和事件量也可能超出预期 |
| 可视化配置 | 快速给已有页面元素配置跟踪 | 常依赖选择器或稳定的元素标识，改版要回归 |
| 手写前端事件 | 曝光、快捷键、功能入口和表单意图 | 重渲染、路由切换、断网或退出页面引起重复或漏报 |
| 服务端事件 | 成功、终态失败和其他持久化业务事实 | 触发时点选错，或事务提交到上报之间发生漏报 |

自动采集适合临时调查用户点了哪里。需要长期维护的采用和转化指标，优先用业务语义稳定的自定义事件。自动采集与自定义事件可以并存，事件看板需要明确引用哪一条。工具支持的自动采集范围还要结合 Web、iOS 或 Android 的具体 SDK 核实。[PostHog 自动采集文档](https://posthog.com/docs/product-analytics/autocapture)

工程上可以给前端和后端各维护一个薄封装，负责校验白名单属性、补环境、选择发送目标和记录失败。触发位置仍放在知道事实的代码里。前端曝光在可见性判断后触发，提交事件在用户确认的处理函数里触发，避免把它写进组件渲染逻辑。API 返回受理时已有任务 ID。Worker 在业务状态提交后记录成功，HTTP 202 只说明请求已受理。

前端队列适合批量异步发送，设置容量和重试上限。浏览器关闭、拦截器或弱网仍可能造成缺失。导出结果对账优先从服务端任务表出发，排查前端漏斗时再按浏览器和版本看覆盖范围。

### Web 曝光从可见性开始

页面组件挂载后，导出入口可能在首屏之外，也可能被权限状态禁用。可以用 `IntersectionObserver` 判断入口与视口的交叉比例，到达阈值后启动计时。计时期间若元素跌出阈值、页面切到后台、入口变为不可操作或组件卸载，就取消计时。满足时长后按页面访问 ID 和入口标识记录一次。几何相交只是可见性的代理，自定义弹层遮挡等状态仍需由应用处理。[Intersection Observer API](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)

单页应用还要给 `page_view_id` 定生命周期。把切换报表定义成一次新访问，就在该导航完成时生成新的 ID，并清理上一页的观察器、计时器和去重状态。组件重渲染继续沿用当前页面访问 ID。这个边界直接决定有多少次有效曝光。

页面退到后台时可以尝试冲刷队列。使用 `sendBeacon()` 时，返回 `true` 说明浏览器接受了排队请求，接收端入库仍须另行验证。需要自定义请求属性或读取响应时，可以评估 `fetch()` 的 `keepalive`。这两种都适合小批量事件，核心业务成功仍由服务端记录。[MDN 的 sendBeacon 文档](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon)

### Worker 在状态转换时生成事件

假设任务表和 outbox 表在同一个 PostgreSQL 库，文件已确认可取用。可以把下面的逻辑放进 Worker 的数据库事务。参数中的任务 ID 来自当前任务，事件 ID 在这次写入时生成并持久化，发布器始终读取同一条记录。

```sql
WITH transitioned AS (
    UPDATE export_jobs
    SET status = 'succeeded', finished_at = CURRENT_TIMESTAMP
    WHERE workspace_id = :workspace_id
      AND id = :job_id
      AND status = 'running'
      AND run_token = :run_token
    RETURNING workspace_id, id, user_id, finished_at, format, entry_point
)
INSERT INTO analytics_outbox (event_id, event_name, payload)
SELECT :event_id, 'report_export_succeeded',
       jsonb_build_object(
           'event_id', CAST(:event_id AS uuid),
           'event_name', 'report_export_succeeded',
           'schema_version', 1,
           'source', 'export_worker',
           'environment', CAST(:environment AS text),
           'occurred_at', finished_at,
           'workspace_id', workspace_id,
           'user_id', user_id,
           'properties', jsonb_build_object(
               'job_id', id,
               'format', format,
               'entry_point', entry_point
           )
       )
FROM transitioned;
```

这里假设调度器给每次领取分配一个 `run_token`。同一任务被重新领取后，过期 Worker 带着旧令牌回写时，更新命中零行，outbox 也没有插入。文件发布也要遵守领取边界，例如每次尝试写独立对象，通过获胜任务的已提交记录暴露下载地址。任务表需要相应的状态、领取与文件引用字段，这段 SQL 只展示事件与状态的原子写入。

发送层按目标 API 的规则重试。举例来说，Amplitude 对限流与服务端错误建议退避重试，其 `insert_id` 去重有七天窗口和设备等作用域。重放跨过平台窗口时，仓库若要求更长时间的一致性，还要保留自己的事件去重键。收到不可重试的字段错误时，记录被拒绝的项目并按平台规则处理批内其余事件，避免整个队列卡在一条坏数据上。[Amplitude 批量与重试指南](https://amplitude.com/docs/apis/analytics/http-api-batching-retries) · [Amplitude HTTP V2 API](https://www.amplitude.com/docs/apis/analytics/http-v2)

### 一定要用消息队列吗

如果任务表保留创建时间、完成时间、状态和切分维度，小团队可以直接用任务表做结果分析，前端 SDK 只采集表里缺少的曝光和意图。只存最新状态的表无法补出完整的历史转换，想分析这些变化时要保留历史或在转换时发事件。

若业务成功必须可靠进入独立分析平台，可以让任务状态更新和 outbox 记录在同一个本地事务提交，再由后台发布器重试投递。数据库回滚时两条写入一起回滚。发布成功到标记已发送之间仍可能中断，因此消费端仍需去重。应用还要监控待发送积压和最老记录年龄，明确失败后的重放办法。[AWS 关于事务型发件箱的说明](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

### 身份与采集范围

登录后的用户用稳定内部 ID。登录前的行为确有分析需要时，再引入匿名 ID，并在登录时按工具约定关联；退出时重置客户端身份，防止共享设备上的下一位用户继承前任的上下文。B2B 事件还要记录事发时的工作区，同一用户可能在多个工作区操作。[PostHog 匿名与已识别事件文档](https://posthog.com/docs/data/anonymous-vs-identified-events)

导出事件通常只需要格式、入口和受控失败分类。报表名、文件内容、下载 URL、自由文本、邮箱和访问令牌应留在采集范围外。自动采集和会话回放也要单独检查 DOM、表单、URL 查询参数及遮罩效果。使用内部 ID 后，仍要限制人员访问、保留周期和下游副本，并把采集开关落实到发送路径和预发测试。

## 把事件变成看板时，先算一遍分母

下面用 PostgreSQL 风格的查询计算「按受理日分组，24 小时内产出的任务比例」。参数 `as_of` 由调度任务传入，代表事件发生时间的可用截止点。实际可用截止点需要结合数据延迟确定，例如当前时间减去预留的迟到缓冲。SQL 用 `job_id` 和工作区做业务去重，假设任务 ID 在工作区内唯一，且事件时间为 `timestamptz`。

```sql
WITH accepted AS (
    SELECT workspace_id, job_id, MIN(occurred_at) AS accepted_at
    FROM analytics_events
    WHERE event_name = 'report_export_accepted'
      AND environment = 'production'
      AND job_id IS NOT NULL
    GROUP BY workspace_id, job_id
),
outcomes AS (
    SELECT a.*,
           EXISTS (
               SELECT 1
               FROM analytics_events e
               WHERE e.environment = 'production'
                 AND e.event_name = 'report_export_succeeded'
                 AND e.workspace_id = a.workspace_id
                 AND e.job_id = a.job_id
                 AND e.occurred_at >= a.accepted_at
                 AND e.occurred_at <= a.accepted_at + INTERVAL '24 hours'
           ) AS succeeded
    FROM accepted a
    WHERE a.accepted_at <= CAST(:as_of AS timestamptz) - INTERVAL '24 hours'
)
SELECT (accepted_at AT TIME ZONE 'Asia/Shanghai')::date AS accepted_day,
       COUNT(*) AS accepted_jobs,
       COUNT(*) FILTER (WHERE succeeded) AS succeeded_jobs,
       ROUND(AVG(succeeded::int)::numeric, 4) AS success_rate
FROM outcomes
GROUP BY 1
ORDER BY 1;
```

实际表里的 `job_id` 可以由事件属性展开。今天的任务可能还在跑，所以查询先排除观察期未满的任务。靠近截止点的受理日可能只有部分时段已经成熟，日趋势发布时应标注该日未完整，或者仅发布成熟的整日。跨零点成功的任务归回受理日，全天失败的任务成功率为零，没有受理任务的日期可显示为空。晚到事件可能改写历史日，按延迟情况回算近期分区。

用户漏斗换成用户 ID，按顺序和时间窗口匹配。以曝光算 Web 入口转化时，限定对应的入口与产品范围，把 API 导出留给单独的渠道口径。要看功能是否值得继续投入，还可以观察首次成功后一周是否再次成功，同时比较用户自然的工作节奏。每月导一次账单的功能，用七天留存很容易低估价值。

灰度和 A/B 实验还要明确分组单位及曝光时点。开关返回某个变体、用户真正接触到变体、用户最后完成导出，是不同阶段。实验主分析按预先设计的分组和纳入规则执行，触达漏斗可以辅助诊断。只比较最后选择使用功能的人，会把用户自身的意愿混进效果。

## 多团队怎样维护事件定义

### GitLab 把事件定义和责任交给功能团队

GitLab 的 Internal Events 是统一的产品使用采集机制。它提供事件和指标定义的工具与文档，数据采集团队维护公共能力，各工程团队负责创建和维护领域事件。这个分工适合多团队并行开发：平台团队维护校验和发布路径，懂功能的人负责解释触发条件与业务含义。[GitLab 内部埋点指南](https://docs.gitlab.com/development/internal_analytics/internal_event_instrumentation/) · [GitLab 团队手册](https://handbook.gitlab.com/handbook/engineering/data-engineering/analytics/analytics-instrumentation/)

小团队也能照此分工。产品负责说明决策和入组规则，研发负责触发时点和数据源，分析负责人负责看板口径与验收。一个人可以身兼数职，事件仍要有明确归属，方便六个月后查找。

### Snowplow 把契约和失败记录放进数据链路

Snowplow 的数据结构 schema 用于检查事件形状，事件规范（event specification）可以进一步描述如何实现、应附带哪些上下文。按其文档，事件规范验证失败时会附上错误信息，默认情况下这类事件仍可进入下游。团队需要明确哪些数据进入报表、哪些留给排查。[Snowplow 的 schema 文档](https://docs.snowplow.io/docs/fundamentals/schemas/) · [事件规范验证文档](https://docs.snowplow.io/docs/event-studio/tracking-plans/event-specification-validation/)

同一做法可以用在轻量实现中。新字段先做兼容性检查，接收端统计未知事件、字段缺失和枚举越界。schema 发现得了 `format` 被传成数字，界面尚未出现却发了曝光事件则要靠场景测试和对账发现。

## 上线前验收，上线后对账

![埋点验收从触发到业务对账的三个检查位置](images/index/verification.svg)

*载荷、入库和看板分别检查。服务端结果回到任务表，用同一批任务对账。*

| 场景 | 预期结果 |
| --- | --- |
| 入口不可见或没有权限 | 不发生有效曝光，分母按口径中的资格判断 |
| 正常走完整流程 | 关键事件齐全，请求 ID 能把提交与受理关联起来 |
| 连点、请求超时后自动重试 | 服务端幂等时只生成一个任务，遥测重传不抬高计数 |
| Worker 前两次失败，第三次成功 | 最终结果是成功，中间错误可进入诊断日志 |
| 服务端生成成功，用户关闭页面 | 受理与成功可对账，取文件请求仍可能为零 |
| 共享设备退出并换账号 | 新用户事件不继承上一账号的身份 |
| 跨日成功或事件晚到 | 归入受理队列所在日期，按晚到策略回算 |

开发时先看实际载荷，确认字段和值。预发按场景跑完整链路，去仓库或分析平台查原始事件，核对关联键与基数。灰度后，从任务表挑一批任务 ID，按版本、来源和环境匹配埋点，检查「任务有、事件没有」及反向异常。两边都按任务创建时间、同一观察窗口和同一过滤范围对齐后，差值才有诊断意义。

监控可以从成功事件覆盖率、必填字段缺失率、重复率、到达延迟四项开始。阈值用真实基线来定，样本量小时直接看异常任务清单。发现完成量下降时，同时查任务表和版本分布：任务表稳定且缺失集中在新版本，优先查采集；任务表也出现相同变化，再查产品或系统。

字段只增加可选项时，允许旧端继续上报。字段类型、触发时点或统计语义变更时，创建新版本，协调看板切换和旧版本退役。若迁移期同时上报，合并视图按同一业务键和语义去重；如果老口径曾把「链接签发」算作下载，新口径记录的是文件请求，两段序列需要标出断点。历史数据只能从确有记录的业务源回填，无法从任务成功反推出曾经的按钮曝光。

### 看板数字错了，从哪里开始查

| 表现 | 第一份对照 | 常见原因 |
| --- | --- | --- |
| 曝光涨了一倍，提交持平 | 按页面访问 ID 和入口数事件，切发布版本 | 新组件装了两次观察器，路由重进时没清理 |
| 点击很多，受理突然变少 | 用 `request_id` 对齐提交和 API 请求，查响应分类 | 客户端请求失败、权限拒绝、重试未复用请求键 |
| 任务表成功数稳定，平台成功数下降 | 从成功任务反查 outbox，再查平台接收日志 | 发布积压、字段拒绝或筛选漏掉新版本 |
| 昨天的成功率今天变了 | 比较两次查询的截止点、归属时区和晚到事件 | 昨天的队列未成熟，或平台回补了旧事件 |
| 总体采用率上涨，各套餐却都下降 | 同时报各套餐的分子、分母与权重 | 新用户流入了采用率原本较高的套餐 |

任务结果重复时，先按 `event_id` 判断是否重复投递，再按工作区、任务和状态检查上游是否重复生成。数据缺失时，从权威源逐层找第一处消失的位置。这样能把业务故障、采集故障和报表口径变化分开定位。

### 从旧事件迁移时保留一段可对照的时间

先找依赖旧事件的看板、告警和实验，把新旧触发条件放在一起评审。在有限范围内并行采集或跑两套查询，按同一批请求或任务逐条对照。差异有三类常见来源：旧端覆盖范围不同、新定义改变计数规则、实现确有漏报。举例来说，下载请求比链接签发少是口径变化，某个浏览器的新事件始终是零则值得查采集。

完成切换前，在看板注明新口径生效日期、可回填范围和负责人。旧事件等依赖迁完再退役。迁移期间如果两条事件描述同一事实，可在统一模型中按业务键合并；两条事件的事实不同，就分别保存历史序列。

## 工具怎么选，什么时候需要升级

| 现有条件 | 可以从哪里开始 | 何时升级 |
| --- | --- | --- |
| 单一 Web 产品，已有业务数据库 | 业务表做成功对账，接一套产品分析 SDK 看行为 | 多端身份或关键指标频繁跨数据源 |
| B2B SaaS，已有数据仓库 | 前端事件与业务表汇入仓库，用 SQL 维护用户和工作区口径 | 事件变更跨团队，靠人工评审已难控错 |
| 多产品、多端、多团队 | 共用事件目录与 schema，采集、入库和看板各有负责人 | 发布积压、晚到或重放开始影响核心决策时，建设交付监控 |

评估产品分析工具时，挑一个真实的试点功能跑一周。用同一账户完成一次匿名访问、登录、切换工作区和服务端成功事件，确认系统能够按预期归并。再试验导出原始事件、重放一批样本、排除测试账号、查看原始载荷与删除数据。费用按预期事件量和实际用法估算，尤其留意自动采集、保留时长和导出成本。

功能埋点数据还可以与日志、指标和审计记录互补。点击后报错时，用请求 ID 从产品事件跳到服务端日志，查清哪一步失败。计费和审计则优先使用具备相应完整性与访问控制的业务记录。浏览器可以丢一条点击事件，账单仍应由已确认的业务事实生成。

## 第一个迭代可以交付什么

给一个功能补埋点，可以从一页埋点表、一张看板和一组可重跑的验收场景开始。以本例来说，服务端任务表足以先回答产出是否稳定。前端只需补曝光和提交，等产品确实要判断用户是否拿到文件时，再接入下载服务的记录。后续增加维度时，每一项都应该关联到一次需要做的判断。

一次埋点交付完成的标志，是面对一张漏斗，团队能指出每一步记录的是谁、在什么时候发生了什么，并能抽样把这条记录追到对应的产品动作或业务状态。
