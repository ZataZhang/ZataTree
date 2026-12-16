---
title: "Casdoor 和 Keycloak 怎么选？从手机号登录到多应用权限"
description: "面向从零接入登录的新应用，对比 Casdoor 和 Keycloak 的短信与微信登录、页面定制、账号管理、授权模型和自托管成本，并给出可复用的试接清单。"
date: 2026-12-09T00:00:00+08:00
slug: casdoor-vs-keycloak
image: images/index/index.svg
categories:
    - 工程实践
tags:
    - 软件架构
    - DevOps 与平台
draft: false
---

一个面向国内用户的新应用，第一版可能只需要手机号验证码登录和一个可换 Logo 的页面。等运营后台、第二个应用或微信小程序上线，又会遇到另外几个问题：同一个人怎么共用账号，普通用户能不能进后台，换手机号以后订单还在不在。用这些真实任务比较 Casdoor 和 Keycloak，比逐项勾选协议更容易看出差别。

如果首发就要**短信验证码、微信登录和品牌化页面**，Casdoor 值得先试，常用入口和国内短信供应商已有配置项。如果第一阶段更看重企业目录、多应用角色、自定义认证步骤，Keycloak 值得先试。以下按两者的自托管方案比较，结论来自官方文档和项目资料，性能与运维成本需要在目标环境中验证。

## 先看手机号登录的工作量

![Casdoor 和 Keycloak 实现手机号验证码登录的接入差异](images/index/phone-login.svg)

| 要交付的功能 | Casdoor | Keycloak |
|---|---|---|
| 手机号 + 短信验证码 | 可开启验证码登录，配置阿里云短信、号码认证服务、腾讯云短信等 Provider | 用 Authentication SPI 将手机号表单、发码、验码和用户匹配加入 Browser Flow |
| 微信登录 | 有微信 OAuth Provider，Web 扫码与小程序分别验证具体接入方式和账号关联 | 可通过支持标准协议的身份代理接入，或实现相应身份源适配 |
| 登录页品牌化 | 应用设置支持 Logo、Favicon、背景、主题、CSS 和部分自定义 HTML | 通过 Theme 定制样式、图片、语言和 FreeMarker 模板，可随应用镜像部署 |
| 额外校验步骤 | 优先使用应用、Provider 和组织已有的配置项，超出这些选项时要评估扩展或维护前端改动 | 可用 Flow、条件和自定义 Authenticator 表达更复杂的步骤，同时要维护扩展与版本兼容 |

