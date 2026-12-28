---
title: "OAuth 2.0 详解：从账号密码、个人 Token 到第三方应用授权"
description: "销售甲问 AI 上周出了多少货，为什么只读 Token 也可能让他看到乙的数据？用三票出货跑通 OAuth 授权码与 PKCE，讲清个人令牌、账号绑定、MCP 授权和数据隔离。"
date: 2026-12-28T17:35:00+08:00
slug: oauth2-delegated-access
image: images/index/index.svg
categories:
    - 工程实践
tags:
    - 软件架构
    - DevOps 与平台
draft: false
---

“上周出了多少货？”

上周一共三票。销售甲出了 3 箱和 5 箱，销售乙出了 12 箱。两人都在用同一个 AI 助手，都没在问题里说“只查我自己的”。如果规定销售只能看自己的订单，主管可以看全组，那么这句话就有三个正确答案。甲应该看到 8 箱，乙看到 12 箱，主管看到 20 箱。

现在给助手一个能读全公司的账号，关掉所有写入权限。甲再问一遍，助手很可能回答 20 箱。整个过程没改过一条记录，数据已经越界了。

**只读限制了能做什么。要决定能读哪几条记录，服务端还得认出这次调用代表谁，再查这个人现在的权限。** 下面用这个例子，从网页登录讲到 GitHub 式个人令牌，再用一份可以在本机运行的 Python 程序，看看 OAuth 2.0 授权以后到底发生了什么。

## 一、我有出货系统的账号密码，为什么还要做授权？

假设出货系统和 AI 助手由两家公司维护，账号互不相通。你自己打开出货系统，在登录页输入账号、密码和验证码。登录成功后，浏览器带着网站设置的 Cookie 请求报表，网站据此找到你的登录会话。

如果把这套操作搬进助手，助手就需要保管你的密码或一个能代表你登录的会话。过几天会话失效，要重新登录。遇到手机确认，你还得回来操作。更麻烦的是，你想让助手只读出货记录，网页登录后的账号却可能同时有导出合同、修改客户的权限。