[Casdoor 登录方式](https://casdoor.ai/docs/application/signin-methods/)，[短信供应商](https://casdoor.ai/uk/docs/provider/sms/overview/)，[OAuth Provider](https://casdoor.ai/docs/provider/oauth/overview/)，[页面定制](https://casdoor.ai/docs/application/ui-customization/)，[Keycloak 扩展与主题](https://www.keycloak.org/docs/latest/server_development/index.html)，[Keycloak 身份代理](https://www.keycloak.org/docs/latest/server_admin/)

Casdoor 的优势是把常见流程做成了选项。比如为应用开启验证码登录，再关联配置好的短信 Provider。是否允许未注册手机号在第一次验证后开户，要单独核对对应配置。国内短信仍有通道费用，签名和模板怎么申请取决于服务商和所选产品。手机 Web、原生 App 的运营商一键登录、微信小程序授权手机号是不同的接入流程，需要按实际终端和目标版本验收。 [Casdoor 登录方式](https://casdoor.ai/docs/application/signin-methods/)，[阿里云号码认证](https://help.aliyun.com/zh/pnvs/use-cases/best-practices-for-user-authentication)

Keycloak 的内置 OTP 表单用于验证基于共享密钥生成的动态口令。要交付短信验证码登录，扩展还得决定首次来访是否开户、手机号如何唯一绑定、验证码通过后登录哪个用户。自由度带来的成本主要是实现、测试与版本升级。即便短信平台代发代验，产品侧也要明确发送限流、验证失败后的行为和换绑策略。 [Keycloak Authentication SPI](https://www.keycloak.org/docs/latest/server_development/index.html#_auth_spi)，[阿里云短信防盗刷](https://help.aliyun.com/zh/sms/user-guide/verification-code-scams-and-message-flooding-1)

## 应用变多以后，账号怎么组织

![身份中心、登录方式与应用权限的职责关系](images/index/identity-model.svg)

Keycloak 常见的组织方式是一个 Realm 管理一组需要共享身份的用户，每个接入应用配置一个 Client。Realm Role 可以表达跨应用角色，Client Role 可以表达某个应用的角色，Group 可以用来批量分配角色。已有 LDAP 或 Active Directory 时，可以先验证用户联邦、组映射和停用后的会话行为，再决定如何接入内部应用。 [Keycloak 管理文档](https://www.keycloak.org/docs/latest/server_admin/)

Casdoor 用 Organization 管理用户和组织设置，用 Application 管登录方式、Provider 和应用接入。应用可配置为共享。授权能力建立在 Casbin 上，可以配置角色、权限模型和策略，由应用查询或执行需要的授权判断。若产品需要让客户管理员自助管理自己公司的成员，建议用两个测试组织验证成员可见范围、跨组织应用行为和授权结果。 [Casdoor 组织](https://casdoor.ai/docs/organization/overview/)，[应用设置](https://casdoor.ai/docs/application/terminology/)，[Casdoor 项目说明](https://github.com/casdoor/casdoor)

例如一个人同时使用会员站和运营后台，可以共用身份中心，后台入口仍需显式授权。具体到某笔订单能否退款，应用还要检查订单归属和当前角色。在业务库用自己的 `user_id` 关联订单和项目，通过 `iss` + `sub` 映射外部身份，能降低换手机号、增加微信入口或以后更换身份中心时的影响。切换身份中心后要经过明确的账号关联或迁移，原有的标识映射需要同步处理。 [OIDC 用户标识规则](https://openid.net/specs/openid-connect-core-1_0.html#ClaimStability)

## 自托管成本分别花在哪里

**Casdoor 的投入集中在配置、版本边界和登录渠道。** 登录页品牌化与常见 Provider 可以从管理界面入手，减少首版开发。需要深度重排表单或改动交互时，要核对 CSS、HTML 与登录项配置能否覆盖设计。项目采用 Apache 2.0 与商业代码分开授权的方式，采购前按目标版本核对功能和许可，尤其是本机号码一键登录等容易与短信验证码混淆的能力。 [Casdoor UI 定制](https://casdoor.ai/docs/application/ui-customization/)，[许可说明](https://github.com/casdoor/casdoor/blob/master/LICENSE)，[微信与一键登录说明](https://casdoor.cn/wechat)

Keycloak 的投入集中在身份模型和自定义扩展。 官方文档覆盖用户联邦、权限和多种高可用拓扑。对于有明确容灾指标的团队，可以直接按官方架构核对数据库、缓存和故障转移要求。采用自定义认证插件或主题时，要让它们随发布走版本管理，并在升级前回归测试登录、注册、换绑与退出。 [Keycloak 高可用架构](https://www.keycloak.org/high-availability/introduction)，[Keycloak 升级指南](https://www.keycloak.org/docs/latest/upgrading/index.html)

两者的部署都要用目标环境验证数据库备份恢复、实例重启后的会话行为、短信通道故障和密钥处理。容量评估可以模拟普通登录、发码峰值和令牌刷新，记录响应时间与失败率。试装成功只能覆盖安装这一步。 [Casdoor 安装文档](https://casdoor.ai/docs/basic/server-installation/)，[Keycloak 生产配置](https://www.keycloak.org/server/configuration-production)

## 用同一个应用试接，怎么判断

![身份平台试接的三项验收任务](images/index/evaluation.svg)

| 试接任务 | 通过条件 |
|---|---|
| 手机号首次登录 | 能按产品规则创建账号或拒绝未知号码。重复使用验证码、达到发送限额、供应商报错时都有明确结果。 |
| 给已有账号绑定微信或更换手机号 | 操作前确认账号所有权。换绑后原业务用户 ID、订单和权限都能保留，号码冲突有明确处理方式。 |
| 两个应用共用身份 | 用户登录会员站后能进入已授权的应用。普通会员进运营后台仍被拒绝。禁用账号和退出时，验证两个应用各自的会话何时失效。 |

对一个从零开始、以国内手机号登录为首发需求的产品，我会先用 Casdoor 跑这三项，并把微信入口和登录页面定制放进同一次验证。若试接过程中发现核心需求其实是企业目录、不同应用的角色管理和复杂认证策略，就用同一份验收清单试 Keycloak。比较两边实际新增的代码、运营配置和升级回归项，再决定长期维护哪套。

相关文章：[Keycloak 接入手机号和邮箱验证码登录的三个坑]({{< relref "../Keycloak 接入手机号和邮箱验证码登录的三个坑/index.md" >}})、[给 Keycloak 加验证码登录后如何处理联系方式绑定]({{< relref "../Keycloak 加验证码登录后要补的账号安全/index.md" >}})。