你需要的是一项可以单独停止的授权。即使明天停用助手，你仍然能登录出货网站，同事的连接也不受影响。OAuth 2.0 给这类委托访问定义了交互方式。[OAuth 安全最佳实践 RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html#section-2.4) 已明确禁止使用让应用收集用户密码去换令牌的密码授权模式。

如果对方只有网页登录，先问他们是否支持个人令牌或者 OAuth。仅凭已有的用户名和密码，调用方无法自行签发一枚对方认可的访问令牌。

## 二、请求头里都写着 Bearer，里面装的是什么？

开发时常把几个不同层面的问题混在一起。比如，能不能把 JWT 放进 Cookie？可以。前者描述数据的格式，后者负责浏览器如何保存和发送它。

| 名称 | 在这次查询里负责什么 | 需要留意什么 |
| --- | --- | --- |
| Cookie | 浏览器按网站规则保存、发送的一小段数据 | 可能包含会话标识，也可能只记录语言偏好 |
| Session | 网站记住一次登录的会话 | 会话过期、退出登录由网站管理 |
| API Key | 服务商发给调用方的一项凭据 | 可能对应项目、应用或账号，要查服务商的定义 |
| PAT | 个人访问令牌，用户在原系统创建并交给工具使用 | 能访问哪些资源、能用多久，由原系统限制 |
| Access Token | 访问令牌，调用 API 时出示 | 要核对发给谁用、允许什么操作、是否有效 |
| JWT | 一种可以表达签发者、主体、有效期等信息的格式 | 访问令牌也可以只是一串随机字符。能解码 JWT 不代表验证通过 |

看到下面这行，只能看出调用方用 Bearer 方式提交了凭据。

```http
Authorization: Bearer <token>
```

[Bearer 的含义](https://www.rfc-editor.org/rfc/rfc6750.html#section-1.2)是持有者凭令牌就能使用对应权限。用 HTTPS 传输，日志里屏蔽请求头，也别把令牌或会话 ID 拼进 URL。排查问题时给对方请求编号就够了。

![共享应用令牌、个人 PAT 和用户委托 OAuth 分别对应的调用身份](images/index/identity.svg)

*只看请求头的写法，分不出这次调用代表一个应用，还是某个员工。要看签发记录和服务端的验证结果。*

## 三、能像 GitHub 一样，给我一枚只读 Token 吗？

可以先看 [GitHub 的细粒度个人访问令牌](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)。创建时可以选择资源所有者、指定仓库、设置到期时间，再给所需操作授予相应权限。令牌仍然受创建者本人的权限约束。

把这个设计搬到出货系统里，可以让甲在个人中心创建一枚叫“我的报表助手”的令牌，权限只勾选 `shipments:read`，有效期选 30 天。甲把它填到助手的安全连接设置里。乙也走一遍，得到自己的一枚。这里的 30 天是示例策略。

如果你负责实现个人令牌，至少要做好以下三步。

1. **签发时绑定人。** 用服务端已验证的登录会话确定员工 ID。用安全随机数生成令牌，原文只展示一次。签发端保存可检索的令牌摘要、所属用户、权限、到期时间和撤销状态。需要回传原文的助手端则用密钥管理服务加密保管。
2. **查询时检查人。** 用令牌找到签发记录，检查状态和读权限，再查员工今天能看的数据。甲从华东调到华南，旧令牌不能继续给他华东权限。
3. **停用时能找到具体连接。** 个人中心展示名称、最近使用时间和到期时间。甲可以只撤销“我的报表助手”，保留自己另一个报表脚本的令牌。

这适合个人脚本和小范围试用。推广给整个销售团队，就得处理几十个人复制、保管、更新令牌的问题。更不能让主管创建一枚 PAT 发给所有销售。那样服务端每次认出的都是主管。

## 四、OAuth 2.0 让用户在原系统里点一次同意

如果你点过第三方工具里的「连接 GitHub」，跳到 GitHub 核对应用和所需权限，同意后又回到工具，就走过类似的[网页授权流程](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps#web-application-flow)。工具能从回调继续完成授权，省去了用户手动创建和粘贴 PAT 的步骤。

换成助手里的「连接出货系统」，浏览器跳到出货网站。网站先让甲确认当前账号，再问他是否允许这个助手读取自己有权查看的历史出货。甲点同意后回到助手，连接成功。乙在自己的助手账号里完成同样的操作。

这就是 [OAuth 2.0 的四个角色](https://www.rfc-editor.org/rfc/rfc6749.html#section-1.1)在一次业务接入里的分工。

| 协议角色 | 例子 | 负责的决定 |
| --- | --- | --- |
| 资源所有者 Resource Owner | 员工甲 | 是否同意助手在允许范围内代查 |
| 客户端 Client | AI 助手 | 发起连接，为当前用户取回并保存令牌 |
| 授权服务器 Authorization Server | 出货系统的授权服务 | 核实账号、记录同意、签发令牌 |
| 资源服务器 Resource Server | 出货查询 API 或 MCP 服务 | 验证令牌，执行实际数据权限 |

出货团队可以把后两个角色部署在同一个应用里。两个公司也无需先合并员工账号库。助手只要把自己的用户与这次外部授权正确关联起来。

## 五、授权码和 PKCE 是怎么配合的？

先看一遍有后端的助手如何接入。图里的浏览器负责两次跳转，中间的登录和确认都在出货系统完成。

![浏览器跳转拿授权码，助手后端用授权码和 PKCE 校验值换访问令牌，再请求出货 API](images/index/code-flow.svg)

*浏览器带回的一次性授权码只能用来换令牌。后续查报表时用访问令牌。*

### 注册客户端，约定回调地址

出货团队给助手登记一个 `client_id`，例如 `assistant-web`，再登记允许接收授权结果的完整地址 `https://assistant.example.com/callback`。正式环境要精确匹配回调地址。回调地址不合法时，应留在授权服务报错。

能在后端保守密钥的客户端称为机密客户端，换令牌时还要按注册方式证明自身身份。安装在用户设备上的公开客户端无法保守一份所有安装包共用的密钥。两种客户端都可以使用 PKCE。

### 第一次跳转，带上 state 和挑战值

助手为本次连接生成 `state` 和 `code_verifier`。前者用来找回这次请求，后者是一次性校验值。助手保存原始校验值，只把按 S256 方法计算的挑战值 `code_challenge` 放进授权请求。下面是解码后便于阅读的参数，实际用 OAuth 客户端库拼出 URL。

```text
GET https://auth.example.com/authorize
  response_type=code
  client_id=assistant-web
  redirect_uri=https://assistant.example.com/callback
  scope=shipments:read
  resource=https://ship.example.com/api
  state=<本次连接的随机值>
  code_challenge=<本次挑战值>
  code_challenge_method=S256
```

`scope` 说的是想读取出货数据。`resource` 指定准备访问哪个服务，它来自 [RFC 8707](https://www.rfc-editor.org/rfc/rfc8707.html)，接入普通 API 时需先确认对方支持。助手把这次请求与当前用户、登录会话、预期签发方、回调地址和校验值一起短期保存。

### 第二次跳转，带回授权码

甲在原网站确认授权后，浏览器回到助手，地址大致如下。

```text
https://assistant.example.com/callback?code=<一次性授权码>&state=<原值>
```

助手要确认发起连接的仍是当前用户、请求未过期、state 匹配，按签发方约定检查回调来源，并一次性消费这份连接记录。甲拒绝时会收到类似 `error=access_denied` 的结果，助手应保持未连接状态。

### 后端换令牌，为什么还要多传一个校验值？

这里假设机密客户端按约定使用 HTTP Basic 做客户端认证。用的是应用自己的凭据，员工密码只在出货系统的登录页输入。表单值需要按表单规范编码。

```http
POST /token HTTP/1.1
Host: auth.example.com
Authorization: Basic <客户端认证信息>
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code&code=<code>&redirect_uri=https%3A%2F%2Fassistant.example.com%2Fcallback&code_verifier=<原始校验值>&resource=https%3A%2F%2Fship.example.com%2Fapi
```

授权服务检查这份授权码是否在有效期内、有没有用过、客户端和回调地址能否对应，再用收到的校验值重新计算挑战值。结果要与授权时保存的一致。这一步叫 [PKCE](https://www.rfc-editor.org/rfc/rfc7636.html)。即使另一方意外拿到回调里的 code，缺少这次连接独有的校验值，也无法完成这次兑换。

校验通过，授权服务消费授权码，把访问令牌发给助手。后端要按当前用户保存，不能只用 `client_id` 当缓存键。甲和乙使用的是同一个客户端，这样存会让后登录的人覆盖前一个人的令牌。

## 六、令牌过期、员工调岗和断开连接，分别怎么办？

假设令牌端点返回下面的模拟结果。`expires_in` 的单位是秒，这枚访问令牌可以使用 15 分钟。是否同时发放刷新令牌由授权服务的策略决定。

```json
{
  "access_token": "<访问令牌>",
  "token_type": "Bearer",
  "expires_in": 900,
  "scope": "shipments:read",
  "refresh_token": "<刷新令牌>"
}
```

**访问令牌过期。** 如果有 Refresh Token，助手后端向授权服务的令牌端点提交 `grant_type=refresh_token` 和刷新令牌，按要求认证客户端。刷新令牌只交给授权服务。若发生令牌轮换，同一连接串行刷新，成功后把新旧凭据一次性替换，避免两个并发请求重复使用旧值。如果收到 `invalid_grant`，停止重试，请用户重新连接。没有刷新令牌时，重新走授权流程。

**员工调岗。** 令牌可能还有 14 分钟才过期，业务权限却已经变化。出货系统应按当前员工授权查数据。如果把部门列表直接写进令牌，直到过期都照旧使用，就得接受这段时间的延迟。需要立即生效的业务要在查询时检查权限服务，或者有可靠的权限变更通知和缓存失效机制。

**员工点击断开。** 助手立即停止使用连接，按对方的[撤销接口](https://www.rfc-editor.org/rfc/rfc7009.html)撤销刷新令牌，确认关联的访问令牌是否也会失效，必要时分别撤销。只删本地记录不能保证远端令牌失效。若 API 仅离线验证 JWT 签名，也要约定如何获知提前撤销，或者明确说明最长等待时间。

## 七、OAuth、OIDC 和单点登录各解决哪一步？

把两个按钮摆在一起就容易分清了。

- **用公司账号登录助手。** 助手需要知道谁在登录。可以使用 [OpenID Connect（OIDC）](https://openid.net/specs/openid-connect-core-1_0.html)，验证身份平台发给这个客户端的 ID Token，再建立助手自己的登录会话。
- **连接我的出货账号。** 助手需要拿到代查出货的权限。用 OAuth 请求发给出货服务的 Access Token。把第一个按钮拿到的 ID Token 填进查询请求，收件人和用途都对不上。

如果两个系统恰好共用一个身份中心，单点登录（SSO）可能让第二次跳转省掉输入密码这一步。助手能否代查、要不要员工确认，仍由授权策略决定。已有统一身份中心的团队可以接着看[示例应用接入 Keycloak 的登录流程]({{< relref "post/工程实践/03-DevOps 与平台/示例应用接入 Keycloak 单点登录实战/index.md" >}})。

保存连接时，我会用“组织 + 助手用户 ID + 连接 ID”定位凭据，并保存对应的签发方和目标资源。如果对方提供可验证的外部账号标识，再把它与连接绑定。不要把邮箱当成跨公司的永久主键，也别假设一串不透明的 Access Token 一定能从客户端解析出员工 ID。

## 八、用 Python 跑一个最小授权服务器

先下载 [oauth_demo.py](oauth_demo.py)，在文件所在目录运行下面的命令。示例使用 Python 3.12 和 OAuthLib 3.3.1。安装了 uv 的话，首次运行会自动获取脚本声明的依赖。

```bash
uv run --script oauth_demo.py
```

没有 uv 也可以在独立的 Python 虚拟环境里执行。

```bash
python -m pip install oauthlib==3.3.1
python oauth_demo.py
```

这份程序把客户端、授权服务和出货 API 放在一个进程里，直接传递协议请求和响应。它实际执行了授权码签发、回调 state 校验、PKCE 校验、换令牌和数据查询。为了不用搭网站，程序模拟了员工已经登录并同意授权，选用一个预先登记的公开客户端，不发刷新令牌。它不监听端口，也不会连接真实的出货系统。

### 先看结果，再读代码

```text
甲查全部 200 8 箱
乙查全部 200 12 箱
主管查全部 200 20 箱
甲指定乙 403 拒绝
主管指定乙 200 12 箱
主管调岗后 200 8 箱
撤销甲的令牌后 401 拒绝
```

程序里的 200、401 和 403 用来模拟接口状态。可以先读最后的 `check` 调用，再沿 `connect` 往上看。下面三个位置分别对应协议处理、凭据存储和业务查询。

| 文件里的位置 | 框架处理什么 | 接入方提供什么 |
| --- | --- | --- |
| `connect` | 构造授权请求，校验回调状态，处理令牌请求 | 哪次连接、哪个客户端、哪个资源 |
| `Registry` | [OAuthLib](https://oauthlib.readthedocs.io/en/latest/oauth2/server.html) 在授权与兑换过程中调用校验函数 | 注册信息、允许的权限、授权码存取、用户与令牌的对应关系 |
| `query` | 此处是业务应用自己的代码 | 根据令牌找到员工，取当前可见范围，再做汇总 |

授权服务器要把登录结果和一次性授权码绑定。示例里的这段代码记录了换令牌时需要核对的信息。

```python
def save_authorization_code(self, client_id, code, request):
    self.codes[code["code"]] = SimpleNamespace(
        client=client_id, redirect=request.redirect_uri, user=request.user,
        scopes=request.scopes, challenge=request.code_challenge,
        expires=time.monotonic() + 60,
    )
```

这里的 `request.user` 来自模拟的登录结果。真实网站要从服务端已验证的会话取用户，不能从授权页面隐藏字段里读一个员工编号就信任它。代码只接收一个固定资源和 S256。若同一客户端能申请多个资源，还要保存该次授权核准的资源，兑换时核对。

### 从实验接到真实网站

出货团队已有身份平台时，先看它能否签发面向出货 API 的令牌，通常只需登记客户端、资源和权限，再给 API 装上相应的验证中间件。要接已有的自建登录页，可以按下面三个位置对照框架。

1. `/authorize` 收到请求，先调用框架校验登记信息和回调地址，再跳到原有登录页。登录成功后恢复服务端保存的授权请求，显示应用名、当前账号和权限。用户提交受防伪保护的同意表单后，才调用 `create_authorization_response`。
2. `/token` 交给框架验证客户端、授权码和 PKCE。示例用字典顺序处理请求，生产环境需要在并发下保证同一授权码至多成功兑换一次。使用成熟授权服务器提供的持久化、事务及撤销机制。
3. `/api` 独立验证访问令牌。对不透明令牌，资源服务用自己的身份调用受保护的[令牌内省接口](https://www.rfc-editor.org/rfc/rfc7662.html)，确认仍有效、属于目标资源、带有所需权限且能定位员工。对 [JWT 访问令牌](https://www.rfc-editor.org/rfc/rfc9068.html)，使用可信配置验证签名、允许的算法、签发方、受众和有效期。

实验里的内存字典随进程退出清空。它没有生产级密钥保管、并发存储、真实登录页或审计设施，不适合直接部署。

## 九、把出货查询接到 MCP，还需要加什么？

前面调用的是普通 API。换成远程 MCP，也可以让同一个出货团队提供服务，员工仍在原系统登录。区别在于，一个通用 MCP 客户端需要先知道去哪里申请授权、令牌要发给哪个资源。

下面采用 [MCP 2026-07-28 的 HTTP 授权规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)。这个版本对授权流程采用 OAuth 2.1 的安全要求。假定双方已预先注册客户端，MCP 的完整资源地址为 `https://ship.example.com/mcp`。

### 第一次请求，服务端告诉客户端去哪里找授权信息

```http
HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer resource_metadata="https://ship.example.com/.well-known/oauth-protected-resource/mcp", scope="shipments:read"
```

客户端读取这里指向的[受保护资源元数据](https://www.rfc-editor.org/rfc/rfc9728.html)。示例响应如下。

```json
{
  "resource": "https://ship.example.com/mcp",
  "authorization_servers": ["https://auth.example.com"],
  "scopes_supported": ["shipments:read"]
}
```

客户端核对目标资源，按可信策略选择授权服务器，从其元数据取得授权和换令牌地址，确认支持 PKCE。跳转前保存验证过的 `issuer`。回调如果带 `iss` 就要与保存值精确匹配，若服务端声明支持该参数却没有返回，也要拒绝。确认通过后才能发出授权码。

### 把令牌发给正确的服务

第五节普通 API 的地址以 `/api` 结尾。现在授权请求和换令牌请求都要指定 `resource=https://ship.example.com/mcp`。每次受保护的 HTTP 请求都由 MCP 客户端带上对应访问令牌。只有查询条件交给模型生成。

如果 MCP 后面还有独立的出货 API，MCP 应另行取得该 API 接受的凭据，并保留用户权限边界。不要把发给 MCP 的访问令牌原样转发下去。具体的 HTTP 报文、下游换令牌和多租户校验，见[《MCP 详解》第七节]({{< relref "post/Agent 工程/04-可观测与协议/MCP 详解：从协议原理到 Server 开发实战/index.md#七内部-mcp-怎么鉴权要传-user-token-吗" >}})。

原接口如果要求每次提交 `userEmail`，过渡期可以由可信后端填入，服务端和令牌绑定的员工目录记录核对。等新工具定义上线，审计邮箱直接查目录。邮箱属于哪个域名，只回答了格式和组织范围的问题，不能证明发起查询的是邮箱本人。

## 十、销售甲不传 sales，能不能看到乙的出货量？

回到开头那三票数据。调用文档里如果写着“省略 `sales` 时不限制销售”，这里的“不限制”应该只针对用户主动填写的筛选条件。服务端必须保留自己的权限条件。

![三票出货按员工范围分别汇总，甲得到八箱、乙十二箱、主管二十箱](images/index/scope.svg)

*三人都具备 shipments:read。决定结果差异的是参与求和的记录。*

在示例里，确认令牌和读取权限后，查询只剩四行核心逻辑。

```python
allowed = GRANTS[identity.user]
wanted = allowed if sales is None else set(sales)
if not wanted <= allowed:
    return 403, None
return 200, sum(boxes for owner, boxes in ROWS if owner in wanted)
```

`wanted <= allowed` 是 Python 的集合包含判断。甲可以查 A，主管可以查 A 和 B。甲省略筛选条件时默认查 A。甲显式指定 B，或者同时指定 A、B，示例都会拒绝整次请求。这样甲就不会把一个不完整的结果当成全组报表。实际产品也可以约定取交集，前提是明确告诉调用方统计范围。

真实数据库里，应该让权限条件在聚合前生效。下面只演示省略 `sales`、每票归属一名销售的情况。员工 ID 和组织 ID 来自可信会话，时间区间由后端参数化绑定。

```sql
SELECT COALESCE(SUM(s.boxes), 0) AS total_boxes
FROM shipments AS s
WHERE s.tenant_id = :tenant_id
  AND s.shipped_at >= :start_time
  AND s.shipped_at < :end_time
  AND EXISTS (
    SELECT 1 FROM employee_sales_access AS a
    WHERE a.tenant_id = s.tenant_id
      AND a.employee_id = :employee_id
      AND a.sales_code = s.sales_code
  )
```

`EXISTS` 只检查是否有权限记录。即使主管通过两个岗位拿到同一个销售编码的权限，也不会因为关联出两行而把一票货加两次。若一票可以归属多个销售，必须先约定按整票还是按分摊数统计，哪些销售字段可以展示。这是业务口径，OAuth 无法代替团队做决定。

最后再查几种容易遗漏的情况。

| 试一下 | 应该看到的行为 |
| --- | --- |
| 甲按客户简称搜索，出现重名 | 候选名单也只包含甲可以看的客户 |
| 甲查明细、总条数、分组汇总 | 三处从同一组获准记录计算，甲只有两票、共 8 箱 |
| 主管先查全组，甲马上问同一个问题 | 缓存不能把主管的 20 箱返回给甲 |
| 主管翻到第二页前被撤掉部分权限 | 下一页复核权限，发现范围变化时中止或重新查询，避免混算 |

## 十一、接一个新系统，先问对方哪三个问题？

**第一，这份凭据代表谁？** 要是答复只有“接口支持 Bearer Token”，继续确认它属于整个应用、某个员工，还是员工授予某个应用的权限。

**第二，不传筛选条件时，谁来限定可见范围？** 请对方用两个权限不同的测试账号，分别查一次明细和汇总。再让甲显式查询乙。响应里能否拿到不该看的数据，比权限配置页上有没有勾选“只读”更能说明问题。

**第三，停用以后多久生效？** 分开问员工调岗、个人断开、令牌过期三个场景。它们可能由不同系统处理。

| 真实需求 | 优先考虑 | 前提 |
| --- | --- | --- |
| 我写脚本查自己的报表 | 有期限、能撤销的个人 PAT | 只给所需资源和读权限，使用人独立保管 |
| 每名员工把自己的账号连接给 AI | OAuth 授权码 + PKCE | 对方能签发面向目标服务的用户令牌，并执行业务权限 |
| 每晚固定生成一份部门报表 | 独立服务账号，按需用 Client Credentials | 任务有明确的固定范围，结果分发也受控 |
| 对方只提供共享令牌 | 限定在所有使用者都有权看的共同数据内 | 要区分员工时，补上可信用户授权及权限校验后再开放 |

如果只能选一条用例做演示，我会让销售甲和主管在各自的账号里输入完全相同的“上周出了多少货？”。助手不需要追问姓名，也无需模型猜测岗位。甲得到 8 箱，主管得到 20 箱，每个数字都能回到本人有权查看的那几票明细。
