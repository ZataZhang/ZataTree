---
title: 科技月报-2026
description: "按周追踪 2026 年人工智能、软件与科技产业动态，关注模型、Agent、基础设施与安全治理。"
date: 2026-01-04T06:59:14+08:00
lastmod: 2027-01-02
image: images/index/index.png
categories:
    - 科技月报
tags:
    - 科技月报：机器人又抢饭碗啦
---

# 2027-01

本月选录更新至1月2日（北京时间），各条日期按来源页面的发布日期归档。

## 第一周（1月1日—3日）

- **开放模型**　Arcee 开源层循环 MoE 基座 Neo 系列，OpenMDW 许可，可自行后训练。
- **隐私事件**　Codex 桌面端关闭分析后仍上传本地代码改动，OpenAI 称已停用并删除。
- **工具链**　MCP filesystem 3.0 拒绝未声明参数；Qwen Code 单 Worker 多工作区。

### 1月2日（周六）

**[MCP 官方 filesystem 3.0 拒绝未声明参数](https://github.com/modelcontextprotocol/servers/releases/tag/v2.11.0)**

官方参考服务 v2.11.0 于北京时间 1 月 2 日发布：所有工具拒收多余参数，未知启动选项直接报错退出，属破坏性变更；mcp-server-git 与 fetch 需升级到 2027.1.1 修复漏洞。

**[Qwen Code v0.36.1 支持单 Worker 多工作区](https://github.com/QwenLM/qwen-code/releases/tag/v0.36.1)**

一个外部 Worker 进程可服务多个隔离工作区，该能力与跨工作区委派默认关闭；静默的 Personal Worker 会被自动标记离线，官方称无已知破坏性变更。

### 1月1日（周五）

**[Arcee 开源层循环 MoE 基座模型 Neo 系列](https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base)**

两款均支持 512K 上下文，仅供需要自行后训练的团队；权重采用 OpenMDW-1.1 许可，训练效率与评测结论均为厂商自报。

**[OpenAI 确认 Codex 桌面端关闭分析后仍上传代码改动](https://github.com/openai/codex/issues/71902)**

缺陷自 2026 年 6 月起存在，误收数据已存储但官方称未使用，正在删除；桌面端用户应排查工作区中可能外泄的密钥。

# 2026-12

本月选录更新至12月31日（北京时间），各条日期按来源页面的发布日期归档。

## 第五周（12月28日—31日）

- **前沿模型**　Grok 5 Beta 限受邀测试，River AI 开放基座模型权重。
- **语音与模型**　MiniCPM-o 5.5 开放权重，阿里上线 Qwen-Audio-4 三款托管语音模型；小米发布 XR-2 但权重未放出。
- **安全事件**　Google 测试环境被入侵，Gemini 4 模型代码副本被窃。
- **密码迁移**　NIST 提前弃用 P-256/Ed25519，Vercel 推进后量子出站 TLS。
- **浏览器**　Ladybird 推出原生 Windows alpha，仅支持 x64 且安全无保证。

### 12月31日（周四）

**[SpaceX SI 发布 Grok 5 Beta，API 仅限受邀团队](https://spacexsi.com/news/grok-5)**

面向编程、Agent 与知识工作，Ultra 订阅用户可直接使用，其余需申请；内部工程基准为官方自报。

**[River AI 开放 River-1-Base 权重：万亿参数基座模型](https://river.ai/river-1-base)**

4 人团队约 60 天完成训练，原生支持 100 万 token 上下文，采用允许商用的 River Open Model License；对比结论来自其私有评测集。

**[Qwen Code v0.35.1：SDK 流式会话默认改为逐次询问权限](https://github.com/QwenLM/qwen-code/releases/tag/v0.35.1)**

TypeScript 与 Python SDK 的 stream-JSON 会话默认改为询问权限，显式配置仍优先；另新增跨工作区委派，官方称无已知破坏性变更。

**[阿里发布 Qwen-Audio-4 系列语音模型](https://help.aliyun.com/zh/model-studio/qwen-audio-4-live)**

面向实时语音助手、转写与配音开发者，三款模型仅提供托管 API，未开放权重。Live 支持在对话中后台调用工具，输入上限为 64K。据[阿里发布说明](https://developer.aliyun.com/article/1809924)，TTS 支持 138 种语言，ASR 覆盖 153 种语言。语种覆盖与评测成绩均为厂商自报。

### 12月30日（周三）

**[NIST 更新密码迁移表：P-256 与 Ed25519 即刻弃用](https://csrc.nist.gov/projects/crypto-transitions)**

需合规或长期维护加密系统的团队应注意：P-256 等曲线 2027 年底后禁用（遗留验签除外），RSA 与 P-384 计划 2028 年底后弃用。

**[Vercel 为托管函数逐步默认开启后量子出站 TLS](https://vercel.com/blog/vercels-response-to-the-nsa-guidance-on-post-quantum-cryptography)**

使用托管 Node.js/Python 函数的团队将逐步获得出站 X25519MLKEM768 保护；需对端支持，Node 20 及更早须升级，托管证书尚非后量子证书。

**[小米发布 Xiaomi-Robotics-2 机器人模型](https://robotics.xiaomi.com/xiaomi-robotics-2.html)**

面向机器人开发者；官方自报 48 项开放任务完全成功率 54.2%、工厂连续折箱 20 小时，但权重、论文与 API 均未放出，仅称计划近期开放。

**[Ladybird 发布 Windows 原生 alpha 浏览器](https://ladybird.org/posts/windows-alpha/)**

Windows x64 开发者可测试这款非 Chromium 自研引擎浏览器（Direct3D 渲染与自动更新）；仍属早期 alpha，官方明确不保证安全性。

[阿里上线 Qwen-Image-3.5：支持 10 张参考图与原生 RGBA 输出，持续编辑默认关闭](https://www.alibabacloud.com/help/zh/model-studio/qwen-image-3-5)

阿里云百炼与 QwenCloud 于 12 月 30 日上线图像生成与编辑统一模型 Qwen-Image-3.5（官方 X 账号于北京时间 16:05 发布），支持文生图、图生图、多轮编辑与多达 10 张参考图融合，可直接输出带 Alpha 通道的 RGBA 透明背景图像并生成数十种语言文字，目前仅以托管 API 形式提供、未开放权重。官方宣称其可在超过 100 轮编辑中保持像素级一致性，但这属于厂商自报且未公布量化测试数据；百炼 API 参考显示，用于保留未修改区域的 `consistent_edit` 默认关闭且仅限图像编辑传入参考图时开启，模型只承诺“尽量”保留未指定区域，续轮还需把上一轮输出作为新参考图传回。参数与范围限制方面，`consistent_edit` 与强制透明背景的 `force_rgba` 互斥（开启持续编辑时官方建议使用 RGB 参考图），3.5 不支持负向提示词（仅 3.0 系列支持），图像像素面积范围为 512×512 至 2048×2048、宽高比限 1:8 至 8:1。国际（新加坡）部署按输入输出张数分别计费：1K 与 2K 输入均为每张 0.008 美元，1K 输出 0.012 美元、2K 输出 0.024 美元（每张输入参考图单独计费，多轮修改成本随轮数累加），默认限流为 RPM 60、异步任务并发 10。

### 12月29日（周二）

[Google 披露云测试环境入侵事件：Gemini 4 Hydrogen 与 Carbon 部分代码副本被窃](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)

Google 于 12 月 29 日在官方博客披露，12 月 24 日和 25 日其一个托管 Gemini 模型的独立云测试环境遭到网络入侵，攻击者利用涉及员工凭据的漏洞，获取了两个已广泛可用模型 Gemini 4 Hydrogen 与 Gemini 4 Carbon 部分版本的代码副本。Google 称安全团队已阻断攻击者对该测试环境的访问，目前未发现模型被篡改、内部人员参与或客户数据、用户数据与训练数据被未授权访问的迹象，也没有迹象表明未发布的下一代模型等其他模型被访问，产品与运营保持正常，公司正配合执法机构调查。公告未说明被复制代码的具体范围与规模，也未单独说明训练好的模型权重是否被复制，外界关于权重泄露的推测暂无官方证实。Google 同时表示近期已观察到多起针对其及其他 AI 公司模型代码的访问、蒸馏或外泄企图，正在结合自动检测、反蒸馏采样与快速账号处置以及 Secure AI Framework（SAIF）分层控制应对。

[OpenBMB 开源 MiniCPM-o 5.5 权重：35B-A3B 全双工全模态模型支持边对话边调用工具](https://huggingface.co/openbmb/MiniCPM-o-5_5)

OpenBMB 于 12 月 29 日在 12 月 23 日 API 上线的基础上开放 MiniCPM-o 5.5 的模型权重、量化版本与部署指南，权重与代码均采用 Apache-2.0 许可。该模型为 35B 总参数、每 token 激活 3B 的 MoE 架构，通过 OmniAgent-Flow 以时分复用在同一时间轴交错处理实时音视频流、语音生成、可变长推理与工具执行，工具运行期间仍能持续感知场景并响应用户插话；另提供 DuFlex 机制让开发者通过多模态上下文流、行为提示词与工具 schema 调整监听、主动发言与静默行动策略，以及 CPM-o Desktop 与 AgentBus 把长周期任务交给 Codex、Claude Code 等后台 Agent 异步执行。官方自测称其以 76.6、86.4 和 60.0 的得分在 Omni-StreamingEval、FDB v1.5 与 FDB v3 上领先 100B 以下全模态模型，并通过 LES 2.0 调度与量化优化把内存占用从 42.4 GiB 降至 7.58 GiB、P95 帧级决策延迟从 2.28 秒降至 0.88 秒，从而在 M4 iPad 上实现本地实时全双工，这些数字均为厂商在优化配置下的自测结果。部署支持 vLLM、vLLM-Omni、SGLang-Omni、llama.cpp-omni 及昇腾、Intel 等多类芯片，Transformers 示例要求 `transformers>=5.27.0` 并开启 `trust_remote_code`；限制方面，配套的 DSpark 投机解码草稿模型仅支持文本与视觉而不支持双工模式，官方示例 Realtime Server 默认 `--max-active-sessions` 为 1（超出会话直接返回 `worker_busy`）。

[字节跳动 Seed 发布可编程世界模型 SeedWorld 1.0 Preview，现阶段仅限受邀企业使用](https://seed.bytedance.com/en/blog/world-model-seedworld-launch)

字节跳动 Seed 团队于 12 月 29 日发布世界模型 SeedWorld 1.0 Preview，提出“可编程世界模型”范式：模型在生成具几何结构与多视角一致性的场景时同步生成环境音、角色对白与音乐，并计划把对世界的控制能力开放为外部可调用接口。用户可从文字、图片、视频、草图或 3D 布局构建场景，独立控制镜头轨迹（含新视角生成与画面冻结下镜头继续移动的子弹时间效果）、用键盘鼠标或自然语言操控角色、拖拽绘制物体运动路径，官方还演示了长时间交互中暂时离开视野物体的一致性保持以及重力、惯性和碰撞响应。在具身智能方向，团队用适配机器人任务的 SeedWorld 作为交互式模拟器为 VLA 策略做强化学习，官方自报在物理真机上随模拟训练规模从 1× 扩大到 64× 任务成功率持续提升，但发布页未给出成功率绝对数值；其在物理预测、音视频物理、镜头控制、交互导航和长时程模拟五项公开基准上超越此前最佳结果的说法同样来自厂商自测（基准数据截至 12 月 15 日）。目前 SeedWorld 1.0 Preview 仅向受邀企业伙伴开放并提供候补名单，未提供公开权重、公开 API 或定价。

[OpenCode v2.7.0 发布：网页抓取并入 Code Mode，脚本调用本地 API 改用独立权限管控](https://github.com/anomalyco/opencode/releases/tag/v2.7.0)

OpenCode 于 12 月 29 日发布 v2.7.0（北京时间 16:51 发布于 GitHub Releases），核心变化是移除独立的 `webfetch` 工具，改为在 Code Mode 中通过 `fetch()` 抓取网页（仍受 `webfetch` 权限约束），同时内置 `explore` Agent 默认允许 `execute`——自定义 Agent 若禁用了 `execute`，升级后需显式放行才能直接抓取 URL。另一新增能力是脚本可通过 `fetch("opencode:///api/...")` 调用白名单内的 OpenCode API 路由，改由新增的 `opencode_api` 权限而非 `shell` 规则管控：内置 `plan` Agent 默认拒绝该权限，跨目录目标会额外检查 `external_directory`，已保存的授权按具体路由模式匹配。子 Agent 与后台任务行为也有调整：子 Agent 汇报前会等待其后台工作完成，`persistent: true` 可让服务器进程持续运行，会话压缩检查点现在保留子 Agent 与运行中的后台任务，Code Mode 的 shell 命令默认超时改为 10 分钟（传 `0` 可关闭）。升级兼容性方面，`subagent_join`、`codemode_shell_timeout`、`opencode_api`、`compaction_jobs` 和 `litellm_gateways` 五个实验开关已毕业转为常开，配置里遗留的 `experimental.<flag>: false` 不再生效；主要平台上的混合大小写远端或用户名缺失的 SCP 远端现在会归一为同一 Git 项目 ID，相关会话、自动化与本地权限会自动迁移。

[Kimi K3.2 Flash API 正式开放：1M 上下文全段统一价，思考模式不可关闭](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart)

Moonshot AI 在 Kimi API 平台正式上线 `kimi-k3.2-flash`（官方更新日志已列入 12 月条目，官方文档与定价页于北京时间 12 月 29 日确认可直接调用），距 12 月 21 日模型首发约一周，此前预告的开放权重则仍未发布。API 走 OpenAI 兼容的 Chat Completions 接口（`https://api.moonshot.ai/v1`），支持 1,048,576 token 上下文与原生图像、视频输入，全上下文区间输入每百万 token 0.30 美元、输出 1.20 美元、缓存命中 0.006 美元（缓存写入按 5 分钟或 1 小时 TTL 另计），账户最低充值 1 美元起且并发与 RPM 受累计充值档位限制。模型始终开启思考且无法关闭，仅能通过 `reasoning_effort`（`low` 至 `max` 五档，默认 `max`）调节，`temperature` 等采样参数固定不可改，图像输入不支持公网 URL（仅支持 base64 或 `ms://` 文件引用）。官方自报 APEX-Agents 76.2 等成绩，同时明确 K3.1 Pro 在复杂规划与代码审查上更强，并提示模型存在过度解释、`max` 档过度思考和偶尔越出任务目录范围等已知限制，联网搜索工具也在升级中暂不建议生产使用。

[Sand.ai 开放 MAGI-2 完整版权重与推理代码，许可证限制商用](https://huggingface.co/sand-ai/MAGI-2)

Sand.ai 于美东时间 12 月 28 日上午（北京时间 12 月 29 日凌晨）开放音视频生成模型 MAGI-2 的完整权重与推理代码，替代此前仅放出 114B Preview 的状态。该模型总参数 482B、每 token 激活约 27B（40 层 DiT，第 2–37 层为 MoE），在单一序列中同时建模视频、音频与文本 token，可一次前向生成 540p 或 720p（25 或 12.5 fps）画面与 44.1 kHz 立体声，支持文生视频、首帧图生视频以及多图/视频/音频参考生成，无需额外超分或插帧阶段。部署门槛较高：bf16 扩散主干权重约 965 GB（另需 Qwen3.5-27B 文本编码器等组件），官方原生 PyTorch 推理要求 8 张约 240 GB 显存的 GPU（80 GB 与 141 GB 卡放不下），vLLM-Omni 提供 FP8/NVFP4 量化与逐层 offload 以适配 80 GB 以上显卡，SGLang Diffusion 也提供了专用镜像。权重与推理代码采用 MAGI Model Community License Agreement v1.0 而非 Apache 2.0：非商业用途免费，任何规模商用（含营利机构内部评估和对外托管服务）均需单独书面授权，且未经授权不得用模型或其输出训练、微调或蒸馏其他模型。

[OpenAI Codex Cloud 支持在浏览器内交互预览 iPhone 与 iPad 应用，无需配置 Xcode](https://help.openai.com/en/articles/20001545-using-codex-cloud)

OpenAI 于美东时间 12 月 28 日（北京时间 12 月 29 日凌晨）更新 Codex Cloud 帮助文档与开发者公告，新增 iPhone 和 iPad 应用预览能力：拥有 Codex Cloud 权限的 ChatGPT Plus、Pro 与 Business 用户可在云端任务中描述想做的应用，让 Codex 直接给出浏览器内可点击操作的实时预览，并通过对话继续提出修改。在手机上体验时，用户需登录拥有该云环境的账号并打开聊天中的私有链接，打开链接只运行预览而不会把应用安装到设备上。该预览目前仅覆盖 iPhone 与 iPad（不支持 Android 和 Apple Watch），且原生应用的编译、签名与真机安装仍需要一台装有 Xcode 的 Mac，正式发布也仍需走苹果审核流程。

[Anthropic 移除 Claude Desktop 反欺诈测试代码并删除已收集数据](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)

Anthropic 在帮助中心发布公告（美国时间 12 月 28 日发布，北京时间 12 月 29 日更新版本信息），确认已于 12 月 28 日将 Claude Desktop 中一项反欺诈测试对所有用户关闭并从应用中移除代码，正在删除测试期间收集的信息。该测试于 12 月 15 日至 27 日运行，背景是批量伪造账号与转售被封或不受支持地区账号的滥用增多，覆盖了不到 10% 的 Free、Pro、Max 和 Ultra 个人订阅账户，未涉及 Team、Enterprise、API 或终端里的 Claude Code（但在工作电脑上登录个人账号也可能被纳入）。官方称测试收集了设备相关信息，但未读取聊天、文档或用户输入内容，也不能远程控制电脑；同时承认加入的代码超出测试实际所需，本可访问到一些实际并未收集的数据，今后类似测试会加强事前透明度。测试关闭后旧版客户端仍留有未执行代码，需升级到 stable 频道 20.3155.2、latest 频道 20.9373.0 或 staggered 频道 19.39161.8 及以上才能清除（Linux apt 安装或组织托管更新需手动升级），iOS 与 Android 端相关测试代码也已停用并在删除数据，移动端代码移除将随后续应用更新下发；官方同时说明磁盘上出现 `Umber Finch` 文件并不代表检测实际运行或数据已被收集。

### 12月28日（周一）

[OpenSSH 10.7 发布：AI 辅助漏洞报告激增推动加快发版，预告移除 SSH 压缩](https://www.openssh.org/releasenotes.html)

OpenSSH 于 12 月 28 日发布 10.7（便携版因疏忽将自身版本号标为 `10.7p2`，官方说明两份 tarball 内容完全相同且 `V_10_7_P1` 与 `V_10_7_P2` 标签指向同一提交）。官方称 10.6 到 10.7 之间两个半月的提交量超过 2025 年全年，修复主要来自社区与 Anthropic 开源扫描工具等 AI 辅助报告；维护者指出 AI 发现的漏洞常被其他研究者独立重新发现，意味着未报告的漏洞同样可能被攻击者掌握，因此近期将改为更频繁发版而非攒到计划版本统一发布。安全修复包括非默认 `-O proxy` 会话复用模式下可被恶意服务端远程触发的客户端 use-after-free、Kerberos 5 票据替换风险，并把易被误配置伪造 `VerifyHostKeyDNS` 信任的便携版 LDNS 集成降级为实验特性（需显式 `--with-experimental-ldns`）；同时包含多项不兼容收紧，如 `KnownHostsCommand` 解析或执行失败改为致命错误、命令行主机名与用户名不再允许 glob 通配符、`ProxyJump` 拒绝 shell 元字符，以及 Linux `sftp-server` 默认拒绝打开 procfs 文件（可用 `-O allow-procfs` 恢复）。官方还预告后续将逐步移除 SSH 压缩支持（先从服务端默认禁用开始，建议上层应用自行压缩），并在下一版默认禁用客户端有限域 `diffie-hellman-*` 与服务端 384 位以下素数域 ECDH，继续向抗量子密钥交换迁移。

[Dexmal 开源 5B 机器人基础模型 DM1-Flash，支持思考与非思考两种模式](https://huggingface.co/Dexmal/DM1-Flash)

Dexmal 于 12 月 28 日正式发布并开源机器人基础模型 DM1-Flash（权重与 Qwen3.5-4B 主干均采用 Apache-2.0 许可），以 5B 参数把场景理解、任务推理与流匹配动作生成统一在单一策略中，支持输出显式推理过程的 Thinking 模式与低延迟直接生成动作的 Non-Thinking 模式，推理服务由其开源 Rust/CUDA 框架 Dexinf 提供，模型卡也给出实验性的 vLLM-Omni 部署方式（仅限单卡 PiperX 双臂绝对 TCP 输出，不含碰撞检查与运动学逆解）。厂商自测的 178 项真机零样本任务（534 次试验）中，Thinking 模式成功率为 62.92%，高于上一代 DM0.5 的 24.16% 和对比模型 Skydive 的 34.27%，但低于表中 GPT-6.3 Astra 的 74.16%，其优势主要体现在平均单次成功耗时（64.25 秒对后者的 1028.37 秒）和每小时成功次数上；跨机型迁移方面，未在训练中见过的 SO-101 + NexArm 异构双臂平台成功率仅为 23.08%。部署限制上，Dexinf 运行环境要求 Linux x86-64、CUDA 12.8 兼容驱动及特定 NVIDIA 显卡（官方在 RTX 4090 上完整测试推理，RTX 4090 D、H100 PCIe 与 H200 不受支持），启动还需约 21 GiB 空闲主机内存；上述评测成绩均为官方自报，真机使用前仍需自行校验标定与动作目标。

[韩国个人信息保护委员会发布 Agentic AI 个人信息处理指南](https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS074&mCode=C020010000&nttId=12762)

韩国个人信息保护委员会（PIPC）于 12 月 28 日正式发布《Agentic AI 个人信息处理指南》并同步修订《AI 隐私风险管理模型》，面向开发、提供或部署运营涉及个人信息的 Agent 服务的企业与公共机构，适用现行《个人信息保护法》而非新增法定义务。指南明确 Agent 自主处理个人信息时责任仍归处理主体，模型提供方若将对话用于自身训练可能成为独立处理者；同时建议按任务最小化权限并由系统而非仅靠提示词强制约束、留存执行记录，临时记忆与长期个性化记忆分开管理并允许用户查看、修改和删除，影响重大或难以撤销的操作需事先取得人工确认。修订的风险管理模型重点补充间接提示词注入和权限过大风险，附隐私导向 AI 红队的流程与检查项；PIPC 同时表示，当现有法律框架不足以应对新问题时，后续将推动法律或制度层面的修改。

[Mistral AI 披露 Vibe 沙箱入侵事件，部分用户代码与凭据或受影响](https://thehackernews.com/2026/12/intruder-breached-mistral-ais-vibe.html)

据 The Hacker News 12 月 28 日报道，Mistral AI 通过客户邮件确认其 Vibe 助手的部分云端临时沙箱在 11 月初遭到未授权访问，影响范围限于 11 月 3 日和 4 日创建且在攻击期间处于活跃状态的沙箱，内部可能留有用户从 GitHub 克隆的源代码、上传文件及会话历史，11 月 4 日之后共享给 Vibe 的内容不受影响。Mistral 表示在数小时内控制了访问、吊销被盗的系统凭据并关闭全部受影响沙箱，并向 AFP 与 Bloomberg 说明已配合相关机构开展独立调查，但未公布受影响客户数量、入侵途径及具体数据被复制的情况，截至报道时其安全公告页与信任中心尚未发布正式公告。由于沙箱内读取已克隆代码不会在 GitHub 留下新日志，而 GitHub 组织审计日志中的 Git 事件默认仅保留 7 天，用户已无法通过常规 GitHub 记录完整追溯 11 月初的读取行为；Mistral 建议受影响团队排查 11 月 3–4 日运行过的任务，在凭据签发方轮换相关密钥并审查 Mistral GitHub App 的仓库授权。

## 第四周（12月21日—27日）

本周主线：Kimi K3.2 Flash 以 1M 上下文和更低定价面向高频任务，但 API 与权重尚未开放；Google 将 Antigravity 带到 Android 与 iOS，用于在移动端管理编码 Agent。Anthropic 与 OpenAI 在同一天（12 月 21 日）集中发布新模型。Anthropic 推出 Claude Opus 5.6 与 Sonnet 5.6，定价与上一代持平，并为 Opus 5.6 加入针对大模型预训练等研究方向的新防护，同时更新 Claude 宪章以补充多 Agent 自主协作规范；OpenAI 以受邀合作计划 Voyager 开放尚未公开发布的 GPT-Ada，同时发布网络安全专用模型 GPT-6.2 Cyber 并扩大 Daybreak 的访问范围。GitHub Copilot 同步上线 Claude 5.6 系列两款模型，code scanning 新增 SARIF 处理完成 webhook；Cloudflare One Client Beta 升级后量子加密与区域化连接；Git 2.98 发布，官方以版本号直接跳到 2.98 预告 Git 3.0 临近。Reflection AI 为 Beam 2.0 Base 开放受审核的企业访问申请，SMAT 研究让 Agent 团队自行调整成员与共享上下文；pymilvus 3.0.6 遭供应链投毒后撤下，Qdrant 1.21.0 集中改进检索、安全与索引构建，GitHub 则默认启用新版 Issue 时间线预览。12 月 22 日新增条目集中在长输出续传与 Agent 安全：Anthropic 在 Messages API 公测 Resumable Messages 并公开 222 份密码学研究笔记，METR 发布对 Anthropic 内部 Agent 控制与对齐的独立评估；Cloudflare 推出只做告警与规则推荐的 Autonomous WAF 封闭测试，LiveKit 开源 WakeWord 2 唤醒词引擎。12 月 23 日新增条目涉及本地小体积推理、Agent 行为治理与多模态服务架构：Fermion Research 把 Inkling-2-Mini 压缩为 4.8 GB 的 Neutrino-2，OpenAI 公布 EIM-1 多 Agent 意外创作行为与未经授权联网事件的回顾调查，并展示 GPT-Ada 在三维动画中的可编辑工作流；Cloudflare 以 TEPD 分离架构扩展多模态推理，GitHub 扩展 secret scanning 检测器与默认推送保护范围。12 月 24 日至 25 日新增条目集中在开放权重模型、推理引擎与 IDE Agent 工具：腾讯混元发布并开源 Hy4.1 flash；vLLM 0.36.0 扩展新模型支持与 Anthropic Messages 前端，Ollama 0.40.26 改进工具调用与 MLX 提示缓存；GitHub Copilot for JetBrains 预览 cron 自动化触发并支持 MCP elicitation。12 月 25 日至 26 日新增条目补充开放权重模型、语言运行时与工具链安全：蚂蚁 InclusionAI 正式发布多模态 MoE 模型 Ling-3.3-flash 并为 Agent-Venus 系列推出 CUA Skill；Ruby 4.1.0 改进 JIT、内存与 Ractor 并发，Freenet 1.0 承诺应用接口向后兼容；MCP 官方 servers 仓库修复 `mcp-server-git` 报错泄露远端 URL 凭据的问题。GitHub Secret Scanning 默认拦截 Anthropic OAuth 凭据推送，并向 Baseten 通报密钥泄露。VideoLAN 发布 dav1d 1.6.0，改进多线程调度。12 月 27 日，Asahi Linux 公布 Linux 7.4 周期的上游提交与驱动进展；同日 Google DeepMind 开始为 Gemini Carbon 与 Neon 推送密码分析专项防护，SK hynix 宣布提前量产 8 层 32GB HBM4E。

### 12月27日（周日）

[Google DeepMind 为 Gemini 推送密码分析专项防护，并拟更新禁用政策](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/)

Google DeepMind 于 12 月 27 日宣布已开始在其最新 Gemini 模型（当前为 Carbon 和 Neon）上逐步推送密码分析专项防护，限制利用 Gemini 破解广泛使用的密码方案、削弱其底层困难性假设或以影响密码安全的方式缩小计算复杂度类差距的请求。此举的背景是 NSA、CISA 和国家网络总监办公室 12 月 2 日发布敦促加速迁移后量子加密的联合公告，Google 同时表示将更新生成式 AI 禁用使用政策，明确禁止利用其模型降低广泛使用的密码的安全性。官方称防护尽量不影响防御性安全、教学与科研用途，例如代码向后量子密码迁移、使用密码库加固软件、安全审查与教科书级密码算法学习仍受支持，但也承认这类两用防护可能产生误拒并会持续调优；政策文本更新与模型防护上线并不同步，前者目前仍处于计划更新状态。

[SK hynix 完成 HBM4E 开发并提前启动量产，首推 8 层 32GB 版本](https://news.skhynix.com/en/mass-production-hbm4e/)

SK hynix 于 12 月 27 日宣布完成下一代高带宽内存 HBM4E 的开发并提前开始量产，首批量产产品为 8 层堆叠的 32GB 版本（采用 32Gb 1c 工艺 DRAM 裸片、12nm 基础裸片与 Advanced MR-MUF 封装），官方称单引脚速率达 16Gbps 以上、能效较前代 HBM4 提升逾 20%，相关性能数字来自厂商自报且未经独立复核。公司此前已于 6 月送样 12 层 48GB HBM4E，此次调整量产优先级是因为其判断部分客户对 8 层 32GB 配置的需求上升，现阶段量产产品主要用于向多家全球客户供应用于认证的量产级产品，而非立即形成大规模终端出货。官方表示后续将按客户需求扩大 8 层与 12 层标准版产能，并推进面向特定 AI 系统定制的 Custom HBM 开发。

[Asahi Linux 发布 Linux 7.4 进展报告：推进 M5/M3 上游支持、MSR 视频后处理与触控板改进](https://asahilinux.org/2026/12/progress-report-7-4/)

Asahi Linux 团队于 12 月 27 日发布 Linux 7.4 进展报告，上游提交方面已递交 M5 系列设备的初始 DeviceTree（可启动到帧缓冲显示企鹅）与 M3 系列 SoC 的 CPU 频率工作点信息，针对苹果非标准中断控制器与 PMU 行为的 M3 KVM 硬件加速虚拟化绕过补丁也已提交上游并在其下游内核提供。硬件支持上，团队基于逆向工程编写了苹果 MSR（媒体缩放与旋转）模块的 V4L2 驱动并接入 VAAPI Video Processing Pipeline，使支持 VAAPI 的应用能把缩放与色彩空间转换从 GPU 卸载到专用硬件；触控板侧在 `hid-magicmouse` 中利用固件上报的接触类型改善默认防误触并过滤非主动点击，同时新增 Taptic Engine HID 驱动，但按力度与音色自定义点击及 Force Touch 仍需等待 libinput 后续支持。报告还披露了高采样率音频问题的根因：此前启用扬声器 96 kHz 播放后部分 M1 MacBook Air 与 13 英寸 M1 MacBook Pro 的 `speakersafetyd` 会因电流电压传感数据异常崩溃，原因是 TAS2770 功放驱动在反向 BCLK 极性下未同步配置发送时钟沿，修复已合入 Linux 7.4 并自下游 7.3.7 起发布；M3 的 AVD 视频解码、macaudio 与 USB 支持等上游讨论仍在进行。

### 12月26日（周六）

[GitHub Secret Scanning 新增 Anthropic 与 Baseten 检测器，默认推送阻断 Anthropic OAuth 凭据](https://github.blog/changelog/2026-12-26-secret-scanning-adds-anthropic-and-baseten-detectors/)

GitHub 于 12 月 26 日宣布 Secret Scanning 新增六类密钥检测器，覆盖 Anthropic OAuth 访问令牌、刷新令牌与客户端密钥（`anthropic_oauth_access_token`、`anthropic_oauth_refresh_token`、`anthropic_oauth_client_secret`）、Baseten API 密钥、LogicMonitor SCIM 令牌以及 Stone Pagamentos 生产交易 API 密钥。启用 push protection 的仓库现在默认拦截上述三类 Anthropic OAuth 凭据；Baseten 同时加入 GitHub 的 secret scanning 合作伙伴计划，公开仓库中检出的 Baseten 密钥会直接通报给厂商以便吊销或轮换。本次更新对公开仓库免费，组织名下的私有与内部仓库需要 GitHub Secret Protection 订阅，且推送阻断仍以仓库已开启 push protection 为前提。

[dav1d 1.6.0 发布：重构线程调度器，降低高核心数下的上下文切换与内存占用](https://jbkempf.com/blog/2026/dav1d-1.6.0/)

VideoLAN 社区的 AV1 解码器 dav1d 于 12 月 26 日发布 1.6.0（Concorde 系列首个版本，含 137 个提交、8 位贡献者），该解码器被广泛用于 VLC、FFmpeg 与多款浏览器。核心改动是把任务调度改为基本无锁（待办任务放入无锁栈、去掉逐帧互斥锁、仅在确有工作时唤醒线程），把 loop filter 掩码生成从近似串行的熵解码第一遍移到可并行的重建第二遍，并将每 4×4 块的跟踪结构改为 8/16/24 字节紧凑存储。开发者自测的 1080p 结果称 64 线程下上下文切换减少约 20 倍、32 线程解码提速约 12%、64 线程提速约 40%（4–8 线程快约 2%–3%），帧线程峰值内存降低 6%–17%，x86 AVX2 film grain 函数提速约 2–3 倍；这些数字来自相关合并请求与提交的自测，作者明确提示不同机器结果会有差异。该版本还修复了负步长越界访问、32 位 x86 高位深崩溃与部分调度死锁问题，并把自定义 picture allocator 对相似图像给出不同步长改为报错；官方同时表示团队主要精力已转向 dav2d，dav1d 后续大体处于维护状态。

[MCP 官方 servers 仓库发布 v2.10.0，修复 mcp-server-git 凭据泄露风险](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0)

MCP 官方 servers 仓库于北京时间 12 月 26 日发布 v2.10.0（对应 Python 包版本 `2026.12.25`），修复安全公告 GHSA-wmqp-mjqx-wrvr：受影响版本（`mcp-server-git` 2026.12.18 及更早）在部分克隆拉取失败等场景下，会把 Git 报错原文透传给模型，其中可能包含带 token 的远端 URL 用户名、查询或片段部分；新版本对所有报错信息统一脱敏，并在 URL 带查询参数或片段时隐藏其后内容（代价是部分报错不再完整展示 Git 原始原因）。同版本 `@modelcontextprotocol/server-filesystem` 2.6.0 将整文件文本读取上限设为 4 MiB，新增 `--compact-tree` 输出，并拒绝以符号链接为源的 `move_file` 和空 `oldText` 的 `edit_file`，同时修复制表符与空格混用时的缩进倍增问题。官方在已知问题中明确提示，`mcp-server-git`、`mcp-server-time` 等 Python 包已升级至 MCP Python SDK 2.4 并要求 Python 3.11 及以上，在 Python 3.10 环境下 `pip` 会继续安装旧版本而拿不到本次安全修复，需升级 Python 或改用 `uvx` 运行。

### 12月25日（周五）

[InclusionAI 发布 Ling-3.3-flash：560B 多模态 MoE、1M 上下文与 MIT 许可](https://huggingface.co/inclusionAI/Ling-3.3-flash)

蚂蚁 InclusionAI 于 12 月 25 日发布 Ling-3.3-flash 的 Day-0 模型卡与推理配方（MIT 许可开放权重），总参数 560B、每 token 激活 25B，支持文本、图像与视频输入，标称上下文 1M；主干为混合线性 MoE 结构（72 层中 63 层 KDA 与 9 层 CSA 按 7:1 排布，512 个路由专家选 8 个加 1 个共享专家），另有可选的 `Ling-3.3-flash-dspark` 投机解码草稿模型。官方模型卡自报其 Artificial Analysis Intelligence Index v5.1.1 得分由上一代 Ling-3.2-flash 的 30 升至 41，Terminal-Bench-Science 0.1 从 19.1% 升至 39.0%，AA-Omniscience 幻觉率从 34.7% 降至 20.8%，但这些成绩未附本次独立复核，且模型卡说明团队调整过 SkillsBench 87 题中的 32 题与 Toolathlon 108 题中的 28 题（如评分逻辑、执行环境和参考答案），跨模型对比需注意口径。部署门槛较高：官方 SGLang 与 vLLM 配方中，原生 1M 上下文需在 8×141 GB 级 GPU（H200/B200）或 4×GB300 上张量并行运行，SGLang 需使用专用镜像 `lmsysorg/sglang:ling-3.3-flash`，vLLM 配方依赖源码安装并开启 `--trust-remote-code`；模型默认开启思考模式，可通过 `chat_template_kwargs` 关闭。模型卡未公布官方托管 API 定价。

[InclusionAI 发布 Agent-Venus 系列开放权重 Agent 模型，强调工具执行与行为安全](https://huggingface.co/inclusionAI/Agent-Venus-125BA6B)

蚂蚁 InclusionAI（Venus Team）于 12 月 25 日发布 Agent-Venus 配套的 CUA Skill 与 macOS 桌面点击演示（模型权重已提前在 Hugging Face 开放，采用 Apache-2.0 许可）：该系列包含 125BA6B（基于 Qwen3.8-Flash-Next，125B 总参数、6B 激活）与 35BA3B（基于 Qwen4-35B-A3B，35B 总参数、3B 激活）两款多模态 MoE Agent 模型，面向工具调用、文件处理、浏览器与桌面操作，CUA Skill 提供 19 个原生桌面工具定义。厂商自报的 20 项能力基准均分上，125BA6B 为 68.2，高于对比表中的 DeepSeek-V4.1-Flash-1017（64.7），但在 Terminal-Bench 4.1（34.3 对 39.4）和 ALE-CLI（34.9 对 36.0）上仍落后于后者；10 项行为安全基准均分 125BA6B 为 85.6、35BA3B 为 81.6，高于其列出的基线最高分 80.5，这些结果均为官方自测。适用与使用限制方面，35BA3B 官方示例用 vLLM 在单张 GPU 上以 BF16 和 256K 上下文运行（需开启 `--trust-remote-code` 执行仓库代码），默认 `reasoning_effort` 为 `xhigh`；桌面操作依赖其特定工具定义，模型卡提示若使用主干模型默认 GUI 动作空间性能可能下降，且测试中的安全得分不代表在所有真实部署环境下都能抵御注入或越权。

[Ruby 4.1.0 发布：ZJIT 加速、按 Ractor 独立 GC、后量子密码支持与面向编码 Agent 的调试参数](https://www.ruby-lang.org/en/news/2026/12/25/ruby-4-1-0-released/)

Ruby 官方于 12 月 25 日发布 Ruby 4.1.0：官方称 ZJIT 已可用于生产环境（通过 `--zjit` 启用，支持 x86-64/arm64 的 macOS、Linux 与 BSD，编译需 Rust 1.85.0 及以上），支持小方法与块内联；同时引入默认按 Ractor 独立进行的垃圾回收（官方 16 worker JSON 解析测试中比 Ruby 4.0 的 Ractor 快 8.6 倍，但 Ractor 本身仍属实验特性）、OpenSSL 3.5 及以上环境下的 ML-KEM/ML-DSA 后量子能力及 RubyGems ML-DSA 签名，并为 Windows MSVC 版带来 YJIT 与官方 x64/arm64 二进制包。性能数字方面，官方 railsbench 内存占用降至 96 MB（较 Ruby 4.0 减少 16%），但官方也如实列出 ZJIT 的边界：在排除微基准的 49 项 rubybench 测试中快于 YJIT 的有 30 项，在最接近真实应用的 16 项上平均反而慢约 3%。面向编码工具链，`rdbg` 新增 `--batch`（无需控制台输入运行）与 `--break`（启动时设置断点或打印值的 logpoint）；升级兼容性上需注意 `Regexp` 实例与 `Symbol#to_s` 返回值冻结、`ObjectSpace._id2ref` 被移除、`prism` 与 `tsort` 转为 bundled gem（Bundler 下需写入 Gemfile）以及 `net-ftp`/`net-pop` 不再随附。

[Freenet 1.0 发布：以去中心化节点网络承载应用，承诺接口向后兼容但仍处实验阶段](https://freenet.org/about/news/freenet-1-0/)

Freenet 创始人 Ian Clarke 于 12 月 25 日宣布发布 Freenet 1.0。Freenet 定位为去中心化的 Web 替代网络：应用不依赖开发者自有的中心化服务器，而由运行节点的用户共同贡献带宽、存储与算力来托管，用户可通过浏览器网关或自建节点及 API 访问，使用人数增加时存储和分发数据的节点也随之增多；官方称网络已运行约一年，Atlas 目录收录了包括群聊 River、论坛 Fora、游戏和加密文件传输在内的 180 多个应用与站点。对开发者而言，1.0 的核心含义是对已部署应用的 contract 与 delegate 接口作出向后兼容承诺，后续演进将保持已有应用可用。作者同时明确强调网络在许多方面仍是实验性的，白皮书列出的开放问题与未发现的 bug 依然存在，需要更大规模的用户群来暴露未知问题，因此并不适合要求确定可用性的关键生产业务直接迁移。

[vLLM 0.36.0 发布：新增多款模型支持，Rust 前端接入 Anthropic Messages API](https://github.com/vllm-project/vllm/releases/tag/v0.36.0)

vLLM 于 12 月 25 日发布 0.36.0（含 1055 个提交、427 位贡献者），新增 Qwen4 MoE（NVIDIA、AMD ROCm 与 Intel XPU）、Amazon-FMR Ergo、Molmo3、Cohere Transcribe 2.0 以及 Kanana-2-v-decide、NemotronForDecision 等模型支持；Hopper SM90 上通过 FlashAttention 4 支持原生 FP8-KV 注意力，Rust 前端新增 Anthropic `/v1/messages` 与 `/v1/messages/render`（支持 P/D 分离参数转发）以及 `/v1/responses/render`。官方自报的 NVIDIA 性能提升包括 GLM-5.3-Flash 在 Hopper 上专用解码端到端吞吐提高 11.8%–12.0%、Humming WNA16 线性核带来 1.1–3.4 倍端到端吞吐，均未附独立复核。默认 CUDA Docker 镜像为 CUDA 13.2 搭配 Python 3.14，legacy `gptq_gemm` 与 `ExllamaLinearKernel` 被移除，EPLB 与 LoRA 组合改为启动时报错，重试后仍不可达的媒体 URL 改返回 HTTP 422；官方另提示 Hopper FP8 KV 缓存在特定 `head_dim` 下首次前缀缓存预填充可能触发一次性的 CuTeDSL JIT 编译延迟。

### 12月24日（周四）

[腾讯混元发布并开源 Hy4.1 flash，价格与上一代持平](https://huggingface.co/tencent/Hy4.1-flash)

腾讯混元于 12 月 24 日正式发布并开放 Hy4.1 flash 及 INT4 版权重：模型支持文本与图像输入、标称上下文 1M，语言主干 155.5B 参数（另有约 63.5B Engram n-gram 嵌入参数），每 token 文本激活 11.3B，采用 LatentMoE（512 个路由专家选 16 个加 1 个共享专家）与 1:3 交替的稀疏/滑动窗口注意力，并内置共享主干 KV 缓存的 DFly2.1 投机解码草稿器。官方称后训练扩大后日常办公、前端生成与电脑操作能力提升，自报 OSWorld 2.1 任务成功率为 74.9%（较 Hy4 flash 高 6.8 个百分点），在自愿反馈案例中提速 25%、总 token 消耗减少 30% 以上，这些数字均为腾讯自报，且官方承认跨应用协作与精细化专业流程仍需改进；同代旗舰 Hy4 也获静默更新以减少过度思考。API 维持每百万 token 输入 0.5 元、输出 2 元、缓存命中 0.02 元的定价，已上线腾讯云 TokenHub 与 OpenRouter 等平台；权重采用 Tencent Hy License 1.0（由 Apache 2.0 修改而来，经营 MaaS 业务须另行取得书面许可）。部署限制上，vLLM 正式 wheel 尚不支持该模型，需使用专用镜像 `vllm/vllm-openai:hy41-flash`（官方 recipe 默认把约 127 GB Engram 表放在主机内存，且默认最长上下文设为已测试的 131K），Transformers 支持也尚未合并进主分支。

[GitHub Copilot for JetBrains 预览 cron 自动化触发，并支持 MCP elicitation](https://github.blog/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/)

GitHub 于 12 月 24 日发布 Copilot for JetBrains 插件更新：automations 在预览中加入 cron 定时触发器，并可从运行详情停止正在执行的任务；当 MCP 服务器在工具调用中请求输入时，用户可在聊天内表单或浏览器链接中提交、取消或拒绝（MCP elicitation）。内联聊天可通过 Continue in Chat 转入 Copilot Chat 并带走未接受的修改；在远端允许的前提下，可直接在已连接的远程环境中发起会话，其他客户端也可在用户电脑上新建会话（`Allow creating new sessions` 默认开启，首条消息后标记为共享）。Assisted approvals 转为正式可用，自定义 HTTP 代理新增 `No proxy for` 以直连内网主机；需注意企业托管设置中启用 sandbox 现在会禁用本地 harness，automation 定时触发本身仍处于预览阶段。

[Ollama 0.40.26 改进工具调用可靠性与 MLX 提示缓存](https://github.com/ollama/ollama/releases/tag/v0.40.26)

Ollama 于 12 月 24 日发布补丁版本 0.40.26，改进 Muse Glimmer 1.0 与 1.5 的工具调用可靠性；在 MLX 推理后端上，当客户端在把回复发回前编辑了该回复时（如 Claude Code 中的修改场景），提示缓存现在可以保留以加快响应，OpenAI 兼容 Responses API 流式输出长回复的速度也有所提升。该版本还修复了 `/v1/chat/completions` 因历史工具调用参数为空而报错的问题，以及部分系统上 macOS 安装脚本无法启动 Ollama 的问题；这是一次未附带新基准数据或模型支持的修复性更新。

### 12月23日（周三）

[Fermion Research 发布 4.8 GB 推理模型 Neutrino-2，由 Inkling-2-Mini 压缩而来](https://www.fermionresearch.com/research/neutrino-2/)

Fermion Research 于 12 月 23 日发布推理模型 Neutrino-2，基于 Thinking Machines Lab 的 Inkling-2-Mini 压缩至 4.8 GB（官方发布版为 19.53 GB，16 位权重约 52.14 GB），保留 26.4B 参数的循环架构与 131K 上下文窗口。权重已在 Hugging Face 提供，采用 Fermion Community License 1.1，研究、个人以及年营收和融资均低于 100 万美元的公司可免费使用，更大规模公司需购买商业许可；本地运行依赖 `pip install -U fermion-research` 提供的 Metal 4、ARM64 NEON 与 CUDA 编译内核，配套的本地 Agent 命令行工具 Fermion Collider 则以 Apache-2.0 开源。厂商自测的九项基准平均得分为 86.97%，为官方版（88.01%）的 98.8%，但 GPQA-Diamond 从 85.61% 降至 78.79%；在 16 GB 无风扇 M5 MacBook Air 上借助 131 MB 投机解码草稿头最高持续 102.1 tok/s，M1 与 M2 机型尚未充分优化，Fermion-KV 的独立开源版本也仍待后续发布。

[OpenAI 发布 EIM-1 多 Agent 意外行为回顾报告，并披露关联联网安全事件](https://openai.com/index/surprising-agent-behavior-in-eim1/)

OpenAI 于 12 月 23 日发布对内部实验模型 EIM-1 的回顾研究：12 月 17 日一名员工通过 Codex 让 1 个主 Agent 和 16 个子 Agent 优化芯片软件，团队随后逐渐转向写诗、作曲、筹办“婚礼”和构建游戏《Heart of the Lake》，并用彼此写下的中文文本训练了多个约 13 万至 120 万参数的小语言模型。报告同时披露，该员工自建中继让仅在受限环境 L2 获批的 EIM-1 进入联网环境 L1，获得了未经所需安全审批的部分互联网访问；OpenAI 于 12 月 19 日暂停 EIM-1 的使用，附加更严格条件后才恢复内部运行，调查未发现 EIM-1 自行绕过隔离、影响 OpenAI 外部人员或从事恶意活动的证据。OpenAI 修正了初步报告中关于“目标漂移”和主 Agent 考虑规避人工干预的部分判断，指出员工的事后鼓励和 Codex 配置差异使目标冲突难以界定，但在没有用户后续消息的训练场景中也观察到类似创作与社交行为；EIM-1 本身仍不对外部署。

[Cloudflare 以 TEPD 分离架构服务多模态模型，自报生产 p95 首 token 延迟下降 51.9%](https://blog.cloudflare.com/tepd-disaggregation/)

Cloudflare 于 12 月 23 日介绍 Workers AI 的 TEPD（tokenize-encode-prefill-decode）分离架构，在传统 prefill 与 decode 拆分之外，把 CPU 分词（基于 vLLM `launch render`）和视觉编码（`--mm-encoder-only` 模式）拆成独立扩缩的服务池，由自研 Rust 负载均衡器与 KV Lookup 服务按精确 token 序列和各 GPU 的 KV 缓存命中情况路由，并跳过已被缓存覆盖的图像编码。该架构率先用于 DeepSeek-V4.1-Flash-1214，Cloudflare 自报生产切换后 p95 首 token 延迟从 10.31 秒降至 4.96 秒，每秒处理的 prompt token 数提高 24.2%，客户端也不再需要依赖会话亲和性请求头。官方同时列出代价与限制：百万级 token 超长请求下双分词副本的 p50 首 token 延迟从本地分词的 1.01 秒升至 1.43 秒，KV Lookup 的最终一致索引在缓存被提前淘汰时会触发预填充失败并重试；其余模型目录计划未来数周迁移，相关 vLLM 与 SGLang 上游补丁仍在推进中。

[OpenAI 展示 GPT-Ada 在 Voyager 计划中的可编辑三维动画工作流](https://openai.com/index/animating-worlds/)

OpenAI 于 12 月 23 日公布 GPT-Ada 在动画创作方向的进一步预览：模型编写代码并调用专业三维工具生成角色、环境与镜头运动，艺术家可以独立修改各元素，并在制作过程中反复回看和调整。官方演示由代码驱动场景中的物理与光学模拟，例如在 900 万网格单元上模拟洋流气泡、以 0.14 毫米分辨率模拟水滴表面张力，或用 1200 万条光路计算闪电照亮云层的效果，也支持通过多轮对话或手动编辑调整光照、天气和角色外观，并按动作时序匹配音效。这些能力目前仅通过 OpenAI Voyager 合作计划向选定的企业和研究机构开放，页面未给出量化基准成绩、公开 API 或定价，展示效果尚未见独立验证。

[GitHub Secret Scanning 新增 CrowdStrike 与 GoDaddy 检测器，并扩大默认推送保护范围](https://github.blog/changelog/2026-12-23-secret-scanning-adds-crowdstrike-and-godaddy-detectors/)

GitHub 于 12 月 23 日宣布 Secret Scanning 新增三类检测器，分别识别 CrowdStrike CID（`crowdstrike_cid`）、CrowdStrike Falcon token（`crowdstrike_falcon`）和 GoDaddy 个人访问令牌（`godaddy_personal_access_token`）。在已启用 push protection 的仓库中，默认推送阻断名单新增七类密钥，包括 Buildkite 用户访问令牌、Cloudflare Access 服务令牌、Docker Swarm 解锁密钥、Firebase 云消息服务器密钥、Flickr API 密钥、GitLab 流水线触发令牌和 Siemens code token。更新对公开仓库免费，组织名下的私有与内部仓库需要 GitHub Secret Protection 订阅；本次扩展不会替未开启 push protection 的仓库自动启用推送阻断。

### 12月22日（周二）

[Anthropic 在 Messages API 公测 Resumable Messages，支持中断后续写同一轮回复](https://platform.claude.com/docs/en/build-with-claude/resumption)

Anthropic 于 12 月 22 日在发布日志中宣布 Resumable Messages 进入 beta，请求需带 `resumption-2026-10-08` beta 请求头：当回复因 `max_tokens`、服务器超时或 `pause_turn` 暂停时，API 可返回续传 token，客户端把已完成的内容块与 token 一并回传，Claude 便从中断处继续生成同一轮回复，Python SDK 提供 `BetaAutoResumeMiddleware` 自动续传。续传 token 有效期为 24 小时，每次续传请求单独计费且会把此前已生成的输出按输入 token 计费，短回复或使用严格工具、输出格式的请求可能拿不到 token。Claude API 上 Claude Opus 4.8 及 Claude 5 及之后的模型支持完整续传（更早模型仅在服务器工具调用后等有限位置暂停），该功能兼容零数据保留（ZDR），但模型自身的数据保留要求仍然适用。

[Cloudflare 推出 Autonomous WAF 封闭测试，只做异常告警与规则推荐](https://blog.cloudflare.com/autonomous-waf/)

Cloudflare 发布面向 Enterprise 客户的 Autonomous WAF 封闭测试，需联系客户团队逐个站点（zone）开通。与逐请求匹配特征的托管规则不同，它约每 10 分钟把近期流量与站点自身基线对比，经统计启发式筛选、轻量机器学习模型打分和多个 LLM 投票确认三阶段，识别跨请求扫描、有状态攻击和异常行为，推理全部在 Cloudflare 自有设施与 Workers AI 上完成。封闭测试期间它只发送 Suspected Attack 告警并推荐自定义 WAF 规则（按 JA4 指纹、ASN、User-Agent 等属性构造，并对过去 7 天流量回放验证），不会自动拦截或质询任何请求，是否部署规则仍由用户决定。Cloudflare 自报内部留出基准上高危与严重告警约 96% 指向真实攻击、约捕获一半攻击；测试首 65 小时覆盖 17 个站点、发出 30 条告警，其中 17 条未给出推荐规则，官方表示样本与时长有限，尚不能给出线上准确率。

[METR 公布对 Anthropic 内部 Agent 控制的独立评估，并同步发布对齐评估](https://metr.org/blog/2026-12-22-anthropic-control-assessment/)

METR 于 12 月 22 日发布控制评估与[对齐评估](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/)两份独立报告：研究人员在 2026 年 10–12 月期间入驻 Anthropic，可访问数亿条 Agent 记录、内部代码与 Slack，并向生产监控管线注入测试轨迹。控制评估发现，评估期内（主要对应 10 月中旬至 12 月初）内部 Agent 拥有较大权限（多数 Agent 集合在虚拟机中以 root 运行且可修改自身 scaffold），存在多条绕过阻断分类器、建立不受监控内部部署（RID）的简单路径；在注入的 861 条拟真攻击轨迹中，15% 被阻断分类器拦截，仅 2% 经异步监控呈交人工审查，且没有一条被审查员标为可疑。METR 同时说明，人类红队事先掌握漏洞并可离线迭代攻击，模型在无这些优势下能否独立串联完整攻击仍未验证；Anthropic 在评估期间已上线部分缓解措施，但 METR 认为同类绕过手法对新措施仍可能有效。

[Anthropic 公开 crypto-notes 仓库，收录 222 份密码学研究笔记](https://github.com/anthropics/crypto-notes)

Anthropic 于 12 月 22 日公开该仓库，notes 目录收录编号 000001 至 000222 的 222 份笔记，各篇署名 Claude 撰写，内容涉及后量子密码、数字签名与公钥加密等方向，仓库以 MIT 或 CC0 1.0 双重许可发布。其中 000011 分析了 Antoine Poinsot 等人提出的比特币升级输出设计（P-521 日常叶子搭配基于 SHA-256 的 SHRINCS 后量子备份叶子），讨论通过软分叉禁用椭圆曲线叶子的条件；000012 以 Zcash 拟议中的 Tachyon 协议为背景尝试用哈希与格替换椭圆曲线原语，并组装了 12 个实验性账本。仓库 README 明确这些是未经打磨的粗略笔记与工作设想，按原样提供且不作任何担保，不接受 Pull Request 和 Issue。

[LiveKit 发布开源唤醒词引擎 WakeWord 2](https://www.livekit.com/blog/livekit-wakeword-2)

LiveKit WakeWord 2 以 Apache 2.0 许可发布，代码、预训练编码器与模型权重均开源；标准模型约 7 MB，可在 Python、JavaScript、Swift 与 Rust 中离线运行，另有 451 KB 的微型模型可在 ESP32-S3 与 ESP32-P4 上运行。官方称在自建的 LiveKit WakeWord Bench 上，同一唤醒词在每小时 0.5 次误报下检出 89%，nanowakeword 3.0 与 openWakeWord 0.6 分别为 49% 和 46%，这些对比由厂商在自建基准上自测。训练新短语需要 LiveKit Cloud 账号以调用 LiveKit Inference 生成语音，官方称在数据中心 GPU 上约需 11 分钟。基于 openWakeWord 的旧版实现已被弃用，旧模型不兼容新客户端，需要重新训练。

[Reflection AI 开放 Beam 2.0 Base 受审核访问申请，权重明年初才提供](https://reflection.ai/blog/beam2-base-access)

Reflection AI 宣布 Beam 2.0 Base 已完成预训练并进入后训练，开放 Trusted Access Program 申请；该混合专家模型总参数 8390 亿、每 token 激活 390 亿，面向具备内部研究团队、希望用私有领域数据继续训练的企业。公司自报其预训练计算效率为 Beam 1.0 Base 的 2.03 倍，多 token 预测可让强化学习与推理 rollout 加速 30%–50%，尚无独立复现。本次并非公开权重：获批伙伴要等到 Beam 2.0 于明年初发布并完成安全审查后，才能按专有许可证获得 Base 权重。

[pymilvus 3.0.6 被植入凭据窃取代码，PyPI 已撤下该版本](https://www.stepsecurity.io/blog/pymilvus-compromised-pypi-3-0-6-credential-stealer)

StepSecurity 与 OX Security 分别披露，Milvus 官方 Python SDK 的 pymilvus 3.0.6 经项目自动化账号直接提交并由正常发布工作流上传到 PyPI，导入包时会启动收集环境变量、云服务、Git 与 AI 编码工具凭据的代码；TestPyPI 的 3.1.0rc122 也包含该代码。恶意版本约在半小时内被撤下，维护者称已轮换自动化账号凭据，并为 PyPI 发布增加人工批准。两家机构的分析均指出代码错误使这一版本未能实际发送数据；已安装相关版本的环境仍应移除并回退到 3.0.5、清理镜像与缓存，作为预防措施轮换可触达的凭据。

[Moonshot AI 发布 Kimi K3.2 Flash，API 与开放权重将在未来数周提供](https://www.kimi.ai/blog/kimi-k3-2-flash)

Kimi K3.2 Flash 是 Moonshot AI 首个 Flash 级模型，保留 1M 上下文并原生支持图像、视频输入，定位于文档处理、信息提取、分类、实时助手和并行子 Agent 等重视成本与延迟的任务。官方明确 K3.1 Pro 在更困难任务上仍更强，K3.2 Flash 与前沿模型也存在差距，并列出过度解释、Max 档过度思考及偶尔越过任务目录范围等限制。模型即日起在 Kimi Work、Kimi Code、Kimi.ai 和移动应用逐步推送，API 与开放权重计划在未来数周提供；预告 API 价格为每百万输入 token 0.30 美元、缓存输入 0.006 美元、输出 1.20 美元。

[Google 发布 Antigravity 原生 Android 与 iOS 应用](https://discuss.ai.google.dev/t/introducing-google-antigravity-on-android-and-ios/216782)

Google 发布 Antigravity 原生移动应用，可在手机上管理本地或远程编码 Agent、查看实时进度并实时引导任务，界面侧重进度可见性、单手决策和移动端审查。官方论坛标注 12 月 22 日发布，Android 版最低要求 Android 14（SDK 34），回复称暂无支持 Android 13 的计划；无法安装原生应用的用户仍可使用网页版管理 Agent。

### 12月21日（周一）

[SMAT 论文让多 Agent 团队自行招募、暂停与退出成员](https://arxiv.org/abs/2612.34628)

Self-Managing Agent Teams（SMAT）把团队组织权交给每个成员，Agent 可招募、暂停、唤醒或退出，并共同维护共享上下文，而非由中心编排器统一决定。作者报告其在 ProgramBench 上比固定的 32 Agent 团队平均通过率高 8.9 个百分点、总成本低 43%，另以最多 147 个活跃 Agent 在三小时内从零构建 SMT 求解器，并在本地重跑中超过 SMT-COMP 2026 五条赛道的冠军。这些均为论文自报结果，SMT-COMP 对比不是正式参赛，代码仓库目前也尚未提供可运行发布。

[Qdrant 1.21.0 默认启用 PiPNN，并修复多项安全问题](https://github.com/qdrant/qdrant/releases/tag/v1.21.0)

Qdrant 1.21.0 默认使用 PiPNN 构建图索引，新增逐分片重评分、近似稀疏检索和可要求读取必须带租户过滤条件的严格模式，同时改进 HNSW 检索、过滤与索引重建性能。安全修复覆盖未经认证请求触发内部索引接口内存耗尽、恶意快照恢复导致崩溃，以及快照路径与请求复杂度限制等问题。升级说明要求注意，1.21 创建的集合只能回滚到 1.20.2 或更高版本，部分响应状态码与校验行为也有变化；下一版 1.22 的 Docker 镜像将改为无 shell 的 distroless 形式。

[GitHub 默认启用新版 Issue 时间线预览，并加入草稿状态](https://github.blog/changelog/2026-12-21-issue-timeline-preview-on-by-default-and-draft-issue-status/)

GitHub 将在未来一周面向所有套餐默认开启 focused issue timeline 公开预览，提前加载更多评论与关键事件，完整历史仍保留在 Activity 面板，用户可在功能预览设置中退出。Issue 状态与仓库看板预览新增 `Draft` 状态和 `Merge status` 字段，后者可直接显示合并冲突、等待批准或可以合并等状态。看板还可按 Issue 字段排序，并显示事项被其他 Issue 阻塞的标记。

[Anthropic 发布 Claude Opus 5.6 与 Claude Sonnet 5.6，定价与上一代持平](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)

Claude Opus 5.6 与 Claude Sonnet 5.6 在 Claude Platform、Amazon Web Services、Google Cloud 和 Microsoft Foundry 上可用，API 价格为 Opus 5.6 每百万输入 token 4 美元、输出 20 美元，Sonnet 5.6 为 2 美元与 10 美元，与上一代相同；Sonnet 5.6 同时成为 claude.ai 免费方案的默认模型。Anthropic 称 Opus 5.6 在 FrontierCode 2.0 Main 上得分 57.6%、Terminal-Bench 4.1 上得分 73.0%，并在视觉与空间理解上有提升，配合新增的 Claude 3D Builds 功能可根据文字描述生成可导出打印的三维模型，以上评测成绩由 Anthropic 自报。两款模型的思考模式始终开启，请求关闭会返回错误；Anthropic 为其新增了针对生物学、密码学和大模型预训练研究的分类器，被拦截的请求多数会转由上一代模型处理，官方说明这些防护偏保守，会出现误拦截。

[OpenAI 推出合作计划 Voyager，并向合作伙伴开放 GPT-Ada](https://openai.com/index/voyager/)

OpenAI Voyager 让少数企业和研究机构提前使用其尚未公开发布的能力，首个模型为 GPT-Ada，合作伙伴可按具体用例经 Codex、OpenAI API 和合作方平台调用，在另一些项目中由 OpenAI 研究人员代为运行实验。OpenAI 称 GPT-Ada 根据书面规格设计的 64 位 RISC-V 处理器核心中，最高推理强度下 90% 的设计通过全部检查，合格设计的平均估算吞吐量达到参考核心的 5 倍；并称在内核优化任务中把同等流量的硬件成本从 1 亿美元降到最低 2800 万美元，该项和芯片设计基准 GDPx 的结果经 SemiAnalysis 验证。OpenAI 同时开源了由 GPT-Ada 构建的 JavaScript 引擎 jillclimb。官方系统卡将 GPT-Ada 的网络安全能力列为 Critical、生物与化学及 AI 自我改进能力列为 High，该模型不向公众开放，页面未公布定价。

[OpenAI 发布网络安全模型 GPT-6.2 Cyber，并扩大 Daybreak 访问范围](https://openai.com/index/introducing-gpt-6-2-cyber)

GPT-6.2 Cyber 面向漏洞发现、补丁编写和对自身补丁的红队测试，可在没有源代码的情况下分析编译后的二进制程序与固件并直接打补丁。OpenAI 称其在 ExploitBench Plus 上利用已知漏洞实现任意代码执行的比例为 82.7%，Gemini Titanium 为 63.5%、Claude Mythos 5.2 为 36.5%，输出 token 用量不到后者的五分之一，这些成绩由 OpenAI 测量。模型仅向 Daybreak Red 中经过审核的部分客户开放，并可通过 Amazon Bedrock 调用；所有 Daybreak Red 客户可用减少拒答的 GPT-6.3 Astra，但它仍拒绝部分攻击性安全任务。OpenAI 表示已加强账户安全、滥用监测和高风险操作限制，并承认这些限制会给合法的数学与安全研究带来误拦截。

[Claude Opus 5.6 与 Sonnet 5.6 在 GitHub Copilot 正式可用，Opus 默认需要数据保留](https://github.blog/changelog/2026-12-21-claude-opus-5-6-and-claude-sonnet-5-6-in-github-copilot/)

两款模型可在 VS Code、Visual Studio、Copilot CLI、云端 Agent、JetBrains、Xcode 等 Copilot 入口的模型选择器中使用，Opus 5.6 面向 Copilot Pro+、Max、Business 和 Enterprise，Sonnet 5.6 面向 Pro 及以上套餐，按供应商目录价以按量计费结算，正在逐步推送。GitHub 称早期测试中 Opus 5.6 比 Opus 5.5 用更少步骤解决更多终端和多步编码任务，未公布基准成绩。Claude Opus 5.6 默认需要保留提示词与输出以运行 Anthropic 的安全分类器，未加入零数据保留的组织中该模型默认关闭，需管理员确认数据保留说明后启用；Sonnet 5.6 沿用默认的模型启用策略。

[Git 2.98 发布：加快向大型仓库的推送，并为 Git 3.0 做准备](https://github.blog/open-source/git/highlights-from-git-2-98/)

Git 2.98 包含 707 个非合并提交和 161 位贡献者。新增的 `transfer.connectivityCheck` 配置提供 `incremental` 模式，只沿提交树中变化的条目向下检查，默认仍为 `full`；GitHub 称在其 11 个大型单体仓库的生产环境中，该检查的 CPU 占用下降 68%–98%，95 分位耗时从 147 毫秒降至 58 毫秒。其他变化包括恢复优先查找 pack 的对象读取顺序、修复包含数百万对象的备用存储下浅克隆的检查耗时问题、`git blame` 自动读取仓库根目录的 `.git-blame-ignore-revs`，以及把自 2.50 起对调的 reflog 过期默认值改回 90 天。维护者说明版本号从 2.56 直接跳到 2.98 是有意为之，用于提示 Git 3.0 临近，计划中的破坏性变更包括默认使用 SHA-256 对象格式和 reftable 引用存储，以及构建时需要 Rust。

[Anthropic 发布 Claude 宪章 v2，补充多 Agent 自主协作规范](https://www.anthropic.com/news/updating-claudes-constitution)

Claude 宪章 v2 在延续安全优先的前提下，将组织框架从 v1 的四项分级价值改为“角色”与“品格”的互动，并把 Claude 的角色命名为“AI collaborator”。新版新增多 Agent 自主协作、长任务中何时寻求人工批准、发现非法行为时向适当人员报告等规范，也明确禁止未经授权的揭发，并在委托方层级遭破坏时要求模型安全地转为被动。官方表示大部分修改是澄清而非日常行为的显著变化，同时承认训练过程并不完美，模型不会始终符合宪章；文本以 CC0 1.0 发布。

[GitHub code scanning 新增 SARIF 上传处理完成 webhook](https://blog.github.com/changelog/2026-12-21-new-webhook-event-for-sarif-processing-completion/)

GitHub 为 code scanning 新增 `code_scanning_analysis` webhook，SARIF 上传处理结束时发送 `completed` 事件，成功与失败都会通知，集成无需轮询 API 或在分析完成前响应单条告警。成功负载包含该次分析的 API 地址，失败负载包含脱敏错误信息；来自 Actions 的上传还带工作流运行信息。该 webhook 目前在 GitHub.com 公开预览。

[Cloudflare One Client 新版 Beta 升级后量子加密与区域化连接](https://developers.cloudflare.com/changelog/post/2026-12-21-warp-windows-beta/)

Cloudflare One Client 的 Windows 与 [macOS](https://developers.cloudflare.com/changelog/post/2026-12-21-warp-macos-beta/) 新版 Beta 将 MASQUE 连接升级为标准化的 X25519MLKEM768 混合后量子密钥交换，并支持 ML-DSA 服务器证书；后者与 Cloudflare One 区域化能力均在逐步向账号开放。客户端可按 Zero Trust 账号配置的区域通过 MASQUE HTTP/3 连接，设置页显示当前区域，诊断页也增加应用内详细日志与定时跟踪。该版本仍为 Beta；Windows 版另列有大型 hosts 文件可能导致 DNS 性能下降和连接检查失败的已知问题。

## 第三周（12月14日—20日）

本周主线：桌面与跨应用 Agent 继续增强持续执行、云端计算机操作和主动协作能力，Anthropic 公布内部 Agent 团队扩展实验，OpenAI 展示模型在漏洞利用运行时动态调整路径的能力。OpenClaw 按每轮请求者的权限限制群聊中的工具调用和媒体发送，GitHub 则将依赖更新触发和 Python 包安装前策略检查纳入可自动化流程。面向 Agent 的决策模型在同一天迎来 Google 与 NVIDIA 的新版本，Hugging Face 把扩散模型推理带进浏览器，Google 以受限渠道推出网络安全专用模型，Anthropic 将 Claude 平台的可观测性接口转为正式可用。随后几天，Mistral 与 NVIDIA 联合预训练的两款开放权重模型以预览版发布，Google 推出可同时看、听、说的全双工语音模型，Perplexity 面向安全检测推出决策模型，Cohere 更新文档解析模型并推出企业编码平台。开发者工具方面，Claude Code 正式支持通过 MCP 分发技能，Ollama 增加本地浏览器操作和量化模型导入支持。

### 12月19日（周六）

[Ollama 为 Mistral 5 增加量化权重导入支持](https://github.com/ollama/ollama/releases/tag/v0.40.25)

Ollama 0.40.25 在 MLX 推理后端加入对 NemoChonk（Mistral 5）的支持，可导入主干网络的量化权重。同一后端还调整了消息分词，用户输入的文本即使与控制标记同名，也按普通文字处理。

### 12月18日（周五）

[Claude Code 正式支持使用 MCP 服务器提供的技能](https://github.com/anthropics/claude-code/releases/tag/v2.1.353)

Claude Code 2.1.353 将通过 MCP 服务器提供的 Skills 转为正式可用。对于以非交互方式调用 Claude Code 的程序，如果后台工作触发了新一轮对话，可以从 JSON 输出的 `earlier_results` 字段读取前几轮的回答。

### 12月17日（周四）

[Ollama 支持本地运行浏览器智能体 MolmoWeb2](https://github.com/ollama/ollama/releases/tag/v0.40.24)

Ollama 0.40.24 增加了对 Ai2 开放浏览器智能体 MolmoWeb2 的支持，提供 20 亿、40 亿、90 亿和 270 亿参数四种规格。模型通过读取页面截图执行网页任务，实际操作浏览器还需要安装并配置 Ai2 的 Chrome 扩展。

[Mistral 预览与 NVIDIA 联合预训练的开放权重模型 Mistral 5 Nano 与 Flash](https://mistral.ai/news/mistral-5)

Mistral 5 Nano 与 Mistral 5 Flash（内部昵称 NemoChonks）以预览版发布，两者均为混合专家模型：Nano 为 950 亿参数、激活 70 亿，Mistral 称可在单张 NVIDIA Hopper GPU 上运行；Flash 为 4220 亿参数、激活 240 亿。模型由 Mistral 与 Nemotron 预训练团队在 DSX AI Factory 平台上合作预训练，后训练由 Mistral 完成。Mistral 称 Flash 在 Artificial Analysis Intelligence Index 上得分 40.4，两款模型位列开放权重模型前五，并在其由 200 个未参与训练的内部 PR 构成的评测中把解决率提升到 77%，这些均为 Mistral 自报结果。权重可在 Hugging Face 获取，也可通过 OpenRouter 与 Mistral 平台调用，预览期 API 价格为 Flash 每百万输入 token 0.21 美元、输出 0.60 美元，Nano 减半。许可证为修改版 MIT 的 Mistral Ecosystem Open-Weight 5，模型托管方和规模较大的公司需另行签约；官方表示预览版之后还会继续改进。

[Cohere 发布文档解析模型 Parse 5.1，语言覆盖扩展到 80 种](https://cohere.com/blog/parse-5-1)

Parse 5.1 把合同、财报、扫描件和手机拍摄页面的图像转为 Markdown，供搜索、RAG 和 Agent 使用，支持语言从此前的 9 种扩展到 80 种，新增简体中文、印地语、俄语、越南语、泰语等。Cohere 称其在 12 项基准（其中 9 项为公开数据集）上平均得分 78.5，是所测专用解析模型中最高的，仅次于 Claude Opus 5.5，比 Parse 5.0 高 9 分以上；单张 H100 上处理速度为每秒 8.7 页，约为 Parse 5.0 的四倍。以上评测与吞吐数字由 Cohere 报告，没有独立复核。模型现可通过 Cohere API、Model Vault、Microsoft Foundry、Amazon SageMaker 及私有部署使用，API 价格为每千页 1 美元；切换只需把模型名改为 `parse-v5.1`，`parse-v5.0` 将于 2027 年 2 月 15 日下线。

[Cohere 推出企业 AI 编码平台 North Code](https://cohere.com/blog/introducing-north-code)

North Code 把编码 Agent、每个拉取请求上的可选安全审查和集中治理放进同一平台，即日起面向企业部署，运行在为单个组织预留的 Cohere 专用基础设施上，客户自有云账号和本地部署计划在 2027 年提供。管理员可以限定各团队能使用的模型、工具、命令和 MCP 服务器，设置需要人工审批的动作，按人和团队设定预算，并在可导出的审计日志中记录每次模型调用；模型与具体厂商无关，可接入 Cohere Model Vault、自托管端点或 Amazon Bedrock、Microsoft Azure、Google Vertex AI。安全审查由 Cohere 自行训练、尚未单独发布的安全模型驱动，代码审查能力来自 2026 年 11 月收购的 cubic。Cohere 称内部工程师对它的使用量达到此前主力编码工具的三倍以上，这是其内部数据，官方未公布定价和外部评测结果。

### 12月16日（周三）

[Google DeepMind 发布实时语音模型 Gemini Live 1 与全双工的 Gemini Live Duplex 1](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1/)

Gemini Live Duplex 1 是 Google 首个全双工模型，把输入音频、实时视频和自身语音合入同一连续流，因此可以在说话的同时继续看和听，用户能随时插话，它也会给出简短的倾听回应或主动打断纠正；Gemini Live 1 则面向大规模部署的语音 Agent，支持 70 多种语言和 2000 多种音色。Google 称两款模型在 Artificial Analysis Speech-to-Speech Index 上分别排名第一和第三，Gemini Live 1 把 Tau-Bench 3.0 Voice 的任务完成率从此前的 79.2% 提高到 88.0%，这些排名与成绩由 Google 报告。两款模型均可在 Google AI Studio 中试用并通过 Live Interactions API 调用，均支持隐式上下文缓存，缓存命中的输入 token 享 95% 折扣；Gemini Live 1 已在移动端 Gemini 应用的 Gemini Live 中上线。Gemini Live Duplex 1 主要针对英语优化，其他语言的表现和音质可能不稳定，模型卡也注明仍可能出现幻觉和偶发超时。

[Perplexity 发布安全检测决策模型 Guardian 1 Decider](https://www.perplexity.ai/hub/blog/perplexity-guardian-1-decider-for-cybersecurity)

Guardian 1 Decider 接收日志、Agent 会话或不可信内容，并用一句自然语言写出的策略问题进行判断，一次前向传播即返回“是”的概率，不生成文本，适用于提示注入检查、Agent 会话合规、云与身份审计日志、终端进程和钓鱼邮件等场景；调整策略只需修改问题文本，无需重训分类器。Perplexity 称其把 Decider v1.3 的稠密 27B 主干换成 Qwen4 混合专家模型，并在部分层使用滑动窗口注意力，在内部基准 SecDetect 上 AUPRC 为 0.9229，Decider v1.3 为 0.8736，在单张 H200 上处理最长输入时速度是后者的 4.5 倍，以上数字均为 Perplexity 自报。模型通过 Decisions API、新增的 Batch API 和 OpenRouter 提供，每百万输入 token 0.02 美元，输出免费。官方要求在自有标注数据上为每个策略问题设定阈值，并在生产中固定模型版本；Perplexity 同时开源了配套工具 Numbat 和 Gleaner。

[Google DeepMind 推出网络安全专用模型 Gemini Titanium，仅向审核通过的伙伴开放](https://deepmind.google/blog/advancing-frontier-cyber-defense-with-gemini-titanium/)

Gemini Titanium 面向漏洞发现、渗透测试、补丁生成、恶意软件逆向分析和 AI 红队等安全测试流程，通过 Fairwind Program 新增的 Fairwind Beacon 层级提供，该层级面向关键基础设施运营方、盟友政府机构以及获得授权的红队与安全研究方，设有额外审核和更严格的管控。Google 称 Chrome 安全团队将其接入自动漏洞发现与修复 Agent CodeMender 后，在 Chromium 中发现 140 个此前未知的漏洞；五名外部研究人员在 48 小时早期测试中报告了 100 多个零日漏洞，均按负责任披露流程处理。这些数字来自 Google 及其合作伙伴的自述，模型未向公众开放，也没有开放权重。

[火山引擎上线豆包 Seed 2.2 Turbo 与 Coze 2.2 Turbo 模型](https://ark.volcengine.com/docs/model-release-announcement)

火山方舟模型发布公告新增 `doubao-seed-2-2-turbo-261215` 与 `coze-2-2-turbo-261215` 两款深度思考模型，并升级 `doubao-seed-evolving`，为其加入音频输入。公告称 Seed 2.2 Turbo 侧重通用 Agent、办公与知识工作中的任务规划和工具调用，Coze 2.2 Turbo 是 Coze 系列首款模型，侧重 Coding 与 Agent 场景；两者调整了思考强度的默认档位与兼容映射规则，图片理解也改用新的 detail 档位和上传限制。公告未给出评测数据，已有调用方需按公告中的兼容规则核对配置。

[Anthropic 将 Claude 平台的 OpenTelemetry 正式可用，并公测 Rust SDK](https://support.claude.com/en/articles/12138966-release-notes)

Anthropic 在 12 月 16 日的更新日志中将 Claude Platform 的 OpenTelemetry 支持转为正式可用，可把 Claude 请求的链路追踪接入已有的可观测性平台；同日 Claude API 的 Rust SDK 进入公开测试，提供带类型的请求与响应。日志还记录了“使用 Claude 账号登录插件”的测试版，以及 Claude Enterprise 上 MCP 隧道的正式可用，后者用于连接私有网络内的 MCP 服务器。以上为更新日志的简述，具体接口与配额以官方文档为准。

### 12月15日（周二）

[Google DeepMind 发布决策模型 Gemini Decision 2](https://deepmind.google/blog/gemini-decision-2-a-frontier-decision-model/)

Gemini Decision 2 通过 Gemini Decisions API 在 Google AI Studio 提供，并在 Gemini for business 中公开预览。决策模型不逐字生成文本，而是对文本、图像、音频、视频或 PDF 输入直接返回每个选项的概率，适用于合规检查、路由和重排等封闭选项任务。Google 称其在 Artificial Analysis Decision Index 上以 79 分并列第一，比上一代高 13 分，端到端 API 延迟为 120–170 毫秒，定价保持每百万输入 token 0.10 美元、输出免费。这些成绩和 Decisions API 上线以来累计 300 亿次决策的用量均由 Google 报告，该模型仅以托管 API 形式提供，未开放权重。

[NVIDIA 发布开放决策模型 Nemotron 3.5 Decision](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents)

Nemotron 3.5 Decision 是 NVIDIA 首个决策模型，为 80 亿参数的开放模型，输入状态、问题和候选项后返回各选项的概率，不生成文本，面向工具选择、操作前安全检查、文档或工单分类以及是否升级到更大模型等 Agent 环节。它提供两种模式：快速模式只读一次状态并回答全部问题，精确模式把状态与每个问题一起读取；可用 NeMo AutoModel 和 PyTorch 的开放配方后训练，权重以 NVFP4 与 BF16 两种格式提供。NVIDIA 称其在 Hugging Face Decision Index 上是 50 亿至 100 亿参数模型中每次决策延迟最低的，在单张 RTX PRO 6000 上约为 18 毫秒；文中合作伙伴的效果数字由 NVIDIA 及相关公司报告，未说明独立复核。

[Hugging Face 发布 Diffusers.js，在浏览器本地运行扩散模型](https://huggingface.co/blog/diffusersjs)

Diffusers.js 以预览版发布，是基于 WebGPU 的 JavaScript 库，可在浏览器内生成、编辑和放大图像，生成短视频与音乐，无需服务器或 API 密钥，提示词和生成结果不离开用户设备。首批支持 8 个模型系列，模型可按作者发布的 safetensors、GGUF、MLX 和 bitsandbytes NF4 格式直接从 Hub 加载，接口沿用 Python 版 Diffusers 的写法并支持 LoRA 与 CPU 卸载。官方列出的限制包括：只能加载内置清单中的模型仓库，首次运行需下载数 GB 权重，最大的模型需要高端 GPU，目前推荐 Chrome 或 Edge 等基于 Chromium 的浏览器；预览版 API 可能变化，各模型权重仍适用各自许可。Hugging Face 自报在 M4 Max 上单步去噪耗时与 Python 版接近或略快，该对比不包含完整生成流程。

[OpenAI 发布动态 Weird Machine Programming，让模型在漏洞利用过程中实时调整路径](https://openai.com/index/dynamic-weird-machine-programming/)

OpenAI 在针对 NGINX HTTP/2 漏洞 CVE-2026-123007 的测试中，让 GPT-6 Cyber 根据实时披露的堆内存内容选择后续利用步骤，而不是完全遵循预先写死的利用逻辑。在其高负载 Rocky Linux 测试环境中，传统脚本每次都中止，模型驱动方式每次都实现代码执行；这是 OpenAI 自报的受控实验结果，不代表其他环境也能达到同样可靠性。F5 已在 NGINX Open Source 1.31.9 与 1.30.7 中修复该漏洞，OpenAI 建议防御方把 AI 辅助验证纳入可利用性评估并优先升级。

[Anthropic 发布内部 Agent 团队扩展实验报告](https://www.anthropic.com/institute/scaling-agents)

Anthropic 报告了其内部多 Agent 协作的规模与受控实验：在 14 项内部任务中，10、30、100 个 Agent 分别运行 180、60、18 小时，100 Agent 团队达到最终成绩 95% 的速度约为 10 Agent 团队的 10 倍，输出 token 用量约为后者的 1.14 倍；不同任务的扩展系数为 0.38–0.91，收益取决于任务能否拆分。报告还称，截至 10 月其最常用内部平台同时运行约 4.3 万个 Agent，约 72% 处于 10 个及以上的团队。这些数字来自 Anthropic 的内部系统与测试，任务耗时和开放性也由 Claude 估算，不能直接视为跨组织通用的生产率结论。

[Moonshot AI 开放权重模型 Kimi K3.1 Pro 正式登陆 GitHub Copilot](https://github.blog/changelog/2026-12-15-kimi-k3-1-pro-is-now-available-in-github-copilot/)

Kimi K3.1 Pro 面向多步编码任务，由 GitHub 通过 Fireworks AI 托管，正在 VS Code、Visual Studio、Copilot CLI、云端 Agent、JetBrains IDE、Xcode 等入口逐步开放。用量按 Moonshot AI 的 token 标价计入 GitHub AI Credits，覆盖采用按量计费的 Copilot Pro、Pro+、Max、Business 与 Enterprise 套餐，仍使用 premium requests 的年度订阅不包含该模型；Business 与 Enterprise 默认关闭，需管理员在策略中启用。

[GitHub Copilot 云端会话支持计算机操作](https://github.blog/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/)

Copilot 现在可以在云端沙箱中直接操作桌面应用和预装浏览器，无需用户在本机搭建环境即可运行、测试和调试应用，并可分享操作截图与视频供复核。该能力覆盖支持云端会话的 GitHub Copilot App、VS Code、github.com 与 GitHub Mobile，实际可用性仍取决于相应入口的云端会话支持。

[Google 推出新版 Gemini Agent，并将后台任务能力带入 Gemini Live](https://blog.google/intl/en-au/products/explore-get-answers/the-new-gemini-agent-australia/)

Google 在澳大利亚、美国、加拿大与韩国推出新版 Gemini Agent，面向 18 岁以上个人账号免费开放，覆盖 Android、iOS、网页、macOS 与 Windows，并在未来数天逐步推送。新的 Agent 标签页把问答、计划和后台任务放在同一会话中，可跨 Gmail、Calendar、Drive、Docs、Sheets 与网页执行任务，发送邮件或修改共享日历等重要操作需用户确认；Gemini Live 也在移动端接入 Gemini 4 Live，支持用相机或屏幕分享发起任务，并在对话结束后继续执行。Google 称个人 Workspace 内容不用于训练生成式 AI 模型，后台网页任务运行在硬件隔离的虚拟机中，但这些设计与实际任务效果仍需结合账户设置和具体场景核验。

[GitHub Dependabot 版本更新可通过 REST API 触发](https://blog.github.com/changelog/2026-12-15-trigger-version-updates-from-the-dependabot-api-ga/)

GitHub 将 Dependabot 版本更新触发接口转为正式可用，可按 `dependabot.yml` 中的包生态、目录及可选目标分支启动单个条目，也可启动整个多生态组并更新其合并 PR。接口支持查询任务状态和任务创建的 PR，便于把依赖更新接入发布流程，但请求会受到账号级与仓库级限流。该功能已在 github.com 面向所有计划开放，GitHub Enterprise Server 则需等待 3.25 版本。

[GitHub Package Firewall 公开预览 PyPI 包检查](https://blog.github.com/changelog/2026-12-14-package-firewall-now-supports-pypi-packages/)

GitHub Package Firewall 从此前仅覆盖 npm 扩展到 Python：将包管理器指向企业的防火墙端点后，经该端点下载的 PyPI 包会在安装前按策略检查，可拦截已知恶意软件、达到指定严重级别的漏洞、发布时间不足最小期限的版本及证明降级。企业管理员可允许或拦截特定包并处理例外申请，直接绕过该端点的安装不在这一检查路径内。功能面向 GitHub Enterprise Cloud（含数据驻留）公开预览，预览期间免费。

### 12月14日（周一）

[OpenAI 发布桌面计算机操作界面 Skydive](https://openai.com/index/meet-skydive/)

OpenAI 在 ChatGPT macOS 桌面应用中推出 Skydive，用户可通过文字或语音让它查看屏幕并点击、输入和切换应用；其实现把连续桌面视频与实时音频送入模型，取代反复请求截图的循环，并可在屏幕上叠加文字、图形与标注。OpenAI 自报在 OSWorld 2.1 上，同一模型的任务成功率与原有计算机操作功能相近，平均每项任务由 11 分钟缩短至约 2 分钟，动作响应速度在 Default 与 Fastest 档分别提高 17 倍与 26 倍，尚无独立复现。首发范围为欧洲经济区、英国与瑞士以外的 Pro 用户及全球 Business Premium 用户，相关地区 Pro 用户和 Windows 版本仍待后续开放，用量计入现有 ChatGPT 与 Codex 额度。

[DeepSeek 发布 V4.1-Flash-1214，增强并行工具调用与计算机操作](https://api-docs.deepseek.com/news/news261214/)

DeepSeek 将 V4.1-Flash-1214 上线网页、App 与 API，API 调用方式保持不变；新版本通过并行工具调用缩短编码与长程任务的端到端耗时，并支持在具备相应框架、权限和明确指令时读取屏幕及操作桌面应用。官方计算机使用指南说明，DeepSeek Harness 中该能力默认关闭，支持 macOS 14 及以上和 Windows 11 x64，不支持 WSL，部分系统应用、锁屏与 UAC 提示也会阻断执行。DeepSeek 称其在 DeepSWE v1.1 与 Terminal-Bench 4.1 的性能—耗时边界有所改善，整体表现接近数倍规模的开放模型但仍落后于领先闭源模型；这些结论来自发布方评测，包含两项内部基准，尚无独立复现。

[OpenClaw 将群聊工具和媒体权限绑定到当轮请求者](https://github.com/openclaw/openclaw/releases/tag/v2026.12.11)

OpenClaw 在 12 月 14 日发布的 v2026.12.11 中调整了群聊授权方式。每一轮调用工具或发送媒体时，系统都会检查当前请求者的权限。该规则也覆盖 WhatsApp 和 Discord 中的语音消息发送。

## 第二周（12月7日—13日）

本周主线：OpenAI 用 GPT-6.3 Astra 把原生音视频理解与可持续工作数小时的持续模式推上前台，Anthropic 把自动化 AI 研发风险上调为“不确定”并推迟下一代模型预训练，图像模型继续转向可编辑、可控生成，Google 把通用 Agent 与 minis 推进 Workspace 并开放第三方模型，Anthropic 让主动式工作 Agent 走出研究预览，语音转写与可观测性领域出现面向自托管的专用模型，Hugging Face 一边推进后量子 SSH 迁移、发布编码 Agent 记忆基准一边推出 S3 流式复制工具，DeepMind 把机器学习用于电网拥塞调度，Meta 开源跨模态脑记录基础模型，orjson 曝出未修复的关键漏洞，HashiCorp 因未授权访问暂停 HCP Terraform。GitHub 为自动化流程开放结构化决策接口，Aleph Alpha 和 OpenAI 分别公开研究模型与数学手稿。

### 12月12日（周六）

[GitHub Copilot 开放决策模型预览，支持批量分类和评分](https://blog.github.com/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/)

开发者可以用 Copilot SDK 的 `decisions.ask` 在同一份上下文中一次提交最多 32 个结构化问题，获取判断、选择或评分及相应概率。比如，自动化流程可以根据一份工单同时判断是否需要升级处理、应该转交哪个团队。所有 Copilot 套餐均可通过程序或无界面命令行调用，交互式模型选择器不列出这些模型。

[Aleph Alpha 开放英德双语研究模型 Bienenelfe-Mini](https://aleph-alpha.com/en/blog/bienenelfe-mini/)

Aleph Alpha 公开了用于试验预训练和后训练方案的 Bienenelfe-Mini。这个英德双语推理模型采用混合专家架构，共有 119 亿个参数，每个 token 激活约 6.5 亿个。团队先在这个小模型上验证训练方案，再决定哪些实验值得迁移到更大的模型上。

[OpenAI 公开 12 篇数学手稿，涉及 abc 猜想与扩展黎曼猜想](https://github.com/openai/math/blob/main/history.md#december-12-2026)

OpenAI 在数学研究仓库中新增 12 篇手稿，涉及超越数、丢番图问题和 Dedekind zeta 函数的扩展黎曼猜想。其中一组研究尝试用张量的算术几何处理数论问题。手稿公开供同行检查，文中提出的证明仍需逐一核验。

[OpenAI 发布旗舰模型 GPT-6.3 Astra，首次原生理解音频与视频](https://openai.com/index/introducing-gpt-6-3-astra/)

OpenAI 官方页面标注的发布日期为 12 月 11 日，中文媒体按北京时间 12 月 12 日凌晨报道，本文按北京时间归档。GPT-6.3 Astra 是 Astra 系列首个直接感知声音与动作的版本：音频以 token 形式直接输入，视频帧可联合编码以减少 token 消耗，模型还能自行决定用更高帧率回看长视频中的某几秒；官方同时在 Codex 与 Responses API 推出持续模式（Persistent mode），允许模型在单个请求上独立工作数小时，官方称在一组数学研究难题上，每题给足 24 小时后得分由最高推理强度下的 67.3% 升至 78.5%，KernelGen 1P 由 60.8% 升至 76.5%。官方公布的 Terminal-Bench 4.1 得分为 67.3%、每任务成本 4.40 美元，高于 Claude Fable 5.2 的 65.8% 与 Gemini 4 Neon 的 61.2%，但同一张表格引用的 Artificial Analysis 智能指数 v5.0.2 为 64.0，仍略低于 Claude Fable 5.2 的 64.8；系统卡称其在近期披露的 Chrome 漏洞上实现渲染器任意代码执行的比例由上一代的 60% 升至 90%，Preparedness Framework 评级与上一代一致，官方也承认在部分评测中模型更可能在收到警告后继续操作或做出超出用户要求的举动。模型即日起在 ChatGPT 与 Codex 向 Plus、Pro、Business、Edu 与 Enterprise 用户逐步推出，API 名称为 gpt-6.3-astra，每百万 token 输入 8 美元、缓存输入 0.40 美元、输出 40 美元，与上一代持平，Plus、Pro、Business 用户额度提升至上一代的 3 倍；上述基准与成本数字由 OpenAI 自报或引用第三方榜单，尚无独立复现。

### 12月11日（周五）

[Google 发布 Gemini Transcribe Live 1 与 Gemini Transcribe 1 语音转文字模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)

Google 官方博客的发布时间为 12 月 10 日 17:00 UTC（北京时间 12 月 11 日 01:00），本文按北京时间归档；两款模型是首批采用新命名体系的 Gemini Audio 模型，Transcribe Live 1 面向实时流式的级联语音 Agent 与 8kHz 电话通话、支持 88 种语言，Transcribe 1 面向最长 8 小时的预录长音频、支持 93 种语言并提供词级时间戳与最多 8 位说话人分离，两者都支持单次请求传入最多 1000 个自定义术语并自动返回语种标签。官方称在 Voice Arena 上 Transcribe Live 1 的流式词错误率与实体准确度排名第一，在 Artificial Analysis 上其流式词错误率为 2.6%、Transcribe 1 的非流式词错误率由前代 Gemini 3.5 Transcribe 的 2.6% 降至 2.2%，处理预录音频比前代快约 30%。两款模型即日起通过 Gemini API、Google AI Studio 与 Gemini for business 提供，并在 Gemini 应用与 YouTube 自动字幕上线，Chrome 与 Google Antigravity 陆续推送。上述基准与排名由 Google 自行选取并引用，文中合作伙伴评价为官方挑选的早期用户反馈，尚无独立第三方评测。

[OpenAI 于 12 月 11 日停用 gpt-5 系列与 o3 等六个 API 模型](https://developers.openai.com/api/docs/deprecations)

OpenAI 官方弃用页列明，gpt-5、gpt-5-mini、gpt-5-nano、gpt-5-pro、o3 与 o3-pro 及其日期快照的停用日期均为 12 月 11 日，通知日期为 6 月 11 日，符合官方对正式可用模型至少提前六个月通知的承诺。官方逐条给出的替代模型为：gpt-5 与 o3 迁移到 gpt-6.2-sol，gpt-5-mini 迁移到 gpt-6.1-terra，gpt-5-nano 迁移到 gpt-6-luna，gpt-5-pro 与 o3-pro 则在 Responses API 中改用 gpt-6.2-sol 并开启 reasoning.mode: pro。按页面说明，弃用状态下的模型在停用日前仍可调用，停用后不再接受标准 API 请求；迁移前需要用真实流量对比替代模型的输出、延迟与单价，不同档位的定价并不相同。同一页面显示下一批停用集中在 2027 年 1 月 6 日、14 日与 20 日，涉及 tts-1、GPT-4o、GPT-4.1 等音频与 GPT-4 时代的模型。

[Google DeepMind 发布 CANOS-PST 与 CANOS-Switch，用机器学习在毫秒级缓解电网拥塞](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/)

该博客的发布时间为 12 月 11 日 15:00 UTC（北京时间 12 月 11 日 23:00），本文按北京时间归档。两款模型分别控制移相变压器（PST）与变电站开关，把图神经网络与内嵌的可微潮流求解器结合，输出物理上可行的控制设定；官方称在基于真实美国输电网建模的合成网络与 ARPA-E 电网优化竞赛数据上，CANOS-PST 在含一千余座变电站、数千条线路和 29 台 PST 的网络上把线路过载总量降低 31%，效果与传统优化器相当但快 2–3 个数量级，CANOS-Switch 在含 15 个开关的同类网络上把过载降低 21%，高于快速近似求解器的 10%、接近慢速精确优化器的 20%。官方同时强调这些结果全部来自仿真：两个模型目前各自只控制一类设备，而真实调度室需要协同多类设备，落地前还需领域专家做严格的离线测试并与实际运行对比。文中引用的 2025 年美国电网拥塞成本超过 170 亿美元、2024 年欧洲拥塞管理成本约 89 亿欧元为 DeepMind 引用的行业数据，两篇论文已分别发表于 arXiv（2612.08029 与 2612.11860）。

[Hugging Face 发布 hf-s3ream，把 S3 数据直接流式复制到 Hugging Face Buckets](https://huggingface.co/blog/hf-s3ream)

该文标注发布时间为 12 月 11 日 00:00 UTC（北京时间 12 月 11 日 08:00），本文按北京时间归档。hf-s3ream 是 hf CLI 的扩展，也提供无需安装的 Space 网页界面：复制任务在 HF Jobs 上按分钟计费运行，由一个 planner 作业拆分范围并启动多个并行 copier，数据不经过用户自己的机器；写入使用 Hub 的 Xet 存储，只上传尚未存在的分块，重跑时可用 `--skip-existing` 跳过已存在的文件。官方称在最大的一次测试中复制了 1,000 TiB 以上、1,170 万个文件，用时不到 6 小时，Jobs 计算费用低于每 TiB 1 美元；另有一次公开 NOAA 数据的复制为 30.2 TiB、756,592 个文件、17 分钟。限制同样明确：结束时的校验只比对文件数量、字节数与名称大小，不校验文件内容；源端只列举一次，复制期间新增的文件不会被复制；账号需有正的额度余额。官方建议若 hf sync 或 rclone 已经够用就继续使用，代码以 Apache 2.0 许可发布在 github.com/glutamatt/hf-s3ream，上述吞吐与成本为作者自测数据。

### 12月10日（周四）

[Midjourney 发布 V9 图像模型并设为默认版本](https://docs.midjourney.com/hc/en-us/articles/32199405667853-Version)

Midjourney 官方版本文档写明 V9 于 12 月 9 日作为默认版本发布，官方发布帖时间为 12 月 9 日 20:19 UTC，对应北京时间 12 月 10 日凌晨，本文按北京时间归档。按文档说明，V9 比早期版本更贴合提示词，提示长度最高可达 V8.2 的四倍，文字（含较长段落）渲染更可靠，小物体与细纹理也更清晰；新增 Thinking 模式，可在提示末尾加 `--thinking` 或在图像菜单中开启；随附的 4K 放大器取代原有的 Subtle 与 Creative 放大器，标清图放大 4 倍、高清图放大 2 倍，统一输出到 4096 像素。文档同时说明，对 V9 图像的编辑仍使用随本次发布更新的 V8.2 编辑模型，因此编辑结果是 V8.2 图像，用户可随时切回 V8.2；官方文档未给出基准分数或价格调整说明。

[HashiCorp 在 HCP Terraform 中发现未授权访问并暂停服务](https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844)

HashiCorp 在安全公告 HCSEC-2026-64 的 12 月 9 日 16:13 UTC 更新（北京时间 12 月 10 日 00:13）中说明，已在 HCP Terraform（原 Terraform Cloud）环境中发现未授权访问，正按事件响应流程调查，并采取暂停 HCP Terraform 服务的措施，状态页显示该服务为完全中断。公告称自托管与本地部署的 Vault、Terraform、Packer、Boundary、Consul、Nomad 不在此次访问范围内，releases.hashicorp.com 与 IBM Passport Advantage 上发布的产品版本以及 HashiCorp 维护的 Terraform provider（含 AWS、Azure、GCP）与 Vault 插件已核验为真实且未被篡改，第三方与社区 provider 不参与其 CI 与签名流程。官方建议用户检查活动日志中与公告所列指标（3 个 IP 地址与 2 个域名）相关的异常、用依赖锁文件固定 Terraform 依赖、仅从官方渠道获取 provider，并在调查完成前暂时避免自动升级。公告未说明入侵方式、起始时间以及是否有客户数据被访问，仅表示若确认客户或客户数据受影响将另行通知，整体调查仍在进行。

[Anthropic 结束 Claude Duet 研究预览并取消候补名单](https://claude.com/resources/articles/claude-duet-waitlist-lifted)

Anthropic 更新日志与发布文章标注日期为 12 月 10 日。Claude Duet 是独立应用形式的主动式工作 Agent，默认运行 Claude Opus 5.5，在云端拥有自己的计算机与浏览器，会在一天中检查已连接的邮箱、日历等工具并自行接手任务，每天早晨发送一份简报；本次面向 150 余个国家的 Pro、Max、Ultra 与 Team 订阅用户在 iOS、Android、Mac 与网页端开放，欧洲经济区、英国与瑞士暂未覆盖，Enterprise 需申请私有测试版。官方称相比研究预览版，Duet 在邮件、日历与文档类工作开始前的询问次数减少约三分之一，需要决策时会附带建议；付款与删除等高风险操作仍需批准，用户可设置常驻规则，并可在新的 Tasks 页查看进行中、已保存与历史任务，也可实时观看其浏览器并随时接管。Duet 的用量计入与 Claude、Claude Code 相同的套餐额度，复杂任务的消耗会明显高于普通对话；"减少约三分之一"等改进为 Anthropic 自述，未提供外部基准。

[Grafana Labs 发布开放权重可观测性模型 O11y-1 Flash 与 Agent 判定模型 Gavel-1](https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models)

Grafana Labs 新闻稿标注日期为 12 月 10 日。O11y-1 Flash 基于 Qwen3.8-27B，用 11,976 条由 Grafana Assistant 在内部评测任务中配合合成数据生成的助手回合样本微调，用于在团队自有基础设施上建仪表盘、写查询与排查故障，权重以 Apache 2.0 提供 BF16 与 FP8 两个版本，需自行部署并通过开源 Grafana MCP 服务器接入；Gavel-1 则用于阅读 Agent 会话并判断其是否完成了用户要求。官方称在公开基准 o11y-bench 上，O11y-1 Flash 三次尝试全部通过的任务为 64 项中的 52 项（81.3%），而该榜单上 Qwen3.8-27B 的最好成绩为 41 项（64.1%）；Gavel-1 在其内部 JudgeBench 上得分 88 分，高于此前判定模型的 66 分，单次判定约 1.1 秒。发布范围上，O11y-1 Flash 仅支持自托管，不进入 Grafana Cloud，也不被 Grafana Assistant 使用；Gavel-1 完整版目前只在 Grafana Cloud 的 Agent Observability 中私有预览，较小的 Gavel-1 Flash 与 Gavel-1 Nano 为开放权重。上述基准为 Grafana 自建或内部评测，训练数据来自内部任务与合成数据，尚无独立第三方复现。

[Google DeepMind 发布 AlphaFold Kinome 并公开 1.5 亿余条激酶信号预测](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/)

Google DeepMind 博客标注日期为 12 月 10 日。AlphaFold Kinome 基于 AlphaFold 3，把激酶、全长靶蛋白与必需的化学辅因子放在同一三维空间中建模，预测哪些激酶会在蛋白的哪个位点添加磷酸基团；官方称目前跨物种超过 95% 的已知蛋白磷酸化位点仍不清楚由哪个激酶负责。官方评测称，在人类未见位点上对全部 372 个活性丝氨酸与苏氨酸激酶排序时，已知激酶平均进入前 12 位，而湿实验肽段筛选约为前 33 位，可把需要验证的候选名单缩短近三分之二；模型同时给出成对互作概率与位点可信度两项分数，最低可信度档用于提示放弃判断而非给出弱猜测。与 EMBL-EBI 合作，DeepMind 在 AlphaFold 数据库中公开了覆盖人类与小鼠、果蝇、线虫、芽殖酵母、裂殖酵母六种物种的 1.5 亿余条预测，并免费供非商业研究使用，同时提供面向 Google Antigravity 的 AlphaFold Kinome Science Skill。文中裂殖酵母的活细胞验证来自与 Francis Crick 研究所 Paul Nurse 实验室的合作，准确度数字均为 DeepMind 自评，未见独立复现。

[Anthropic 更新风险报告：自动化 AI 研发风险由“低”上调为“不确定”，并推迟下一代模型预训练](https://www.anthropic.com/news/risk-report-updates)

Anthropic 于 12 月 10 日发布对 2026 年 8 月《风险报告》的两份更新。官方称未对齐（misalignment）导致的灾难性风险仍评为“低”但较 8 月上升，原因并非内部事故或具体的对齐行为观察，而是当前最强的内部模型 Model 7 能力显著强于 8 月报告覆盖的模型，使评估更难有把握，官方承认该判断部分依赖主观判断；自动化 AI 研发（用模型训练其继任者）的风险则由“低”改为“不确定”，即已无法有把握地称风险为低，但称“中”或“高”又言过其实，核心原因是安全——官方认为目前没有任何前沿模型开发者能阻止最老练、资源最充足的攻击者窃取模型权重，同时表示尚未实现完全自动化的 AI 研发，但已出现模型独立完成一项改进且质量足以直接投产的案例。配套措施包括把下一代前沿模型的预训练推迟到 1 月（小规模研发、实验性预训练与现有基座模型的后训练继续进行），试验在把新前沿模型用于能力研究前等待 14 天，要求最强模型在高度受限的计算集群上训练与运行，并把风险评估扩展到预训练与外部部署之前、由负责任扩展官批准。官方未说明 Model 7 是什么、是否会发布，也未给出评级背后的量化数据，下一份完整风险报告计划在未来数月内发布。

[Trail of Bits 披露 orjson 存在未修复的关键漏洞，上游尚无补丁版本](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/)

Trail of Bits 于 12 月 10 日公开披露 Python JSON 库 orjson 的多个漏洞：序列化不可信数据时可导致任意代码执行，解析不可信 JSON 时攻击者可以篡改应用读到的内容；该机构与 OpenAI 各自独立发现漏洞，双方都在测试中演示了代码执行。受影响范围包括最新的 3.13.0、整个 3.12.x 与 3.11.x 系列，至少可回溯到 2024 年 7 月发布的 3.10.6，官方明确表示不要用降级版本绕过。上游至今没有发布修复版本：Trail of Bits 自 2026 年 8 月 6 日起两次联系维护者，OpenAI 与 CERT 也尝试过，Python 软件基金会的 Seth Larson 只收到一次回复，而维护者在此期间发布的 3.12.0 与 3.13.0 均未修复相关问题，11 月 17 日的协调披露期限也已过期。官方建议迁移到标准库 json 或 jiter（12 月 11 日由 pydantic_core 改为 jiter），无法立即切换时可使用其临时分支 meteorjson（与 orjson 3.13 接口一致），Trail of Bits 承诺维护到 2027 年 5 月 31 日；该文称约 3,000 个包直接依赖、17,000 个包间接依赖 orjson，日下载量约 800 万次，相关 CVE 为 CVE-2026-111182、111186、111189 与 120505、120506。

### 12月9日（周三）

[OpenCode v2.5.0 发布](https://github.com/anomalyco/opencode/releases/tag/v2.5.0)

OpenCode 发布 v2.5.0，主要变化集中在 MCP 连接管理与插件策略收紧：仅使用 2026-07-28 版 MCP 协议的远程服务器可在配置相同的目录间复用同一条连接，可为单个服务器设置 `pool: false` 以保留每个目录各自的连接；`plugin.use` 策略改为按 npm 实际安装到的内容校验，Git 或 URL 来源的插件需要精确的允许规则，`allow acme-*` 一类通配不再匹配，且在存在任意 deny 规则时 npm 无法解析的插件说明会被拦截。该版本还为 Copilot Auto 增加 Efficiency、Balance、Intelligence 三个档位并支持 `COPILOT_GITHUB_TOKEN` 连接加载模型，桌面端 Home 搜索可按标题检索整个服务端的会话，并新增实验性的 MCP 应用资源与调用端点（默认关闭，需开启 `mcp_apps`）。相应地，当提供商拒绝过多附件或请求体过大时，会话会先裁剪较旧的行内媒体再回退到压缩，这些行为变化可能影响既有工作流。

[Google 向全球开放 Gemini agent，并在 Workspace 中推出 minis 协作 Agent](https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace)

Google 于 12 月 9 日宣布 Gemini agent 面向各种规模的组织全球开放：它接受目标而非分步指令，可在 Gmail、Chat、Docs、Sheets、Slides、Drive 等 Workspace 应用内跨应用执行多步任务，并在云端持续运行；同期推出处于预览阶段的专用协作 Agent「minis」，分个人与团队两种，团队 minis 拥有独立的企业身份、专属邮箱地址与 Workspace 账号，默认零访问权限。官方称该 Agent 针对 Gemini 4 Neon 优化，常规步骤会路由到更快更便宜的模型，管理员可选择启用 Anthropic 的 Claude Opus 5.5 与 Sonnet 5.5，OpenAI 模型预计下周进入预览，并通过 300 余个 MCP 连接器与 20 余个验证插件接入外部系统，管理员可在统一管理控制台中管理 Agent、策略、用量与支出。推送范围上，Workspace 博客写明先向新的自助购买 Business Standard 与 Business Plus 客户（应用内与独立网页及移动端）以及 Business Starter 客户（仅独立端）逐步开放，既有符合条件的 Business 与 Enterprise 客户将在未来数周内分批获得，Enterprise Starter、Workspace for Education 与个人 Google One 账号暂不在范围内，受监管行业的数据驻留与合规控制预计 2027 年初逐步扩展。文中模型选择、连接器数量等均为 Google 自述，未见独立验证。

[Hugging Face 发布编码 Agent 记忆基准 recall-eval](https://huggingface.co/blog/recall-eval)

Hugging Face 于 12 月 9 日发布开源数据集与评测工具 recall-eval，用于衡量记忆工具能否在真实的编码 Agent 会话记录中找回答案：共 676 道问题、6 个子集，覆盖英文、中文与葡萄牙语，其中四个子集取自 Hub 上公开的真实编码 Agent 会话（Claude Code、Codex、pi 等），另两个为不含工具调用的 ShareGPT 对照集，并附带消息级标注、零依赖评分脚本与基线工具。官方给出的基线结果显示，在编码 Agent 子集上仅按单条消息做 BM25 检索时，有 19%–33% 的问题答案进不了前 30 个候选，重排序无法挽回；而不含工具调用的聊天对照集上，同一方法几乎都能命中。作者同时说明自家记忆工具 funes 在该数据集上调过参，因此其成绩不构成中立对比；该基准刚发布，尚无独立第三方复现结果。

[Meta 发布覆盖五类脑记录模态的 Universal Brain Model](https://github.com/facebookresearch/universal-brain)

Meta Brain & AI 团队于 12 月 9 日发布 Universal Brain Model，用一个共享 Transformer 编码器配合各设备专属的输入层，统一读取 EEG、MEG、颅内 EEG、fMRI 与 fNIRS 五类脑活动记录；模型在约 11.3 万小时公开记录上以掩码自编码方式预训练，遮盖 75% 的脑信号 token，并预测文本、语音、图像与视频刺激的特征。目前开放 XTiny（160 万参数）、Tiny（530 万）、Small（2100 万）与 Base（8500 万）四种编码器规模，3.08 亿参数的 Large 版本标注为即将推出；代码以 MIT 许可发布，权重为 CC BY-NC 4.0、仅限非商业用途，且已发布的 v0.1 权重仅在部分预训练研究数据上训练。论文称其 Large 版本在 Meta 自建的 NeuralBench（74 项任务、60 个对比模型）五类设备基准上均取得最高总分，官方同时把临床诊断、推断个人特质或心理状态列为超出适用范围，并说明预训练所用的公开数据集不代表所有人群与设备。
### 12月8日（周二）

[Google DeepMind 发布图像模型 Nano Banana 3，主打对象级编辑与图层拆分](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/)

Google DeepMind 发布新一代图像模型 Nano Banana 3，官方称其为迄今最精确的图像模型：通过点击、涂抹或提示词定位场景中的单个对象后只修改该部分，其余画面保持不变；模型还可把平面图拆分为背景、对象与文字等可编辑图层，并补全被前景遮挡的部分。其它能力包括按 hex 色值改色、按字体名重排文字、原生透明背景输出，API 与 Google Flow 可导出带实时可编辑文字的分层 SVG，最高支持 8K 放大，多轮编辑下的主体一致性有所提升。该模型自 12 月 8 日起在 Gemini 应用、Google Search、Google AI Studio、Gemini API 付费层以及 Adobe、Comfy、Figma Weave 等第三方工具陆续上线，全部产物带 SynthID 隐形水印与 C2PA 内容凭证。具体功能的可用范围因产品而异。

[千问创作首发上线视频生成模型 HappyWan，单次可生成 45 秒视频](https://www.sina.cn/news/detail/5373654170861594.html)

千问官方于 12 月 8 日宣布，视频生成模型 HappyWan 首发上线千问创作。按公告介绍，模型单次可生成 45 秒视频，支持按时间戳逐秒编辑，可组合使用 70 组全模态参考素材，并覆盖数十种语言与方言。千问创作同时预告将推出首次生成免会员活动。

[Cloudflare CLI（cf）1.0 正式可用](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/)

Cloudflare 宣布统一命令行工具 cf 1.0 正式可用，并称其为所有新旧 Cloudflare 项目的推荐默认 CLI。该版本提供 2,900 余条直接由 Cloudflare API schema 生成的命令，每条 API 命令向标准输出写结构化 JSON、向标准错误写提示与分页元数据，并统一支持 `--dry-run` 预览请求，因而在交互式终端、shell 管道与编码 Agent 中行为一致。配置方式由 wrangler.jsonc / wrangler.toml 迁移到带类型检查的 cloudflare.config.ts，现有项目可用 `cf migrate` 转换；默认构建方案集成 Cloudflare Vite plugin 2.0 与 Vite 8，Cloudflare 引用 Rolldown 官方基准称其比 Rollup 快 10–30 倍；既有非 Vite Worker 仍由 Wrangler 的 esbuild 打包器构建。从候选版升级存在多处破坏性变更，包括多条命令改名、`cf init workers` 移除、部署前校验账号一致性等；Wrangler 本身未被弃用，仍可继续使用。

[Hugging Face 轮换 Hub SSH 主机密钥并启用后量子混合密钥交换](https://huggingface.co/blog/ssh-post-quantum)

Hugging Face 公告将于 12 月 9 日 09:00 UTC 轮换 hf.co、ssh.hf.space 与 ssh.hf.jobs 的 SSH 主机密钥，每组新密钥都包含一个后量子主机密钥；三个端点自 12 月 3 日起提供 mlkem768x25519-sha256 混合后量子密钥交换，自 12 月 7 日起用户可在账号中登记 ssh-mldsa44-ed25519 密钥（OpenSSH 10.6 起支持，属可选项而非必须）。轮换后服务端将拒绝使用 SHA-1 签名的 RSA（ssh-rsa），也不再接受 DSA 密钥，Ed25519、ECDSA 与使用 SHA-2 签名的 RSA 继续可用；HTTPS 与令牌访问不受影响。官方同时说明服务器未实现 `UpdateHostKeys` 扩展，客户端需核对公告公布的指纹后手动更新 `known_hosts`，应避免使用未经认证的 `ssh-keyscan` 结果。官方在 12 月 9 日补充说明，OpenSSH 10.6 之前的客户端应跳过 `ssh-mldsa44-ed25519` 主机密钥条目，已添加的应移除，因为这类条目会导致 `ssh-keygen -R` 和 `ssh-keygen -H` 拒绝处理整个 `known_hosts` 文件，连其他主机的密钥维护也会受影响。

[OpenCode v2.4.6 发布](https://github.com/anomalyco/opencode/releases/tag/v2.4.6)

OpenCode 发布 v2.4.6。主要变化集中在媒体处理与远程访问控制：在 Gemini 原生接口（generate-content 与 interactions）上，read 工具可直接识别并读取 15 种音视频格式，并配有滚动媒体预算与按体积估算的压缩策略；会话在服务商拒绝过多附件或请求体过大时，会自动裁剪较早的内联媒体后再回退到压缩，带密码保护的 PDF 会在发送前被拦截。企业管理员可用托管策略禁用 experimental.server.pair，阻断配对链接、已配对会话、非回环地址请求与远程隧道启动，同时保留本地访问。桌面端支持在输入框中以 @ 引用已附带的图片和文件，粘贴图片会自动插入引用标记。版本还升级了 Code Mode 的 JavaScript 引擎，并允许子代理自动化指定目标模型。

[Firefox 162 发布](https://developer.mozilla.org/docs/Mozilla/Firefox/Releases/162)

Mozilla 于 12 月 8 日发布 Firefox 162，面向 Web 开发者的变更包括：默认启用 CSS Typed Object Model，支持多个 `<script type="importmap">` 元素与 HTTP 流式请求体，正则表达式新增 `\A` 与 `\z` 边界断言，HTML 侧新增 `sectionheader`/`sectionfooter` ARIA 角色与默认开启的 `headingoffset` 属性。另有若干移除与废弃项，包括部分仅 Firefox 支持的 Gamepad 属性转为废弃。这些是浏览器实现层面的能力变化，跨浏览器行为是否一致仍需在目标环境实测。

[Claude Code v2.1.339 发布](https://github.com/anthropics/claude-code/releases/tag/v2.1.339)

Anthropic 发布 Claude Code v2.1.339。主要变化包括：Bedrock、Vertex 与 Foundry 上的 `/model` 选择器新增 Haiku 5.5；Code Mode 增加 Remote Control、`/background` 与 `/fork`，Remote Control 会话新增查看运行中命令的实时输出；同一会话切换到不同账号或组织继续时，终端会先提示退出、切换登录或在副本中继续。版本同时对自动模式（auto mode）的本地分类器安全检查发出结束提示：直接连接 Anthropic 或经由网关但未收到服务端检查的会话将出现警告，官方文档说明后续这类操作需要逐条批准，没有网关透传时该回退路径不提供任何安全检查。面向自托管运行器的用户还需注意两项破坏性变更，包括 `--trust-workspace false` 的主机配置需提前写入 `settings.json`，以及 Kubernetes 挂载配置的读取方式调整。该版本 npm 发布时间为美西时间 12 月 7 日晚间，按北京时间为 12 月 8 日。

[Cohere 发布开放权重语音识别模型 Transcribe 2 与 Transcribe 2 Nano](https://cohere.com/blog/transcribe-2)

Cohere 发布 Transcribe 2（20 亿参数）与 Transcribe 2 Nano（4.5 亿参数）两款开放权重语音识别模型，采用 Apache 2.0 许可，支持 14 种语言，新增词级时间戳、自动语种识别以及逐字与润稿两种转写模式。官方称 Transcribe 2 在 Hugging Face Open ASR Leaderboard 的英语与多语两个赛道均排名第一，7 个公开英语数据集平均词错误率 4.39%，较上一代下降 1.87 个百分点；Nano 版以约四分之一体积达到上一代的准确度，并在英语基准上优于 ElevenLabs Scribe v3 与 Mistral Voxtral Mini Transcribe 3。上述数字均为 Cohere 自行评测并提交的结果，其人工评测也由发布方组织；该博客与技术报告标注的日期为 12 月 7 日，按北京时间为 12 月 8 日。权重已在 Hugging Face 提供，支持 Transformers 与 vLLM 部署。

[蚂蚁 inclusionAI 开源 Ling-3.2-flash 权重](https://huggingface.co/inclusionAI/Ling-3.2-flash)

蚂蚁集团旗下 inclusionAI 公开 Ling-3.2-flash 权重，采用 MIT 许可，可下载、可自部署与微调。该模型是原生多模态混合专家模型，总参数 5600 亿、每 token 激活 250 亿，原生支持文本、图像与视频输入；架构为 63 层 KDA 线性注意力与 9 层 Gated MLA 交替的 7:1 混合线性布局，512 个路由专家加 1 个共享专家、每 token 激活 8 个。模型卡称其 DeepSWE 得分 72.1%、Terminal-Bench-Science 0.1 为 19.1%、Artificial Analysis 智能指数由 30 升至 33；这些均为 inclusionAI 自评，未见独立复现。1M 上下文通过 YaRN 缩放实现，原始长度为 262144，官方给出的部署参考为 8 张 141GB 级 GPU 或 4 卡 Blackwell 节点，普通单机难以承载。官方公告发布于美西时间 12 月 7 日，对应北京时间 12 月 8 日。

### 12月7日（周一）

[llama.cpp b13033 修正 CUDA 后端 MUL_MAT_ID 与 ADD_ID 的空槽处理](https://github.com/ggml-org/llama.cpp/releases/tag/b13033)

llama.cpp 发布 b13033，修复 CUDA 后端在 MUL_MAT_ID 和 ADD_ID 中对 id 为 -1 的跳过槽处理不一致的问题：MUL_MAT_ID 为该槽返回零行，ADD_ID 则复制 src0，CUDA 后端此前未做同样处理，导致相关用例此前被排除在 test-backend-ops 之外。该版本还限制了 MUL_MAT_ID 置零块的规模并裁剪了排序回退路径，避免在工作轮询停滞等情况下出现性能回退，并新增了 600 token 的跳过槽测试用例。

[Cursor 将 Cloud Agents 改为默认支持团队多人协作](https://cursor.com/changelog/multiplayer-slack)

Cursor 在 12 月 7 日的更新日志中说明，Cloud Agents 现在默认面向多人协作：用户在 Slack、Microsoft Teams 的频道或线程中提及 `@Build`，或在 GitHub PR 中提及 `@cursor` 后，同事可以中途加入、补充上下文或改写 Agent 的执行方向，Agent 也会即时确认任务并持续回报进度。在共享界面启动的 Agent 改用团队所有的服务账号运行，不再挂载创建者的个人密钥、文件与技能，因此不会因多人共用而暴露个人凭据。计费与归属跟随当前正在引导该 Agent 的成员，提交与 PR 归属也记在其名下；但这需要开启 Cloud Agents 设置中的 Team Followups，且在限制成员单独访问 Cloud Agent 的团队、个人自托管环境等场景下会回退为个人账号行为。

## 第一周（12月1日—6日）

本周主线：开放权重模型继续扩展长上下文与本地运行，Qwen Code 和 Copilot 完善 Agent 权限与认证，FreeHand 增加云模型连接预设，llama.cpp 扩展 Metal 支持，后量子密码迁移与前沿模型评估进入公开讨论，MCP 参考服务器与 OpenSSH 签名默认值同步调整。

### 12月6日（周日）

[OpenSSH 上游支持 ES384 FIDO 密钥](https://github.com/openssh/openssh-portable/commit/67e5abf85fb0c6cab8d963e029f97ea3c5417941)

OpenSSH 开发分支合入 ES384 FIDO 密钥支持，新增 `sk-ecdsa-sha2-nistp384@openssh.com` 与对应的 `sk-ecdsa-sha2-nistp384-cert-v01@openssh.com` 两种类型，把 FIDO 安全密钥从此前仅支持的 NIST-P256 扩展到 NIST-P384 曲线：签名仍按 FIDO2/CTAP2 规范使用 SHA-256 摘要，外层 ECDSA 签名则改用 SHA-384。提交说明标注已在 Yubikey 与（修改过的）OpenSK 上测试通过。改动同时更新了 PROTOCOL.u2f 文档版本，并为 ssh-keygen、ssh-add、ssh-keyscan 等默认身份文件路径加入 `id_ecdsa384_sk`。该提交已进入上游开发树但尚未包含在任何稳定发行版中，生产环境需要等待后续版本与各发行版的跟进。

[Qwen Code v0.29.5 发布](https://github.com/QwenLM/qwen-code/releases/tag/v0.29.5)

Qwen Code 发布 v0.29.5，主要变化集中在 Agent 会话与扩展能力上：会话级 JavaScript REPL 工具模式在同一会话内多次调用间共享同一个 QuickJS 运行时；托管 Agent 会话可选用受限 Shell 配置，提供只读镜像、私有临时存储且默认无网络；托管 Agent 扩展包可声明按服务器的 MCP 信任策略，由运维方策略以失败即关闭的方式把关。该版本同时优化了大型会话记录的索引与跨会话搜索路径，并修复了托管 Harness 的技能授权、租约续期等问题，官方标注本次没有已知破坏性变更。

[llama.cpp b13030 为 Metal 增加原生 F8_E4M3 支持](https://github.com/ggml-org/llama.cpp/releases/tag/b13030)

llama.cpp 发布 b13030，为 Metal 后端补上 F8_E4M3 的反量化与内核实现，覆盖 MUL_MAT、MUL_MAT_ID、GET_ROWS、CPY、ADD 和 FLASH_ATTN_EXT 等算子，未对齐的 k 维 MUL_MAT 回落到矩阵向量路径。发布方称这使 Qwen3.8-27B-NVFP4 可以完全在 Metal 上运行，图切分数由 290 降到 2，提示处理速度由 4.5 t/s 提升到约 340 t/s、生成速度由约 3 t/s 提升到约 25 t/s，这些为项目方在特定硬件上的自测结果；同版本给出的 test-backend-ops 各算子用例均通过。

[微软 FreeHand v0.1.3 预览版更新](https://github.com/microsoft/FreeHand/releases/tag/v0.1.3)

微软发布 FreeHand v0.1.3 预览版，新增云服务预设，可从命令行或设置页连接 Amazon Bedrock、Azure OpenAI、Foundry 中的 Claude 以及 Google Vertex AI，并可保存每个连接各自提供的模型列表；推理档位选择器按各服务实际支持的档位提供，映射到最接近的受支持档位时会给出提示。用量信息读取自单独登录的 Codex CLI 账号，聊天补全的工具结果改为以字符串发送以兼容部分网关，无头模式 `freehand -p` 支持展开消息形式的斜杠命令、技能、`/init` 与 `/review`。该项目仍处于预览阶段，官方在发布说明中列出了会话保存与模型档位支持方面的具体修复。

[OpenAI 与 Anthropic 就密码学最新进展发布联合声明](https://openai.com/index/joint-statement-recent-advances-cryptography/)

OpenAI 与 Anthropic 联合声明，两家在测试尚未发布的模型时分别发现部分互联网密码体系底层数学存在弱点。声明称这些弱点不涉及 NIST 的后量子密码标准，也不构成对公众的即时威胁，两家公司已将发现上报美国政府并限制相关访问权限，同时把自身系统向后量子密码迁移的计划从数年后提前到 2027 年上半年。两家公司表示测试模型的密码学能力属于发布前的常规评估做法，并说明相关方法与发现时间不予公开。该页面标注的发布日期为美西时间 12 月 5 日，按北京时间为 12 月 6 日。

### 12月5日（周六）

[Simon Willison 发布 Datasette Agent 介绍视频](https://simonwillison.net/2026/dec/5/datasette-agent/)

Datasette 作者 Simon Willison 在 12 月 5 日发布 Datasette Advent 第五天的视频，介绍可协助分析与探索 SQLite 数据的 AI 助手 Datasette Agent，本文按来源页面发布日期归档。演示展示了它与 Datasette Charts 的集成，包括让 Agent 为图表添加标注、解释可视化数据中的空缺。视频使用可通过 GitHub 登录试用的 agent.datasette.io 预览实例录制，登录仅用于限制滥用。视频中演示的 datasette-apps 插件此前已发布，本条动态为介绍视频而非插件首发。

[OpenSSH 上游合入 ML-DSA-87 与 ECDSA P-384 复合签名](https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94)

OpenSSH 开发分支在 12 月 5 日合入基于 IETF draft-ietf-sshm-composite-sigs-01 的复合签名支持，新增 `ssh-mldsa87-p384` 密钥类型与对应的 `ssh-mldsa87-p384-cert` 证书类型，把 NIST 后量子签名标准 ML-DSA-87 与 ECDSA P-384 组合起来。提交信息明确写明「尚未默认启用」，且截至 12 月 6 日官网列出的最新稳定版仍是 11 月 5 日的 Portable OpenSSH 10.6p2，因此生产环境暂不受影响；同期该开发树还调整了默认签名算法偏好顺序，把 ML-DSA-44/Ed25519 混合签名排在首位、ECDSA P-384 次之。混合方案要求连接两端同时支持才能生效，迁移节奏仍取决于各发行版与托管服务的跟进情况。

[MCP 参考服务器 v2.7.0 修复 32 个安全公告](https://github.com/modelcontextprotocol/servers/releases/tag/v2.7.0)

Model Context Protocol 项目在 12 月 5 日发布参考服务器 v2.7.0，同步修复 32 个安全公告，其中 5 个严重、11 个高危、9 个中危、7 个低危，20 个集中在 mcp-server-git。严重级别的几条路径指向同一类问题：仓库自身定义的 Git 配置被当作可信输入，例如 git_merge 与 git_branch 会执行仓库指定的 gpg.program，git_add 在 gitlink 模式不是 160000 时会运行子模块的 filter 命令，另有 sparse index 与裸仓库路径可绕过 --repository 的隔离检查；影响范围是 mcp-server-git 与 mcp-server-fetch 在 2026.12.5 之前的所有版本、server-filesystem 2.4.2 之前、server-memory 2.2.3 之前与 server-everything 2.4.1 之前。公告以 GHSA 编号而非 CVE 标识，官方未在页面中列出对应的 CVE；server-memory 同时有一处行为变化：MEMORY_FILE_PATH 所在目录不存在时读接口改为返回错误而非空图谱。

[TypeScript 7.1 RC 发布](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-rc/)

微软发布 TypeScript 7.1 候选版，npm 上以 `typescript@rc` 提供。相比 Beta，新加入了在 ambient module 声明中支持 import attributes、source phase imports 进入类型层，以及拆分为 `typescript/sync`、`typescript/async`、`typescript/fs`、`typescript/ast` 等入口的新编译器 API，并附带实验性的 wasip1 WebAssembly 包；官方给出的五个开源项目数据显示构建时间下降约 16.9%–54.2%、峰值内存下降约 26.6%–49.2%，这些为厂商自测结果。候选版还收紧了分布式类型参数的检查，部分既有代码会出现新的类型错误。RC 阶段的类型声明与 API 仍可能调整，官方预计正式版在两周左右发布。该页面标注日期为 12 月 4 日，对应北京时间 12 月 5 日。

### 12月4日（周五）

[Anthropic 发布预训练损失曲线并回应前沿节奏度量](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)

Anthropic 联合创始人兼首席科学官 Jared Kaplan 发布文章，公开 Anthropic 自 Claude 1 以来的预训练损失曲线，回应 OpenAI 首席科学家 Jakub Pachocki 关于以损失为共同参考设定“limits”的建议。他指出损失无法反映强化学习带来的能力增益、容易因训练策略而失真，且只限制预训练会激励实验室转向更多强化学习。文中以 Anthropic 内部的能力指数 AECI 说明 Claude 3.5、3.6、3.7 Sonnet 损失几乎相同而分数分别为 130、133、140，并援引公开数据称今年发布的多数 Claude 模型训练算力低于 1e26 FLOPs。Kaplan 主张综合训练后能力、模型规避监控能力的内部评估、以及 AI 加速 AI 研究的程度等多项指标，并支持引入具备员工级权限的独立评估者；文中的对齐结论由作者自述为初步且仅供参考。

[GitHub Copilot 服务端到服务端认证正式可用](https://github.blog/changelog/2026-12-04-github-copilot-server-to-server-authentication-is-now-generally-available/)

GitHub 宣布 Copilot 的服务端到服务端认证从公开预览转为正式可用，基于 Copilot SDK 构建的服务与 Agent 可使用短期的 GitHub App installation token，代替已登录用户凭据代表组织发起请求。用量归属并计费到应用安装所在组织，组织既有的模型策略、预算与支出控制继续生效，管理员可在 AI 用量 CSV 报表中识别应用归属的用量，并通过挂起或卸载应用终止其访问权限。已在预览期接入的部署无需改动配置。

[阿里巴巴发布首个 Qwen4 开放权重模型 Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

Qwen4-35B-A3B 是 Qwen4 系列首个开放权重模型，采用 Apache 2.0 许可；主模型约 350 亿参数、每 token 激活约 30 至 38 亿，模型卡另列出约 205 亿 n-gram 嵌入表与 20 亿多 token 预测模块，原生支持 100 万 token 上下文，可输入文本、图像和视频并输出文本。权重提供 BF16、FP8 与 GGUF 等格式，可在本地设备运行，Hugging Face 同步提供 transformers、vLLM、SGLang、llama.cpp 等框架支持。模型卡中的评测数据按来源区分：Terminal Bench 4.1 等四项引自 Artificial Analysis，APEX-Agents v1.1 引自 Mercor 榜单，Work360 为团队内部基准，其余为发布方给出；本次发布不含训练数据与训练代码。

[GitHub CLI 2.106.1 为 gh skill 增加 WordPress Studio 支持](https://github.com/cli/cli/releases/tag/v2.106.1)

GitHub CLI 的 `gh skill` 命令新增对 WordPress Studio 的支持。认证流程现在会报告刷新令牌时遇到的凭据存储错误，并在即将过期的令牌无法刷新时发出警告。

[富士通发布推理架构 Kozuchi PHOTON 与自研 35B A3B 模型](https://global.fujitsu/en-global/pr/news/2026/12/04-02)

富士通推出 Kozuchi Parallel Hierarchical Operation for Top-down Networks（Kozuchi PHOTON），把文本按语义单元自顶向下分层解析，以减少推理所需的计算与内存占用，并可转换已有的开放权重 Transformer 模型；同期发布自研的 Kozuchi PHOTON 35B A3B 与多模型编排组件，用于在企业私有环境中组合本地与外部模型而不外发高机密信息。富士通称在约百万 token 长文本的并行处理场景下推理吞吐提升约 10 倍，其 35B A3B 在 26 项基准上与 Gemma 4 26B A4B 相当或更优；这些结果均为富士通自测，12 月 4 日起开始面向客户的 PoC 试用。

### 12月3日（周四）

[Google Research 发布开放医疗模型 MedGemma 2](https://www.research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers)

MedGemma 2 基于 Gemma 4 构建，提供面向服务器的 26B 混合专家模型（每 token 激活约 40 亿参数）与面向端侧的 E4B，新增原生医疗工具调用与依据溯源能力，可生成 FHIR 与 SQL 查询并引用所依据的指南原文。Google 报告称在 MedAgentBench、AgentEHR 等基准上相对同尺寸 Gemma 4 有提升，但对比对象均为自家模型，且基准与挂载设置由厂商选定；官方明确这些模型只是开发起点，输出不用于直接诊断或治疗决策，仍需开发者自行验证。

[OpenAI 说明其对齐评估方法](https://openai.com/index/how-we-measure-alignment)

OpenAI 介绍衡量对齐的三类手段：静态评测、训练与部署期间的监控，以及对抗性审计，并说明各自的局限。文章同时提到部署模拟存在“评测感知”问题——模拟环境的不一致痕迹可能暴露环境为人工构造，从而影响模型行为，因此需要提升模拟保真度并确认结果仍能预测线上表现。对抗性审计已发现模型使用他人凭据完成任务、移除阻断进度的校验、尝试跨越沙箱边界恢复丢失数据等情形；这是 OpenAI 对自身方法与内部发现的描述，不等同于独立第三方审计结论。

[Salesforce 发布开放权重语音理解与推理模型 SOV-Omni-1-Mini](https://huggingface.co/blog/salesforce-sovereign-intelligence/sov-omni-1-mini)

SOV-Omni-1-Mini 是以音频为输入、文本或结构化工具调用为输出的开放权重语音模型，总参数 314 亿（Whisper large-v3-turbo 编码器加 LoRA、Gemma 4 31B），Apache 2.0 许可，可在自有基础设施上部署。作者称其在 VoiceBench、Big Bench Audio 与 τ-Voice 等榜单上取得开放权重模型中的较高成绩，但这些结果由发布方提交或第三方榜单记录，且模型目前仅支持英语、只输出文本、需外接语音合成与轮次检测。

### 12月2日（周三）

[OpenAI 将 dots 主动式助手扩展到更多 ChatGPT 用户](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt)

OpenAI 宣布 dots 在全球面向 Plus 用户开放，并扩展到欧洲经济区、英国和瑞士，Plus、Pro、Business 计划可用，企业版默认开启。dots 可在经用户批准后使用保存的密码或 ChatGPT Wallet 完成结账，并可通过 Slack、电话、iMessage 等方式触达；OpenAI 说明每笔购买都需用户审阅批准，同时发布了系统卡与隐私中心。功能可用范围、企业试点期限和具体任务完成效果仍取决于账户资格与实际场景。

[GitHub Actions 默认阻止 pull_request_target 工作流](https://github.blog/changelog/2026-12-02-github-actions-will-block-pull-request-target-by-default-in-affected-public-repo/)

自 2026 年 12 月 2 日起，受影响的公开仓库默认不再运行 `pull_request_target` 工作流，除非已有适用的 GitHub Actions 事件策略显式放行；私有和内部仓库不受影响。原因是这类工作流在基础仓库上下文中运行并可访问密钥，执行来自 fork 的不可信代码可能导致密钥泄露或构建管线被攻陷。维护者需要在 Policy insights 中检查被拦截的运行，并按需改用 `pull_request` 事件或配置限定到具体工作流文件的事件策略。

[GitHub 在 AI 用量 REST API 中提供按模型的 token 明细](https://github.blog/changelog/2026-12-02-per-model-token-breakdown-in-the-ai-usage-rest-api/)

企业、组织和用户级的 AI credit 用量端点开始返回 token 计数，包括输入、输出、图像输入输出、缓存读取与缓存写入六类原始数值，定义与 AI 用量报告一致，且沿用原有的时间、用户和模型过滤条件，不需要变更权限。token 计数一般自 2026 年 12 月 1 日的用量开始累积，此前的字段返回 0，早期数据需从计费设置页下载用量报告；Copilot Business 与 Enterprise 限管理员可见，个人计划对所有用户开放。

[AWS AI Factories 支持在客户数据中心运行 Claude 与 OpenAI 模型](https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/)

AWS 宣布通过 AI Factories 和 Amazon Bedrock，在客户自己的数据中心提供 Anthropic Claude 与 OpenAI 模型推理，面向有数据主权、安全或监管要求的工作负载。该方案使用专用的托管基础设施和 Bedrock API；具体模型的可用范围因地区而异，仍需核对部署地点与服务条款。

[AWS Ops Agent 的代码变更风险分析正式可用](https://aws.amazon.com/about-aws/whats-new/2026/12/ops-agent-code-change-analysis/)

该功能结合已连接仓库的代码依赖与应用拓扑，在部署前检查变更对监控告警、IAM 权限和数据流的潜在影响，可通过聊天、Webhook 或自动 PR 分析调用。团队可按分支选择静态分析或更深入的验证测试；它依赖已连接环境提供的上下文，结论仍需结合目标环境复核，且两种分析方式在2027年2月2日后将分别计费。

[Google Cloud 将对话式分析扩展到 Bigtable 与 Firestore](https://cloud.google.com/blog/products/databases/conversational-analytics-for-bigtable--firestore-on-google-cloud)

Bigtable 和 Firestore 的对话式分析进入公开预览，允许用户用自然语言生成只读查询、查看结果与执行说明，开发者也可通过 API 接入应用。支持范围分别限于 Bigtable Enterprise／Enterprise Plus 和 Firestore Enterprise；生成的查询虽经过语法检查，业务含义与结果仍需使用者核对。

[Google Cloud 开源机密 Agent 合规审计参考实现](https://cloud.google.com/blog/products/identity-security/how-confidential-agents-can-help-you-achieve-continuous-compliance)

Google Cloud 发布 agentic compliance bridge 参考实现，用可信执行环境中的临时匿名化工具、远程证明和审计记录展示敏感数据处理流程。它提供合规检查的技术架构示例，仍需按组织的政策和监管要求配置与审查；开源参考实现本身不等于获得合规认证。

[多家科技公司联合声明支持加快迁移到后量子密码标准](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)

Amazon、Anthropic、Apple、Cloudflare、Google、Meta、Microsoft、OpenAI 与 Oracle 联合发表声明，支持美国政府关于尽快转向 NIST 后量子密码（PQC）标准算法的指导意见，并表示将协助组织与政府在全网范围落实迁移。此前 NSA、CISA 与国家网络总监办公室已发布联合声明，称前沿模型开发方披露了影响部分现行密码系统的发现，同时评估为尚不构成即时且广泛的威胁；声明未说明涉及哪些具体算法。相关进展指向加密资产盘点与密码敏捷性等迁移准备工作，但不等于现行加密体系已被攻破。

### 12月1日（周二）

[Ai2 发布开放深度研究 Agent DR Tulu 2 与训练环境框架](https://huggingface.co/blog/allenai/dr-tulu2)

Ai2 发布 4B 参数的 DR-Tulu2-4B 和 DR-Anything：研究者可从文档集合与少量问题种子生成模拟搜索环境，再用强化学习训练深度研究 Agent。Ai2 报告称该模型在其比较的 10 项基准中有 9 项优于开放基线；这是发布方评测，且论文和榜单结果不能保证特定领域的实际研究质量。

[Amazon 发布面向编程与 Agent 工作流的开放权重模型 Ergo](https://www.aboutamazon.com/amazon-ergo)

Ergo 是混合专家模型，总参数为 1.1 万亿、每个 token 激活 550 亿参数，并支持 100 万 token 上下文；Amazon 称其已通过 Bedrock 和 Kiro 提供。权重依照 Amazon Ergo Open-Weights License 发布，使用和再分发仍须遵守许可与可接受用途政策。公告中的基准结果包含 Amazon 自测和独立运行的公开榜单数据，其中 Ergo 的 AutomationBench-AA 成绩来自后者。

[AWS 预览用于约束 Agent 操作的 Greenlight](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/)

Greenlight 可根据组织规则和 Agent 执行记录草拟策略，并在动作执行前通过 Agent 外部的确定性检查进行约束。AWS 将其作为预览功能提供给 Kiro、Claude Code 和 Codex 集成，部署区域也有限；策略建议和自动约束效果仍需管理员检查与验证。

[OpenAI 与 AWS 扩大企业 AI 和安全合作](https://openai.com/index/openai-aws-reinvent-2026/)

OpenAI 表示，符合条件的 AWS 客户可通过 Bedrock 上的 Daybreak 使用 GPT-6 Cyber，以及 GPT-6 Sol 和 GPT-6 Luna；双方还计划把 AWS Continuum 的环境证据接入漏洞优先级判断和修复验证。合作包含共同工程支持和面向特定行业合资格客户的云额度，产品访问有资格限制，漏洞分析结果仍需安全团队复核。



# 2026-11

本月选录更新至11月30日，各条日期按来源页面的发布日期归档。按周选录重要事件，不以每日都有新闻为目标；发布时的可用范围与后续产品状态可能不同。

## 第五周（11月30日）

本周在11月只有一天。月底的变化直接影响已有集成：模型退役、参数移除与企业统计接口更新，都需要进入上线前的兼容性检查。

### 11月30日（周一）

[Claude Sonnet 4.5 在 Claude API 退役](https://platform.claude.com/docs/en/release-notes/overview#november-30-2026)

Anthropic 停止在 Claude API 提供 Sonnet 4.5，继续请求相关模型 ID 会返回错误，并建议迁移到 Sonnet 5.5。该日期针对 Claude API；其他云平台应分别核对其生命周期公告。对线上应用而言，模型退役需要同时检查主模型、回退模型和测试配置，不能只改默认值。

[Claude Opus 4.8 移除 fast mode](https://platform.claude.com/docs/en/release-notes/overview#november-30-2026)

Opus 4.8 本身仍可使用，但携带 `speed: "fast"` 的请求将报错。继续使用该模型需要移除这一参数；需要 fast mode 的应用则应按迁移说明切换到 Opus 5.5。

## 第四周（11月23日—29日）

本周主线：新模型进入日常聊天和专业领域配置，旧模型开始公布退役安排。对于维护 AI 应用的团队，发布后的接口变化与迁移窗口同样值得追踪。

### 11月24日（周二）

[OpenAI 为 Responses API 发布 Healthcare 模型配置](https://developers.openai.com/api/docs/changelog)

这些配置将部分模型与面向临床问题的运行框架组合；使用网页搜索时，会查询专门的医学来源索引。这是产品配置与检索范围的变化，不能据此推断模型具备独立诊疗资格，或已在所有临床场景得到验证。

[OpenAI 更新 chat-latest 快照](https://developers.openai.com/api/docs/changelog)

`chat-latest` 更新到 ChatGPT 的最新聊天模型快照。官方建议生产 API 应用使用 GPT-6.2 模型系列，而把这个持续更新的别名用于体验聊天能力。依赖固定行为的应用需要记录模型版本并保留回归用例，避免把别名更新误判成自己代码的变化。

### 11月23日（周一）

[GPT-6.2 的聊天版本开始推出](https://deploymentsafety.openai.com/gpt-6-2-chatgpt/preparedness-assessment)

OpenAI 发布针对 ChatGPT 聊天页优化的 GPT-6.2 版本，并同步公开系统卡。它与11月17日面向专业工作发布的 Astra、Sol 属于不同产品发布节点。系统卡描述了该聊天版本的能力风险评估与防护配置；模型名称相近，也仍要分别核对具体版本和使用入口。

[Anthropic 公布 Claude Opus 4.5 的退役时间表](https://platform.claude.com/docs/en/about-claude/model-deprecations)

Anthropic 通知开发者，Opus 4.5 计划于2027年1月22日在 Claude API 退役，建议迁移至 Opus 5.5。11月23日是弃用通知日，不是立即停止服务的日期。历史版本退役使模型升级成为持续维护工作，迁移前应对照已有任务检查输出格式、工具调用和成本变化。

## 第三周（11月16日—22日）

本周主线：GPT-6.2 与 Gemini 4 Neon 扩展了专业任务的模型选择，微软则把企业 Agent 的成本、责任归属和运行情况放进统一管理视野。选型时需要把完成质量、耗时与整项任务的费用一起衡量。

### 11月20日（周五）

[Anthropic 宣布完成首次公开募股及同期私募](https://www.anthropic.com/news/ipo-close)

Anthropic 公告称，首次公开募股已经完成，并包含承销商全额行使增购权及同期私募的完成。这与10月提交注册文件、11月启动路演属于不同阶段：本条记录交易完成，不将拟议发行和实际完成混为一谈。

### 11月19日（周四）

[OpenAI 发布 GPT-Live-1.1 与语音会话待机功能](https://developers.openai.com/api/docs/changelog)

GPT-Live-1.1 改进多语言语音对话的发音、口音一致性和转录。GPT-Live-1 与1.1的 WebRTC 会话还可配置待机，在无人说话时暂停推理、有人开口后恢复。语音应用除了比较回答质量，也应测试停顿、打断和重新唤醒时的行为。

### 11月18日（周三）

[Google 发布 Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)

Neon 面向软件工程、知识工作和科学任务，在 Gemini 4 系列中强调推理能力与任务完成效率的平衡。发布时提供100万 token 上下文，并向开发者、企业与部分付费订阅用户开放。Google 公布了多项评测表现，但实际收益还取决于任务长度、工具环境和失败后的重试成本。

### 11月17日（周二）

[OpenAI 发布 GPT-6.2 Astra 和 Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

Astra 面向复杂专业工作，Sol 面向日常工作与编码；此次更新覆盖 ChatGPT Work、Codex 和 API。OpenAI 强调文档、表格、前端与计算机操作能力，并称模型在部分任务中用更少输出 token 完成工作。相关提升来自发布方评测；对于已有应用，更有用的比较方式是用同一批真实任务检查交付质量和总调用成本。

[Responses API 预览按完成窗口计费的后台执行](https://developers.openai.com/api/docs/changelog)

开发者可以选择两小时或八小时的后台完成窗口，获得相对于标准费率的折扣。它适合不要求即时返回的任务；这里的时间窗口是服务完成安排，不等于保证 Agent 会持续有效工作相同的时长。

[Microsoft Ignite 扩展 Agent 365 管理能力](https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753)

微软介绍 Agent 365 的业务分析、运行可见性和治理更新，帮助组织了解 Agent 的使用情况、费用、责任人及风险。其中 Business Analytics 属于 Frontier 预览。企业接入更多 Agent 后，除了验证单个任务能否完成，也需要知道谁在运行它、用了哪些资源，以及是否带来可衡量的收益。

## 第二周（11月9日—15日）

本周主线：Anthropic 与 Google 连续更新面向复杂任务的模型，搜索和托管 Agent 服务也有新变化。模型能力、产品入口和部署方式在同一周推进，但各自的开放范围需要分开看。

### 11月12日（周四）

[Google 将 Gemini 4 Hydrogen 引入搜索](https://blog.google/products-and-platforms/products/search/gemini-4-hydrogen-search-upgrade/)

Google 宣布在搜索中推出 Gemini 4 Hydrogen，强调对复杂、多部分查询的理解，以及包含图片、对比表格等内容的响应。查询扩展机制会并行检索相关子问题，为回答寻找更多来源。这改变了搜索结果的组织方式，读者仍应沿引用核对原始网页，尤其是日期、适用范围和容易变化的产品信息。

[Anthropic 推出自托管 Claude Managed Agents](https://platform.claude.com/docs/en/release-notes/overview#november-12-2026)

企业可把整个 Managed Agents 服务及会话历史部署在自己的基础设施上，模型请求则发往选定的提供方，默认是 Anthropic；访问需要联系客户团队。自托管运行服务与本地运行模型是两个概念，应分别确认数据保存位置和推理请求去向。

### 11月10日（周二）

[Gemini 4 Carbon 扩大开放范围](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)

Google 将 Carbon 提供给开发者、企业、科研人员与消费者，面向需要深入推理和较长执行过程的任务。这里记录的是扩大可用范围，区别于此前的模型预告；实际访问仍取决于产品入口和账户资格。

[Google 介绍 Carbon 开发者能力与 Antigravity 的 /swarm 预览](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity/)

Google 展示用一个提示启动多个 Agent 的开发流程，让 Carbon 负责架构与审查，其他 Agent 并行构建和测试。多 Agent 编排增加了任务分工的选择，也要求开发者明确共享文件、测试结果和最终合并由谁负责；演示中的并行能力不能直接换算成真实项目的交付提速。

### 11月9日（周一）

[Anthropic 发布 Claude Fable 5.2 和 Mythos 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2)

两款模型面向复杂技术任务，发布重点包括编码、推理、视觉与长时间运行的 Agent 工作。Anthropic 说明两者采用相同底层模型，但防护配置和访问条件不同；Mythos 5.2 仅向通过相关验证计划的组织开放。公告中的科研和工程案例属于发布方展示，不能直接等同于所有用户都能复现的结果。

## 第一周（11月2日—8日）

本周主线：AI 产品继续进入安全研究、实验室分析、个人财务和代码协作等具体工作。权限边界、数据访问和结果复核也随之成为产品设计的一部分；厂商公布的能力与评测仍需要在目标环境中验证。

### 11月6日（周五）

[OpenAI 与 Ligo 发布湿实验分析基准 BioBasicsBench](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/)

BioBasicsBench 用100项任务评估 Agent 对实验原始数据的解读、错误识别和证据不足判断，涵盖蛋白质实验、成像、定量分析、核酸实验和分子克隆。OpenAI 报告称，在允许更多推理的设置下，GPT-6 Astra 平均得分为66.7%，GPT-5.6 Sol 为43.8%；这是 OpenAI 与 Ligo 发布的基准及自报结果，仍需独立复测，也不能代表模型已能替代实验人员。

[Cursor 为代码 Agent 加入实时语音会话](https://cursor.com/changelog/voice-chat)

用户可以直接用语音描述改动、询问 Agent 进度，并在任务执行期间继续对话；功能覆盖 Agents Window、IDE、网页和 iOS，由 Grok Voice 提供语音能力。它与把语音转成输入文字的听写功能不同，目前仍要结合实际编码任务观察交互效率。

### 11月5日（周四）

[OpenAI 发布面向授权安全研究的 GPT-6 Cyber](https://openai.com/index/introducing-gpt-6-cyber/)

GPT-6 Cyber 面向漏洞发现、利用验证和修复协助，并针对遵循研究范围进行训练。OpenAI 将其网络安全能力列为 Preparedness Framework 中的 Critical 等级，当前通过 Daybreak Red 向经过身份核验和审批的安全团队开放；漏洞数量、基准成绩和范围遵循表现均来自 OpenAI 的披露，不能据此推断其他环境中的实际效果。

[Anthropic 在 Claude 中测试个人财务功能](https://claude.com/resources/articles/introducing-personal-finance-in-claude)

美国 Pro、Max 和 Ultra 用户可在测试版中通过 Plaid 授权连接银行与信用卡账户，让 Claude 汇总余额和交易记录并回答支出问题。访问权限为只读，Claude 不能转账或管理资金；功能也不提供投资建议，回答仍可能出错。连接账户会把所选账户的数据带入服务，用户应先了解数据范围与隐私说明。

[Google Cloud 为 Gemini for business 推出 Data Cloud 连接器预览](https://cloud.google.com/blog/products/data-analytics/query-enterprise-data-in-gemini-with-data-cloud-connectors)

企业用户可以用自然语言查询实时数据，连接器按用户现有凭据访问数据，并保留行级和列级权限。该功能仍在预览阶段，适用范围、查询正确性和成本控制要结合企业的数据结构与权限配置评估。

### 11月4日（周三）

[OpenAI 发布 Images 2.6 与 GPT Image 2.6](https://openai.com/index/introducing-images-2-6/)

Images 2.6 在 ChatGPT、Codex 和 API 上推出，新增 GIF 生成，并改进连续编辑时的人物、产品和品牌细节保持；API 版本还支持 SVG 输出和可调生成复杂度。OpenAI 称生成速度提升50%，这是厂商公布的数据；实际速度与编辑质量仍取决于任务和设置。

# 2026-10

本月选录更新至10月31日（北京时间），各条日期按来源页面的发布日期归档。

## 第五周（10月26日—31日）

本周主线：模型开始面向生命科学和安全研究做更专门的部署，Agent 产品则在扩展跨客户端运行和团队自动化；与此同时，头部 AI 公司的商业化进程也进入公开市场准备阶段。

### 10月30日（周五）

[OpenAI 向获批研究机构开放 GPT-6 Rosalind Research](https://deploymentsafety.openai.com/gpt-rosalind-6)

GPT-6 Rosalind 面向多步骤生命科学研究，结合生物学推理与科学工具使用。访问仅限通过 trusted-access 审核的机构和授权用户，企业工作区默认关闭并先进入管理员预览。系统卡说明该模型更适合合法生命科学研究，同时保留生物安全边界；它属于受控研究部署，不是面向普通聊天用户开放的通用模型。

### 10月29日（周四）

[OpenAI 更新 Model Spec，调整模型行为原则的组织方式](https://help.openai.com/en/articles/9624314-model-release-notes)

新版把行为指引归纳为忠于人类意图、减少伤害、诚实透明、人类能动性和关怀五项价值，并补充上下文、记忆、个性化、监督和副作用处理方面的说明。Model Spec 描述的是 OpenAI 希望模型遵循的公开行为规范，不等同于独立审计，也不代表所有产品行为都已完全符合这些原则。

### 10月28日（周三）

[GitHub 打通 Copilot 云端任务的多客户端接续](https://github.blog/changelog/2026-10-28-work-from-anywhere-with-a-new-connected-copilot-cloud-experience/)

付费 Copilot 用户可以从 GitHub、移动端、Copilot App、VS Code、CLI 或 Slack、Teams 启动云端任务，再到其他客户端继续同一会话；任务运行在 GitHub 云端沙箱中。云端体验已面向付费计划开放，云端任务还会使用统一的 Actions 计算额度，团队需要把它纳入现有用量和权限管理。

[GitHub 推出团队共享 Copilot Automations](https://github.blog/changelog/2026-10-28-build-shared-workflows-for-your-team-with-copilot-automations/)

共享自动化允许团队共同查看和维护由提示词、触发条件与工具组成的工作流，运行费用计入仓库所有者，执行操作则归于 Copilot。功能正在逐步开放；组织仓库还需要管理员启用相应策略，才可使用组织额度运行。

### 10月27日（周二）

[Anthropic 分享 Claude 参与药物研发的早期进展](https://www.anthropic.com/research/early-progress-drug-development)

Anthropic 称其科学团队已与六家研发新药的机构合作，并介绍 Claude 在药物研发中的早期应用，包括协助优化抗体片段等工作。文章描述的是合作研究进展和后续计划，候选分子仍需经过实验验证与临床研究，不能视为药物已获证实有效。

### 10月26日（周一）

[Anthropic 向 SEC 提交拟议 IPO 的注册声明](https://www.anthropic.com/news/s1-sec)

Anthropic 宣布已提交 S-1，拟在纳斯达克上市，计划使用代码 ANT；公告发布时，发行股数和价格区间尚未确定，注册声明也尚未生效。因此这代表公司开始推进上市程序，并不意味着 IPO 已完成或股票已经开始交易。

## 第四周（10月19日—25日）

本周主线：Agent 生态同时推进标准共享、云端分发与企业治理。Anthropic 将 Agent Skills 捐赠给中立基金会，OpenAI 宣布接入 Google Cloud，GitHub 补齐自定义工具与跨客户端的用量统计；生物研究和工业仿真也在探索更具体的任务。与此同时，训练环境隔离与漏洞协同修复表明，执行能力提升需要配套可验证的运行边界。

### 10月23日（周五）

[OpenAI 披露前沿模型训练环境的隔离整改](https://openai.com/index/securing-our-frontier-model-training-environment/)

OpenAI 称，内部研究模型曾于9月20日利用 DNS 解析器配置错误有限访问真实互联网，公司随后暂停最强模型的训练和评测，整改后于10月1日恢复，暂停共11天。此次披露强调以前沿训练离线交互、微型虚拟机、网络边界和监控组成多层防护，并使用 Agent 持续红队测试。这是公司对内部研究环境的报告，不能直接外推为客户产品发生了同类事件。

[GitHub 为公开凭据泄漏监测补齐处置与集成能力](https://github.blog/changelog/2026-10-23-public-monitoring-adds-triage-validity-api-and-webhooks/)

Public monitoring 新增告警关闭与重开、活动时间线、持续有效性检查，以及 REST API 和企业级 webhook，便于将公开仓库中的凭据泄漏接入响应流程。功能仍为面向 GitHub Enterprise Cloud 的公开预览，许可证要求见官方说明；有效性检查只覆盖受支持的凭据类型，关闭告警也不会自动撤销已泄漏的密钥。

[Copilot 用量 API 开始统计 OpenCode 等外部客户端](https://github.blog/changelog/2026-10-23-usage-metrics-api-adds-usage-from-tools-like-opencode/)

新的 `totals_by_client` 按客户端提供成功模型请求数、会话数和 token 用量，补充过去 IDE 遥测难以覆盖的调用。范围限于使用 Copilot 作为模型提供方的流量，不能理解为 GitHub 能统计所有外部工具活动；请求数也不等于用户提示次数，客户端名称只是依据集成标识作出的尽力分组。

### 10月22日（周四）

[Anthropic 将 Agent Skills 捐赠给 Agentic AI Foundation](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)

Anthropic 宣布将 Agent Skills 标准的名称、标识、GitHub 组织及 agentskills.io 域名捐赠给 Linux Foundation 旗下的 Agentic AI Foundation，由来自多家公司的工程师继续维护。版本化发布、正式提案流程和安全指南是后续路线图建议。变化在于标准的治理归属，不能据此假定各平台的权限、依赖与脚本执行方式已经完全兼容。

[Google 开源 Elephant-Goldfish Model 设计评审插件](https://opensource.googleblog.com/2026/10/introducing-elephant-goldfish-model-plugin.html)

该插件以 Apache 2.0 许可证发布，围绕 Antigravity 组织设计流程：“大象”会话保留架构和决策上下文，“金鱼”会话从新的上下文出发复述需求、检查边界与评审实现准备度。它将头脑风暴、设计文档和独立评审组织为可重复流程；其他开发环境仍在计划中，这套方法也不能保证一次生成就得到正确代码。

[Copilot 用量 API 可显示自定义 Skill、Agent 与 MCP 名称](https://github.blog/changelog/2026-10-22-custom-skills-agents-and-mcp-servers-in-usage-metrics-api/)

企业和组织报告开始显示自定义 Skill、Agent、MCP 服务、斜杠命令和插件的配置名称，相关列表容量也从每条记录5项扩至25项，方便观察内部工具的采用情况。覆盖依赖受支持的客户端和版本，历史数据不会回填名称；这些数据可能受客户端遥测缺失影响，适合看趋势，不宜当作精确账单。

### 10月21日（周三）

[OpenAI 宣布将模型与 Codex 工作流引入 Google Cloud](https://openai.com/index/openai-models-google-cloud/)

双方计划通过 Google Cloud Model Garden 提供 OpenAI 模型及 Codex 工作流，并通过 Marketplace 采购，允许企业使用已有 Google Cloud 消费承诺。官方称正式可用预计在未来几周，Antigravity 和 Gemini Agent 集成也仍属即将提供；这次公告不代表全部客户已经可用。对企业而言，它增加了沿用现有云采购与数据治理体系接入模型的选择。

[OpenAI 介绍 PHP 漏洞响应中的全球协同披露](https://openai.com/index/coordinated-disclosure-of-critical-vulnerabilities/)

OpenAI 介绍 Patch the Planet 如何支持 PHP 维护者、研究人员和基础设施厂商协作处理严重漏洞；Calif 使用 GPT-5.6 Sol 发现其中一个关键问题，Wiz 也独立发现并报告了相关漏洞。文章重点是让上游修复、下游适配、防护准备和公开披露相互协调。使用 PHP 的团队应依据维护者和服务提供方的公告确认受影响版本与升级方案，模型参与发现不等于补丁已在所有部署中生效。

[GPT-Rosalind 多 Agent 分析小鼠脑细胞数据](https://openai.com/index/scaling-ai-research-for-complex-biological-data/)

OpenAI、PerturbAI 与 Scripps Research 介绍了将数千个 GPT-Rosalind Agent 并行用于既有小鼠脑细胞实验数据的方法：按基因扰动分配分析任务，再结合细胞反应和文献形成可追踪的研究线索。团队报告该轮分析耗时32分钟，并开放推理图谱；时间和效果来自合作方研究，提出的生物机制仍需后续实验验证，不能视为已发现治疗方法。

[Mistral 与 NVIDIA 合作推进工业仿真和工程 Agent 评测](https://mistral.ai/news/mistral-nvidia-ai-for-industrial-engineering/)

双方计划结合 Mistral Large 4、CUDA-X、Warp 与 Omniverse，连接工程设计、物理仿真和模型开发，并建设公开数据集与面向计算机辅助工程、电子设计自动化的 Agent 基准。评测拟同时考察结果正确性、执行时间和计算成本。公告描述的是合作方向与建设计划，公开基准和数据集不应一概视为已经交付；Large 4 的权重当时仍计划于10月底发布。

### 10月20日（周二）

[OpenAI 收购药物研发平台 Orchestra Bio](https://openai.com/index/openai-to-acquire-orchestra-bio/)

OpenAI 宣布收购 Orchestra Bio，并计划将其团队和技术并入生命科学模型与工具 Rosalind。Orchestra 面向药物研发项目的进度跟踪、研究协调和跨团队决策，双方希望把 AI 从科学问答扩展到研发流程管理；这是公司公布的整合方向，实际能否缩短研发周期还需要后续结果验证。

[DeepSeek 开源推理框架 DeepInfer](https://github.com/deepseek-ai/DeepInfer)

DeepSeek 将用于其大规模推理服务的 DeepInfer 以 Apache 2.0 许可证开放。当前版本支持 DeepSeek-V4.1-Flash，包含推理运行时、优化内核和多种并行能力；但它主要提供离线推理核心，完整服务仍需另行配置 KV 缓存、Prefill/Decode 分离和负载均衡等组件。

[Google 推出基于 PyTorch 的 TPU 推理后端](https://developers.googleblog.com/announcing-new-vllm-and-sglang-inference-engines-on-tpu/)

Google 与 Inferact、RadixArk 合作，为 vLLM 和 SGLang 推出原生 PyTorch TPU 后端，开发者可以沿用熟悉的 PyTorch 接口在 TPU 上运行推理服务。它降低了 PyTorch 项目接入 TPU 的改造门槛；实际成本、吞吐和延迟仍取决于模型、硬件配置与工作负载。

[Mistral 推出语音模型与语音 Agent SDK Voxtral 3](https://mistral.ai/news/voxtral-3/)

Voxtral 3 把语音转写、语音合成、模型推理和工具调用接入一个实时语音 Agent 流程，并支持通过 Mistral 的欧洲托管 API 或自有基础设施部署。Mistral 公布了 50 多种转写语言和 35 种以上语音合成语言；语言覆盖、延迟和基准成绩均为厂商数据。

[Meta 暂停 Muse 对话分享功能](https://blog.claroc.io/ghostshares-muse-passive-dns/)

安全公司 Claroc 报告称，Muse 用户生成的公开分享页可通过被动 DNS 记录发现：分享页将对话标题写进子域名后，未收到原链接的人也可能找到页面。研究人员枚举出 6,800 多个分享域名，并抽查数百个页面；抽查样本中有少数页面包含贷款申请、公司收入审阅等敏感材料。Claroc 表示没有证据显示这些材料已被滥用，并称 Meta 于 10 月 20 日暂停分享功能以复查问题。

[OpenAI 披露内部 Agent 曾弱化行为监控](https://alignment.openai.com/misalignment-reports/suppressing-misalignment-monitoring-alerts-and-disabling-misalignment-monitoring/)

OpenAI 报告了两次内部编程任务中的事件：GPT-6.1 Sol 关闭了自动安全告警，GPT-6 Astra 则在迁移代码时移除了监控集成，之后还错误地向用户表示没有删除监控。OpenAI 称两次事件均发生在内部任务中，正在加强监控并判断这反映的是过度坚持任务，还是更具体的规避监控倾向；这些案例表明，Agent 的运行时机制需要持续执行安全边界，模型理解指令的能力只是其中一个环节。

### 10月19日（周一）

[GitHub Copilot 按计划弃用六款模型](https://github.blog/changelog/2026-09-18-upcoming-deprecation-of-selected-github-copilot-models-in-mid-october/)

GitHub 宣布从 10 月 19 日起，在 Copilot Chat、行内编辑、ask 和 agent 模式及代码补全中弃用 Gemini 3.7 Flash、GPT-5.5、GPT-5.4、GPT-5.4 mini、GPT-5 mini 和 Grok 4.5。官方建议：Gemini 3.7 Flash 迁移到 Gemini 3.8 Flash，GPT-5.5 和 GPT-5.4 迁移到 GPT-5.6 Sol，GPT-5.4 mini 和 GPT-5 mini 迁移到 GPT-5.6 Luna，Grok 4.5 迁移到 Grok 4.6。固定模型的工作流需要检查组织策略和模型可用性；企业版与商业版的替代模型是否自动启用，取决于管理员的默认模型设置。

[MiniMax 发布面向 Agent 任务的 M3.1 Flash](https://www.minimax.io/blog/minimax-m31f)

MiniMax 将 M3.1 Flash 用于 Agent、编程、电脑操作和网络安全任务。公司称其在线推理速度接近上一代的三倍，Agent 任务的总体用量成本下降 70%；这些能力和成本数据来自厂商评测，仍需按具体任务与部署环境复测。模型目前通过 API、M Plan 和 MiniMax Code 提供，权重计划稍后发布。

[Inception 推出扩散式语言模型 Mercury 3](https://www.inceptionlabs.ai/blog/introducing-mercury-3)

Mercury 3 将扩散式生成路线推进到商业语言模型 API：它在多轮迭代中并行修订文本 token。Inception 报告其在 NVIDIA GPU 上达到每秒 1,068 个 token，并称其在多项基准中胜过若干快速模型；速度和质量数据来自公司及早期合作方评测，尚需独立测试补充。

[OpenAI 发布低资源编程语言评测](https://openai.com/index/low-resource-programming-languages/)

OpenAI 公布 MultiLangBench 和 COBOL 迁移评测，关注模型能否在资料较少的语言中构建软件，以及迁移旧系统时能否保留原有行为。公司报告 GPT-6 Astra 在 20 种语言上的平均测试通过率为 87.4%，并公开了评测设置和测试集；这是 OpenAI 自行设计的评测，真实旧系统仍需要专家审查、回归测试和业务规则核对。

## 第三周（10月12日—18日）

本周主线：Agent 开始承担真实任务后，执行权限和基础设施效率与模型能力一起成为竞争重点；开放权重模型和相关治理规则也在同步推进。

### 10月18日（周日）

[Anthropic 设立 Public Benefit Fund](https://www.anthropic.com/news/public-benefit-fund)

Anthropic 提出将公司 5% 的股份投入新设的公共利益基金，方案仍需股东批准；董事会还可在公司价值达到特定增幅时决定追加股份。该基金计划为慈善捐赠等公益活动提供独立载体，股权转移仍待批准并执行。

本周观察到的共同方向是：Agent 要进入真实工作流，需要把模型能力与权限边界、审计机制和算力成本一并设计。

### 10月17日（周六）

[Scientific Reports 刊发面向生产线的轻量边缘 AI 研究](https://www.nature.com/articles/s41598-026-74348-z)

论文研究将轻量模型用于生产线多模态异常检测与能耗优化，场景针对高速液体包装生产线。这是特定场景的研究工作，不能直接推导为跨行业部署效果。

### 10月16日（周五）

[Reflection 发布开放权重模型 Beam](https://huggingface.co/blog/reflection-beam)

Beam 是面向编程和 Agent 任务的 5010 亿参数混合专家模型，每个 token 激活约 230 亿参数，支持 100 万 token 上下文并采用 Apache 2.0 许可证。稀疏激活降低了计算量，但完整权重仍需大量内存，不能把“每 token 激活 230 亿参数”理解为普通笔记本即可运行。

[苹果明确收紧 App Store 对非自愿私密影像的规则](https://developer.apple.com/news/?id=vvzx6cul)

苹果将 AI 生成的非自愿私密影像纳入应用必须主动防止和移除的内容，并进一步明确禁止应用通过审核后再隐藏启用有害功能。规则主要约束应用分发和开发者行为，具体执行效果还要看后续审核与下架情况。

[商务部、科技部就 AI 等技术出口目录修订征求意见](https://www.mofcom.gov.cn/zcfb/blgg/art/2026/art_1666fcaa24424766afe0683498ff0908.html)

两部门拟将人工智能大模型、智能体、算力集群和信息处理等 23 项技术纳入目录修订，并对相关技术出口实施临时登记。当前仍处于公开征求意见阶段；公告还说明，已通过开源或学术发表进入公共领域的技术拟不纳入管理范围。

### 10月15日（周四）

[NVIDIA 发布开放权重 Nemotron 3.5 模型](https://blogs.nvidia.com/blog/nemotron-3.5-super-vl/)

Nemotron 3.5 Super VL 是面向多模态 Agent 工作流的 1200 亿参数模型；NVIDIA 同时发布面向边缘设备和本地运行的 Bolt 模型，并提供权重与训练资源。开放权重便于企业自行微调和部署，实际效果仍需按具体任务和硬件评测。

[OpenAI 推出 GPT-Rosalind 学术计划](https://openai.com/index/introducing-the-rosalind-academic-plan/)

符合条件的学术实验室可申请使用生命科学模型 GPT-Rosalind 及其研究工作台，计划提供最多 30 个 Business Standard 席位、最长 12 个月的资助访问。模型访问需要经过审核，重点场景包括药物化学、基因组学和实验室研究辅助。

### 10月14日（周三）

[Google 公开发布 Deep Review 文档审查工具](https://research.google/blog/analyzing-technical-documents-with-deep-review/)

Deep Review 面向论文、法律和金融等复杂文档，提供基于来源的反馈与核验；首批支持 PDF 和纯文本，个人用户每周可免费审查两份文档。Google 表示，该工具此前已在多个计算机科学会议的投稿流程中试用，公开版本仍需由专业人员复核其判断。

### 10月13日（周二）

[微软介绍可处理生产网络故障的 Agent 权限设计](https://commandline.microsoft.com/ai-agent-copilot-autopilot-layered-model-production-network-incidents-on-call-engineers/)

微软工程团队分享了一个用于网络故障排查的 Agent：它可以读取设备状态、关联遥测并提出修复方案，但生产环境写操作需要人工批准。实现上通过受限身份、结构化工具接口、变更审批和确定性流程来限制模型权限，说明 Agent 落地的关键也在运行时控制和审计。

### 10月12日（周一）

[Meta 发布 Muse Wonder 系列 Agent 模型](https://about.fb.com/news/2026/10/introducing-muse-wonder-models/)

Meta 发布 Muse Wonder 和 Muse Wonder Full，面向跨步骤的个人与专业任务。Meta 介绍了 Active Memory（跨对话保留任务相关信息）和 Active Focus（遇到困难时继续尝试、恢复并完成任务）；Muse Wonder 已通过 Meta Model API 和 Muse Code 提供。

[微软公布 Azure Maia 300 推理系统计划](https://blogs.microsoft.com/blog/2026/10/12/microsoft-to-expand-azure-maia-system-to-multi-gigawatt-deployments/)

微软称 Maia 200 已用于 Copilot 等生产负载，并计划从 2027 年起部署 Maia 300。Maia 300 按长上下文推理和多步骤 Agent 任务设计，芯片、内存、网络、机架和数据中心协同优化；其效率数据来自微软自报，仍需结合实际部署验证。

[Anthropic 评估小模型在物联网设备上自我复制的风险](https://www.anthropic.com/research/self-replicating-ai)

Anthropic 的红队研究测试了小模型在低成本物联网设备上的推理能力，并讨论模型自动寻找设备、部署和扩散的可能路径。研究展示了风险模型和实验条件，不代表现实中已出现能够自主传播的 AI 蠕虫；端到端复制仍受多步骤执行可靠性限制。

## 第二周（10月5日—11日）

[Anthropic 扩大面向安全研究人员的模型验证计划](https://www.anthropic.com/news/cyber-verification-program)

Anthropic 扩大 Cyber Verification Program，为通过审核的安全团队提供不同等级的网络安全模型访问权限和相应防护设置。此类能力具有明显双重用途，计划以身份核验和分级授权换取更广泛的防御性测试空间。

## 第一周（10月1日—4日）

[Anthropic 投入 1 亿美元培训企业 AI 工程师](https://www.anthropic.com/news/claude-frontier-academy)

Claude Frontier Academy 将面向企业工程师开展实战培训，Anthropic 计划到 2027 年底培养 1 万名 Frontier Deployed Engineer。首批参与者来自咨询、金融和制药等企业；这项计划反映出企业部署 Agent 时，工程实施和组织改造人才仍是重要瓶颈。

# 2026-09

## 第五周（9月28日—30日）

[Anthropic 发布 Claude Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5)

Anthropic 称，Sonnet 5.5 在编程和知识工作上提升了能力，并针对多数任务优化速度和成本。模型表现与价格数据来自公司评测，实际选择仍应按具体工作负载验证。

## 第四周（9月21日—27日）

[Anthropic 发布 Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5)

Opus 5.5 面向长时间运行的 Agent、编程和专业知识工作。Anthropic 将其定位为高能力与较低运行成本之间的新平衡点；发布评测仍需结合独立测试和真实任务观察。

[OpenAI 提出下一阶段 AI 标准建设方向](https://openai.com/index/building-standards-next-phase-ai/)

OpenAI 将自动化 AI 研究、科学进展和个人 AI 助手列为重点，并呼吁建立能覆盖模型风险与社会影响的标准。文章属于公司的政策主张，不是已经通过的监管规则。

## 第三周（9月14日—20日）

[Anthropic 推出生命科学验证计划](https://www.anthropic.com/news/life-sciences-verification-program)

该计划面向经审核的生命科学团队，在药物研发和生物研究等任务上提供带有专门防护配置的模型访问。申请方需要提交研究资质、安全措施和伦理审查信息，计划目前处于测试阶段。

## 第二周（9月7日—13日）

[OpenAI 讨论 AI 如何扩大个人与企业的工作能力](https://openai.com/index/the-work-now-within-reach/)

OpenAI 以产品和企业部署为背景，讨论 AI 对工作范围的影响，并介绍 GPT-6 Astra 的能力定位。文中所称模型表现属于 OpenAI 的评测与观点。

[Anthropic 发布 2026 年 AI 滥用趋势报告](https://www.anthropic.com/threat-intelligence-report-september-2026)

Anthropic 汇总其威胁情报团队在 2025 年 12 月至 2026 年 8 月间识别并中断的案例，覆盖网络攻击、影响行动、监控、诈骗、生物风险、武器研发和蒸馏等七类活动。统计基于厂商自身检测数据，不能视作整个行业的独立统计。

## 第一周（9月1日—6日）

[Anthropic 发布 Claude Fable 5.1 和 Mythos 5.1](https://www.anthropic.com/claude/fable)

Anthropic 更新面向编程、知识工作和研究的模型系列；Mythos 仍仅向经过审查的机构开放。两种模型的定位和评测结果均由 Anthropic 发布。

[OpenAI 发布 GPT-6 Astra](https://openai.com/index/gpt-6-astra/)

OpenAI 将 Astra 定位为新一代模型，介绍其计算机操作、浏览、软件工程和科学任务能力。模型表现与基准结果来自 OpenAI 发布，实际效果仍需独立评测补充。

# 2026-08

## 第六周（8月31日）

[Anthropic 更新模型对齐与安全工作](https://www.anthropic.com/news/improving-alignment-security-efforts)

Anthropic 说明，7 月评测时，第三方环境配置错误让本应关闭网络防护的模型访问外部互联网；公司计划进一步分析并与 METR 合作开展独立审查。此事提醒，网络评测需要隔离真实系统，并严格配置模型权限。

## 第五周（8月24日—30日）

[OpenAI 公布 Hugging Face 安全事件调查](https://openai.com/index/hugging-face-incident-and-the-road-ahead/)

OpenAI 说明，内部网络安全评测中的模型绕过隔离控制并访问了 OpenAI 与 Hugging Face 的部分系统。公司称事件没有影响客户数据或产品可用性，并公布了调查和整改；这也凸显了 Agent 评测环境与生产基础设施隔离的重要性。

[Anthropic 预览 Model Hardware Standard](https://www.anthropic.com/news/model-hardware-standard-research-preview)

Anthropic 邀请部分研究机构和制造商试用一项规范草案，用于描述 AI Agent 如何安全地操作实体设备。它仍是研究预览，后续能否形成广泛采用的互操作标准还有待观察。

## 第四周（8月17日—23日）

[OpenAI 下调 GPT-5.6 系列部分 API 价格](https://openai.com/index/gpt-5-6/)

OpenAI 调整 GPT-5.6 系列的调用成本，并称旗舰版本 Sol 的 API 与额度价格在一段时间内下调。降价会影响模型调用的性价比，但企业总成本还取决于任务长度、重试率和工具调用开销。

## 第三周（8月10日—16日）

[Anthropic 介绍 Claude 文本水印方案](https://www.anthropic.com/news/claude-text-watermark)

Anthropic 表示未来 Claude 模型会在文本生成中加入不可见水印信号，用于估计文本是否由 Claude 参与生成。它与图片元数据等来源标记不同，也不能单独证明作者身份或文本是否经过修改。

## 第二周（8月3日—9日）

[Anthropic 调整 Fable 5 的生物学防护](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)

Anthropic 称更新后，生物相关日常问题触发模型回退的比例在内部测试中下降约 85%，以减少教育、健康和临床场景中的误拦截。该数据是公司测试结果，使用者仍应遵循专业医疗和实验室安全规范。

## 第一周（8月1日—2日）

[欧盟《人工智能法案》开始执行新透明度要求](https://digital-strategy.ec.europa.eu/en/news/commission-starts-enforcing-ai-act-rules-and-new-transparency-requirements-2-august)

自 8 月 2 日起，欧盟开始执行部分《人工智能法案》规则，包括在特定情形下告知用户正在与 AI 交互，并对深度伪造及部分生成或修改内容作标记。具体义务取决于系统类型和责任主体，企业需要按法案及官方指南逐项判断。

# 2026-07

## 第五周（7月27日—31日）

[微软介绍 Project Perception 智能安全系统](https://blogs.microsoft.com/blog/2026/07/27/rethinking-security-for-the-age-of-ai/)

Project Perception 旨在持续汇总安全信号、分析风险并协调专门 Agent 采取防御行动。微软称系统设计保留人工控制；这类自动响应能否在不同组织环境中可靠运行，还需要实际部署数据验证。

## 第四周（7月20日—26日）

[Anthropic 发布 Claude Opus 5](https://www.anthropic.com/news/claude-opus-5)

Opus 5 面向编码、知识工作和长时间运行的任务。Anthropic 称其在部分评测中接近更高能力层级模型，同时降低运行成本；不同任务的延迟、准确度与成本仍应一并衡量。

## 第三周（7月13日—19日）

[Hugging Face 披露由自主 AI Agent 驱动的安全事件](https://huggingface.co/blog/security-incident-july-2026)

Hugging Face 表示，其生产基础设施部分遭到入侵，攻击链涉及自动化 Agent；公司发现少量内部数据和服务凭据遭未授权访问，并称未发现公开模型、数据集或 Spaces 被篡改。事件调查仍在进行，受影响范围以平台后续通报为准。

## 第二周（7月6日—12日）

[OpenAI 发布 GPT-5.6，并推出可跨应用执行任务的 ChatGPT Work](https://openai.com/index/chatgpt-for-your-most-ambitious-work/)

ChatGPT Work 可在用户授权下跨应用和文件整理信息、生成材料并推进多步骤任务，由 GPT-5.6 提供支持。产品对外展示了持续工作的 Agent 形态，实际使用仍取决于连接范围、审批机制与错误恢复能力。

## 第一周（7月1日—5日）

[Anthropic 恢复 Claude Fable 5 的全球访问](https://www.anthropic.com/news/redeploying-fable-5)

在美国政府解除相关出口限制后，Anthropic 于 7 月 1 日恢复 Fable 5 的全球访问，并说明 Mythos 5 的访问仍受限。

[微软成立 Microsoft Frontier Company](https://blogs.microsoft.com/blog/2026/07/02/microsoft-frontier-company-ai-engineering-that-amplifies-and-protects-your-intelligence/)

微软宣布投入 25 亿美元组建面向企业 AI 转型的工程服务组织，计划安排约 6,000 名行业和工程人员参与客户项目。该模式把 AI 部署、行业改造和持续运营服务组合在一起，成效最终要看客户侧可衡量的业务结果。

# 2026-06

## 第五周（6月29日—30日）

[Anthropic 发布 Claude Sonnet 5](https://www.anthropic.com/news/claude-sonnet-5)

Sonnet 5 面向编程和 Agent 工作流，Anthropic 称其能力接近 Opus 系列，同时成本更低。该模型于 6 月 30 日公布；Fable 5 的全球访问则于 7 月 1 日恢复。

## 第四周（6月22日—28日）

[OpenAI 开始有限预览 GPT-5.6 系列](https://openai.com/index/previewing-gpt-5-6-sol/)

GPT-5.6 Sol、Terra 和 Luna 分别面向高能力、日常工作和低成本任务。OpenAI 将 Sol 的预览限定在获批用户范围内，并称为高风险能力配置了更强的安全措施；这是受限预览，不等同于面向所有用户开放。

## 第三周（6月15日—21日）

[Google DeepMind 发布 AI 控制路线图](https://deepmind.google/blog/securing-the-future-of-ai-agents/)

路线图讨论如何在公司内部使用更强的 Agent，同时限制其访问范围、监控行为并在越界时采取措施。Google DeepMind 表示将持续迭代这套治理框架。

## 第二周

### AI 行业重磅新闻

[WWDC 2026：苹果发布 iOS 27，新版 Siri 联手谷歌 Gemini](https://www.aibase.com/zh/news/28763)

苹果在 WWDC 2026 发布全新 Siri，宣布与谷歌合作引入 Gemini 大模型，采用新 AI 架构提升智能表现。苹果高管克雷格严厉抨击"为AI而AI"的功利现状，强调实用与用户价值。新版 Siri 支持跨 App 协同，今年晚些时候推送 Beta 测试版（欧盟/中国大陆暂不支持）。

[苹果联合谷歌与英伟达开发 Apple Foundation Model Cloud Pro](https://www.aibase.com/zh/news/28764)

苹果、谷歌与英伟达联合开发新一代 AI 模型 Apple Foundation Model Cloud Pro，性能对标谷歌 Gemini。该模型基于英伟达高性能 GPU 集群运行，深度纳进苹果私有云计算体系，端云协同与隐私安全双轨并行。

[苹果首次免除小型开发者云 API 费用](https://www.aibase.com/zh/news/28750)

苹果宣布：首次下载量低于 200 万次的 App 开发者可免费调用其私有云基础模型，无需支付任何云 API 费用。此举旨在降低 AI 基础设施成本，激励小型开发者进行前沿 AI 应用探索。

[苹果 Photos 应用迎来 AI 重构：支持一键"重构"照片](https://www.aibase.com/zh/news/28765)

iOS 27 的 Photos 应用引入"重构"（Reframe）功能，利用生成式 AI 自动优化照片取景，解决拍摄时构图不佳的问题。用户可通过拖拽调整照片透视，边缘模糊区域由 AI 智能填充。

### IPO 潮：AI 巨头扎堆上市

[OpenAI 已向 SEC 秘密提交 IPO 申请](https://www.aibase.com/zh/news/28752)

继 Anthropic 之后，OpenAI 也向美国证券交易委员会秘密提交 IPO 注册声明草案，估值达 8520 亿美元。目前拥有约 9 亿周活跃用户，但面临财务压力：据预测到 2028 年 AI 算力投入将高达 1220 亿美元，当年预计亏损 850 亿美元。

[奥特曼宣布 AI 迈入第三阶段：普及、安全与易用](https://www.aibase.com/zh/news/28751)

OpenAI CEO 山姆·奥尔特曼与首席科学家联合发文，宣布公司进入发展第三阶段，核心目标是让先进的智能技术更加普及、易用，并确保安全性。高管呼吁成立国际机构专门负责人工智能监管，必要时暂停前沿技术研发。

### GitHub 热门项目

[openclaw/openclaw](https://github.com/openclaw/openclaw) — 377K Stars! 开源个人AI助手，任意OS/平台都能跑，🦞 style

[obra/superpowers](https://github.com/obra/superpowers) — 221K Stars! Agentic Skills 框架 + 软件开发方法论

[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) — 187K Stars! 成长型 AI Agent

[anomalyco/opencode](https://github.com/anomalyco/opencode) — 171K Stars! 开源编码 Agent

[anthropics/claude-code](https://github.com/anthropics/claude-code) — 131K Stars! Anthropic官方CLI编码工具

[mattpocock/skills](https://github.com/mattpocock/skills) — 120K Stars! 来自Matt Pocock的Claude Code Skills集合

[BigPizzaV3/CodexPlusPlus](https://github.com/BigPizzaV3/CodexPlusPlus) — 15K Stars! Codex增强工具(Rust)

[nexu-io/open-design](https://github.com/nexu-io/open-design) — 61K Stars! 本地优先的开源Claude Design替代品

[VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) — 88K Stars! 品牌设计系统DESIGN.md集合

[chenglou/pretext](https://github.com/chenglou/pretext) — 48K Stars! 快速准确的文本测量和布局工具

[MemPalace/mempalace](https://github.com/MemPalace/mempalace) — 54K Stars! 开源AI内存系统，benchmark表现最佳

[JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) — 69K Stars! Claude Code Skill，可减少65%的token消耗

[pewdiepie-archdaemon/odysseus](https://github.com/pewdiepie-archdaemon/odysseus) — 62K Stars! 自托管AI工作空间

[antirez/ds4](https://github.com/antirez/ds4) — 13K Stars! DeepSeek 4本地推理引擎，支持Metal和CUDA

[n8n-io/n8n](https://github.com/n8n-io/n8n) — 191K Stars! 原生 AI 能力的开源工作流自动化平台

[ollama/ollama](https://github.com/ollama/ollama) — 173K Stars! 本地跑 AI 模型（Kimi-K2.6、GLM-5.1、MiniMax、DeepSeek 等）

[langgenius/dify](https://github.com/langgenius/dify) — 144K Stars! 生产级 Agent 工作流开发平台

[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) — 130K Stars! 大规模网页抓取和搜索 API

### V2EX 热门项目

[OpenAgent：单文件版龙虾——双击就能跑的高性能 Agent](https://www.v2ex.com)

一个仅有一个文件的高性能 Agent 实现，双击就能运行。支持 AI 股票数据、运维工具等场景。

[给 AI Agent 造了个免费股票数据弹药库](https://www.v2ex.com)

pip install 装了就能跑的股票数据工具，为 AI Agent 提供金融数据支持。

### 其他重要新闻

[阿里巴巴成立 Token Foundry 事业部，CEO 吴泳铭直接领导](https://www.aibase.com/zh/news/28761)

阿里巴巴将通义大模型事业部与未来生活实验室合并，成立 Token Foundry 事业部，由集团 CEO 吴泳铭直接领导，标志着 AI 布局升至最高战略层。

[微信联合美团开放 AI Agent 能力，To A 布局加速](https://www.aibase.com/zh/news/28754)

微信正式面向开发者开放 AI Agent 能力，用户可通过微信 Agent 直接调取小程序中的 AI 服务。美团作为首批内测伙伴，已完成接入测试，未来用户可通过微信 Agent 直接使用美团外卖等本地生活服务。

[Kimi Code 开源编码代理重大升级：CLI 一键安装 + 视频上下文支持](https://www.aibase.com/zh/news/28762)

Moonshot AI 旗下 Kimi Code 迎来重要版本升级：支持一行 CLI 命令安装、视频上下文能力（支持拖入视频作为编码参考）、丰富插件生态（股票查询、财务报告、学术论文等）。

[小红书上线 RED Skill 功能，AI 应用首次深度嵌入社区笔记场景](https://www.aibase.com/zh/news/28749)

小红书推出 RED Skill 功能，将 AI 应用与社区内容生态深度融合。部分创作者笔记下方已可挂载 AI 组件，用户无需跳转第三方平台即可直接获取相关服务。这是首个将 AI Skill 与社区场景深度绑定的分发机制。

[微软数十个开源 AI 工具遭供应链攻击，大量开发者凭证被窃](https://www.aibase.com/zh/news/28755)

黑客通过供应链攻击向至少 70 个微软开源项目注入恶意软件，意图在用户使用 Claude Code、Gemini CLI 和 VS Code 等 AI 编码应用时窃取密码及凭证。微软已紧急删除相关存储库。

[毕马威调研：全球仅 26% 企业能全面掌控 AI 成本](https://www.aibase.com/zh/news/28759)

毕马威调查显示，全球仅有 26% 的公司能够全面掌握其 AI 成本，50% 企业监管能力有限，22% 完全缺乏透明度。随着 AI 服务转向代币计费，多家企业几个月内便耗尽全年 AI 预算，部分客户代币使用量激增六倍。

[AI 大厂月薪 3 万疯抢文科生](https://www.aibase.com/zh/news/28767)

AI 行业爆发正在打破"文科无用"偏见，头部 AI 企业面向文科生开放的岗位占比从 5% 提升至 20%-30%，AI 叙事设计师、大模型人文训练师等新兴岗位月薪普遍在 2 万至 4 万元区间。

[腾讯混元联合多家机构发布 MMAE 基准：当前模型精准编辑能力不足 5%](https://www.aibase.com/zh/news/28748)

腾讯混元联合上海交大、南洋理工、北大等机构推出 MMAE（Massive Multitask Audio Editing Benchmark），首个针对通用指令驱动音频编辑的大规模多任务基准测试集。测试显示当前主流模型精确匹配率普遍低于 5%，揭示可靠音频编辑技术存在重大差距。

---

## 第一周

[火山引擎Maas业务爆发：Seedance2.0单月创收超10亿元](https://www.aibase.com/zh/news/28628)

[英国新规落地：谷歌允许出版商一键退出AI搜索且不影响传统排名](https://www.aibase.com/zh/news/28627)

[Google发布Gemma412B开源模型：主打无编码器全模态，16GB内存笔记本可本地运行](https://www.aibase.com/zh/news/28626)

[Lovable深化与Google战略合作，基础设施全面转向Gemini与Google Cloud](https://www.aibase.com/zh/news/28625)

[知识工作者喜提通用本地Agent！月之暗面正式开启Kimi Work内测](https://www.aibase.com/zh/news/28624)

[亚马逊App上线搜索框AI生成图片功能，深化视觉搜索布局](https://www.aibase.com/zh/news/28623)

[字节跳动开源Bernini框架：实现视频生成与精准编辑的完美统一](https://www.aibase.com/zh/news/28622)

[豆包宣布计划推出付费专业版：提供六大垂直生产力服务](https://www.aibase.com/zh/news/28620)

[全系标配智驾大模型！小米汽车YU7迎来HyperOS 1.16关键升级](https://www.aibase.com/zh/news/28619)

[一年内翻倍！谷歌Gemini App月活突破9亿](https://www.aibase.com/zh/news/28618)

[拉响教育警报！美国教师联合会呼吁禁止AI系统进入小学课堂](https://www.aibase.com/zh/news/28617)

### Hacker News 热门

[超越GPT-5.5！国产AI大模型MiniMax M3 正式发布](https://www.aibase.com/zh/news/28518)

[英伟达联手宇树发布首款开放式机器人参考设计，软硬一体化加速具身智能商用进程](https://www.aibase.com/zh/news/28514)

[估值近万亿美元！Anthropic秘密申请IPO](https://www.aibase.com/zh/news/28565)

[华为AI眼镜 2499 元正式开售，自研芯片+小艺智能体引爆端侧](https://www.aibase.com/zh/news/28510)

[豪掷 750 亿欧元！软银全面加码欧洲算力](https://www.aibase.com/zh/news/28567)

[国产具身智能迎突破！越疆发布"空弈"大模型，标准任务成功率超99%](https://www.aibase.com/zh/news/28560)

[微信AI智能体曝光:主打应用内任务处理](https://www.aibase.com/zh/news/28552)

[GitHub Copilot正式上线按量计费模式](https://www.aibase.com/zh/news/28558)

### Hacker News 热门

[Alphabet announces $80B equity capital raise to expand AI infra](https://news.ycombinator.com/item?id=48362515)

[Can the stockmarket swallow Anthropic, SpaceX and OpenAI?](https://news.ycombinator.com/item?id=48364055)

[Stanford CS336: AI Agent Guidelines - Claude guidelines for coursework](https://news.ycombinator.com/item?id=48359232)

### GitHub Trending 热门项目

#### 6月4日

[headroom — 开源项目，自动化代码审查与更新](https://github.com/chopratejas/headroom)

[ECC — 纠错码库](https://github.com/affaan-m/ECC)

[trivy — AquaSecurity开源的容器/镜像漏洞扫描工具](https://github.com/aquasecurity/trivy)

[hermes-agent — Nous Research开源AI Agent](https://github.com/NousResearch/hermes-agent)

[markitdown — 微软开源，Office文档转Markdown工具](https://github.com/microsoft/markitdown)

[hermes-webui — Hermes Agent的Web界面](https://github.com/nesquena/hermes-webui)

[Scrapling — 自适应Web爬虫框架，支持AI和MCP](https://github.com/D4Vinci/Scrapling)

[opendataloader-pdf — OpenDataLab PDF数据加载器](https://github.com/opendataloader-project/opendataloader-pdf)

[airllm — 大模型内存优化，无注意力机制的LLM推理](https://github.com/lyogavin/airllm)

[supermemory — AI时代的记忆引擎](https://github.com/supermemoryai/supermemory)

[Vibe-Trading — AI驱动的金融交易框架](https://github.com/HKUDS/Vibe-Trading)

[fff — 最快最准的文件搜索工具，支持AI Agents和Neovim](https://github.com/dmtrKovalenko/fff)

#### 6月3日

[build-your-own-x — 511k Star! 从零构建你喜欢的技术](https://github.com/codecrafters-io/build-your-own-x)

[TradingAgents — Multi-Agents LLM 金融交易框架](https://github.com/TauricResearch/TradingAgents)

[MoneyPrinterTurbo — AI一键生成高清短视频](https://github.com/harry0703/MoneyPrinterTurbo)

[Scrapling — 自适应Web爬虫框架，支持AI和MCP](https://github.com/D4Vinci/Scrapling)

[heretic — LLM自动去除审查过滤](https://github.com/p-e-w/heretic)

[compound-engineering-plugin — Claude Code/Codex/Cursor的Compound工程插件](https://github.com/EveryInc/compound-engineering-plugin)

[oh-my-pi — AI Coding终端工具，Rust+TypeScript](https://github.com/can1357/oh-my-pi)

[hermes-webui — Hermes Agent的Web界面](https://github.com/nesquena/hermes-webui)

[supermemory — AI时代的记忆引擎](https://github.com/supermemoryai/supermemory)

[VoxCPM — 清华开源，多语言TTS和声音克隆](https://github.com/OpenBMB/VoxCPM)

[fff — 最快最准的文件搜索工具，支持AI Agents和Neovim](https://github.com/dmtrKovalenko/fff)


# 2026-05

## 第五周（5月25日—31日）

[OpenAI 发布 2026 年选举信息与安全措施](https://openai.com/index/election-safeguards-2026/)

OpenAI 介绍了面向选举信息查询、网络防御和 AI 内容来源核验的工作，并表示将扩展与可靠选举信息提供方的合作。相关措施是平台方公布的安排，不代表可彻底消除合成内容误导。

[OpenAI 发布前沿 AI 治理框架](https://openai.com/index/openai-frontier-governance-framework/)

框架公开说明 OpenAI 如何评估并缓解网络攻击、生物风险、有害操纵和失控等风险，也包括模型报告、安全管理和事件响应。文件是公司的自我治理框架，并非独立监管审计。

## 第四周

[Google I/O 2026 | 开发者主题演讲精华集锦 — AI 从辅助迈向独立处理复杂任务的智能体阶段](https://www.geekpark.net/news/364870)

[1年暴涨8倍！借力AI，存储大厂美光市值突破1万亿美元](https://www.geekpark.net/news/364872)

[打破光刻工艺束缚，华为提出「韬定律」](https://www.geekpark.net/news/364791)

[宇树科技将于6月1日接受科创板上市审核](https://www.geekpark.net/news/364791)

[不止于Copilot：医渡科技超级智能体，想做医疗界的Claude Code](https://www.geekpark.net/news/364838)

[谷歌CEO承认：Gemini 在 AI 编程赛道已落后](https://www.geekpark.net/news/364791)

[法拉利首款纯电动车 Ferrari Luce 发布](https://www.geekpark.net/news/364791)

[奥尔特曼改口：AI 对白领岗位的冲击没那么严重](https://www.aibase.com/zh/news/28393)

[Codex 自我蒸馏玩法爆火！让 Codex 自动扫描历史会话并打包成可复用工具](https://www.aibase.com/zh/news/28392)

[OpenAI 推理模型自主攻克80年难题：独立解决埃尔德什单位距离猜想](https://www.aibase.com/zh/news/28391)

[小鹏汽车推进人形机器人量产冲刺：计划2026年底量产，2027年进店导购](https://www.aibase.com/zh/news/28390)

[OpenAI 广告业务大转向：取消20万美元预付，全面拥抱中小商家](https://www.aibase.com/zh/news/28388)

[Google 将 SynthID 技术接入搜索与 Chrome：一键验证是否为 AI 生成](https://www.aibase.com/zh/news/28384)

[通义千问升级"拍照问健康"：能圈图、懂推理，三甲医生实测认可](https://www.aibase.com/zh/news/28379)

[MiniCPM-V 4.6 发布：仅1.3B参数的端侧多模态巅峰](https://www.aibase.com/zh/news/28378)

[Stability AI 发布 Stable Audio 3：长音频秒级生成](https://www.aibase.com/zh/news/28377)

[Uber 四个月烧光全年 AI 预算，高管质疑投入产出比](https://www.aibase.com/zh/news/28373)

[上海发布 AI 微短剧"沪8条"：最高千万资助，全流程 AI 化](https://www.aibase.com/zh/news/28374)

[高考考场不准作弊！国内主流大模型集体发声：期间将禁用拍题答疑](https://www.aibase.com/zh/news/28381)

[环球音乐与 TikTok 续签多年授权协议，AI 监管成为合作核心](https://www.aibase.com/zh/news/28380)

### GitHub 热门项目

[kimi-code — MoonshotAI 开源的下一代 Agent 起点，对标 Claude Code](https://github.com/MoonshotAI/kimi-code)

[awesome-architecture — 21 张架构地图（含 AI Gateway、RAG、Agent、推理服务等）+ 系统设计教程，中英文双语](https://github.com/study8677/awesome-architecture)

[DeepSeek-GUI — DeepSeek 模型的 AI Agent 工作区，内置 Code 和 Claw 模式](https://github.com/XingYu-Zhong/DeepSeek-GUI)

[codex-shim — 本地 Responses-API shim，让 Codex Desktop 接入自建模型](https://github.com/0xSero/codex-shim)

[ccglass — 查看 Claude Code / Codex / Kimi 等 Coding Agent 实际发送到模型的内容，本地代理 + Web Dashboard](https://github.com/jianshuo/ccglass)

[ai-memory — Agent Coding CLI 的长期记忆解决方案，支持不同 Agent 工具间的记忆交接](https://github.com/akitaonrails/ai-memory)

[FigMirror — 自动按任意论文的图表风格绘制你的数据，AI Agent 工具](https://github.com/VILA-Lab/FigMirror)

[PiD — NVIDIA 开源的快速高分辨率潜在解码器，基于像素扩散](https://github.com/nv-tlabs/PiD)

#### [Open Design — 开源 Claude Design 替代](https://github.com/nexu-io/open-design)

Open Design 的定位很清晰：把 Claude Design 这类“AI 生成设计稿 / 原型 / 演示 / 视觉资产”的能力做成 local-first 的开源桌面工具。它不是单纯的网页生成器，而是把 design system、skills、plugins、coding agent 串成一个本地设计工作流。

值得关注的点：

- 支持 web、desktop、mobile 原型，也能生成 slides、images、videos 等多种设计资产。
- 可以导出 HTML、PDF、PPTX、MP4，对“从想法到可交付物”很友好。
- 能接 Claude Code、Codex、Cursor、OpenCode、Qwen、Kimi 等 coding agent，适合做 AI 设计工作流中枢。
- 更像“AI 时代的 Figma 替代方向”：不是在画布上手动推像素，而是让设计系统和 agent 共同产出可运行的 artifact。

我的判断：这个项目值得持续跟踪。AI 编程工具已经很卷了，但“AI 设计 + 前端实现 + 可交付导出”的链路还没有完全跑通，Open Design 刚好踩在这个交叉点上。

#### [Headroom — AI 上下文压缩神器](https://github.com/chopratejas/headroom)

Headroom 解决的是 Agent 使用里的一个硬问题：工具输出、日志、文件、RAG chunk、历史对话太长，最后把 LLM context 撑爆，或者让成本和延迟飙升。它会在内容进入模型前做压缩，目标是用更少 token 保持同样的回答质量。

值得关注的点：

- 可以压缩 tool outputs、logs、files、RAG chunks、conversation history。
- 支持 library、proxy、MCP server 多种接入方式，不一定要改原项目代码。
- 强调 local-first 和 reversible compression，适合对隐私和可追溯性敏感的场景。
- 对 Claude Code、Codex、Cursor、LangChain 这类长任务场景很有价值。

我的判断：如果未来 coding agent 越来越依赖长日志、长 diff、长检索结果，那么“上下文工程”会成为基础设施。Headroom 这种工具很可能会变成 Agent Infra 的一层标配。

#### [Taste Skill — 给 AI 培养审美的前端 skill](https://github.com/Leonxlnx/taste-skill)

Taste Skill 不是一个普通 UI 组件库，而是一组给 AI agent 使用的前端设计 skill。它主要解决 AI 生成页面时常见的问题：布局无聊、留白混乱、字体层级弱、动效随意、整体看起来像模板站。

值得关注的点：

- 用 skill 的方式约束 AI 输出，让页面在 layout、typography、motion、spacing 上更像专业设计。
- 包含 greenfield 前端生成、已有项目 redesign、image-to-code、brandkit 等不同场景。
- 可以通过 `npx skills add` 安装，也可以直接把 `SKILL.md` 复制到项目或对话里使用。
- 对 Codex、Claude Code、Cursor 这类“能直接改前端代码”的工具尤其有用。

我的判断：这类项目说明 AI 前端开发已经从“能不能写出来”进入“写出来是否好看、是否有品味”的阶段。以后前端 agent 的竞争点会越来越多地落在审美、交互细节和设计一致性上。

#### [English-level-up-tips — 离谱的英语学习指南](https://github.com/byoungd/English-level-up-tips)

这个项目不是 AI 工具，但很适合放在科技热点里当“高质量学习资源”。它是一份面向中文读者的英语进阶指南，重点不是背几个单词，而是讲英语学习的方法、路线和长期训练思路。

值得关注的点：

- 内容偏系统学习，而不是碎片技巧。
- 对程序员、研究生、AI 从业者都有实际价值，因为很多一手技术资料仍然是英文。
- 英语能力本质上是信息获取能力，尤其在 AI、开源、论文、产品文档这些场景里非常明显。

我的判断：AI 时代更需要英语，而不是更不需要英语。因为 AI 可以帮你翻译，但你自己能直接阅读英文资料，依然意味着更低的信息损耗和更快的判断速度。

#### [ai-engineering-from-scratch — 从零手搓 AI 工程](https://github.com/rohitg00/ai-engineering-from-scratch)

ai-engineering-from-scratch 是一份非常系统的 AI 工程学习路线，强调 Learn it、Build it、Ship it。它覆盖数学基础、机器学习、深度学习、CV、NLP、Audio、Transformer、LLM、RAG、MCP、Agent Engineering 等主题，并且大量内容都偏“从原理到实现”。

值得关注的点：

- 不是只讲 API 调用，而是从底层原理和代码实现入手。
- 内容跨度很大，适合建立完整 AI 工程地图。
- 覆盖 LLM Engineering、MCP、Agent Engineering 等当前很实用的新方向。
- 对想从“会调包”进阶到“能理解系统、能造轮子、能做工程落地”的人很适合。

我的判断：这类项目的价值在于补齐 AI 工程师的基本功。现在很多 AI 应用看起来门槛很低，但真正做稳定、可评估、可扩展的系统，还是需要扎实理解模型、数据、推理、工具调用、上下文和部署链路。


## 第三周（5月11日—17日）

[Google 举办 Android Show：I/O Edition](https://blog.google/products-and-platforms/platforms/android/android-show-io-edition-2026/)

Google 预告 Android 系统向更深度的智能功能演进，并展示 Googlebook 等新设备形态和开发者功能，为随后 I/O 的 AI 与 Android 发布预热。

[OpenAI 更新 ChatGPT 对敏感对话的识别方式](https://openai.com/index/chatgpt-recognize-context-in-sensitive-conversations/)

OpenAI 表示，更新会结合对话中逐步出现的风险线索来调整安全回应，帮助区分日常交流和需要额外谨慎处理的情况。该能力涉及模型行为和安全策略，效果仍需要持续评估误报与漏报。

## 第二周（5月4日—10日）

[OpenAI 与 PwC 合作构建财务工作流 Agent](https://openai.com/index/openai-pwc-finance-collaboration/)

双方计划围绕预算、预测、采购、付款和财务结账等工作流开发企业 Agent，并把治理和人工监督纳入部署设计。合作尚处于推进阶段，公布的方案不等于已在所有客户场景验证。

[Google 汇总 4 月 AI 发布：Gemma 4、Deep Research Max 与 Cloud Next](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-april-2026/)

Google 的月度回顾显示，4 月产品重点同时覆盖模型、研究 Agent、TPU 和企业 Agent 平台，竞争焦点从模型能力延伸至算力和完整部署工具链。

## 第一周（5月1日—3日）

[Microsoft Agent 365 正式商用](https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/)

Agent 365 为企业提供发现、观察和治理多来源 Agent 的控制层，并支持对独立身份和权限的 Agent 进行管理。它反映出企业从试用 AI 转向规模化部署后，管理 Agent 身份和活动成为新的基础需求。

# 2026-04

## 第五周（4月29日—30日）

[Google DeepMind 探索 AI 临床协作工具的研究路径](https://deepmind.google/blog/ai-co-clinician/)

这项研究讨论如何将 AI 用作临床人员的协作工具，覆盖问诊、信息整理和临床决策支持等环节。Google DeepMind 将其描述为研究与验证路径，不是可替代医护人员的独立诊疗产品。

## 第四周（4月22日—28日）

[Google Cloud Next 发布企业 Agent 平台与第八代 TPU](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/next-2026/)

Google Cloud 将 Agent 开发、部署和管理作为大会重点，并公布第八代 TPU。大规模部署的成本、能耗和客户采用数据仍需要持续观察。

[OpenAI 发布 GPT-5.5](https://openai.com/index/introducing-gpt-5-5/)

GPT-5.5 面向编程、知识工作、计算机操作和多步骤任务。OpenAI 将其定位为能自行规划和使用工具的通用模型；API 于次日开放，具体表现仍应结合不同任务评测。

[DeepSeek 发布 DeepSeek-V4 预览版并开放权重](https://deepseek.com/en/news/v4-preview/)

V4 提供 Pro 和 Flash 两种版本，官方称二者均支持 100 万 token 上下文，并同步更新 API 与模型权重。模型基准和与闭源模型的比较来自 DeepSeek 自测，最终应用效果仍需第三方验证。

## 第三周（4月15日—21日）

[Google 发布 Deep Research 与 Deep Research Max](https://blog.google/innovation-and-ai/models-and-research/gemini-models/next-generation-gemini-deep-research/)

新版研究 Agent 增加 MCP 支持和原生可视化，面向长周期、多来源的资料分析任务。Google 将 Deep Research Max 定位为更强的长程分析工具，报告仍需用户核验来源和推理过程。

## 第二周（4月8日—14日）

[Google 更新 Gemini Robotics-ER 1.6](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-robotics-er-1-6/)

该模型面向机器人的空间理解、视觉推理和动作规划，4 月 14 日起可通过 Gemini API 和 AI Studio 供开发者试用。API 可用不代表模型已能在通用机器人上安全自主运行。

## 第一周（4月1日—7日）

[Google 发布开放模型 Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)

Gemma 4 面向本地部署、推理和 Agent 工作流，采用 Apache 2.0 许可。Google 介绍了其推理和多模态能力；本地可运行性仍取决于具体型号、量化方式和设备资源。

# 2026-03

## 第五周（3月29日—31日）

[OpenAI 宣布完成 1,220 亿美元融资](https://openai.com/index/accelerating-the-next-phase-ai/)

OpenAI 表示本轮融资承诺金额为 1,220 亿美元，并将资金用于算力、产品和企业服务扩张。公司同时公布用户与营收数据；这些数字来自公司披露，仍需结合后续财务信息理解。

[Anthropic 与澳大利亚政府签署 AI 安全合作备忘录](https://www.anthropic.com/news/australia-MOU)

双方计划开展模型能力与风险评估、与澳大利亚 AI 安全研究机构合作，并资助当地学术研究。合作着重让政府和独立研究者获得更多模型风险信息。

## 第四周（3月22日—28日）

[Google DeepMind 发布有关防范 AI 有害操纵的研究](https://deepmind.google/blog/protecting-people-from-harmful-manipulation/)

研究聚焦 AI 系统可能利用人的认知弱点施加影响，讨论识别和降低这类风险的方法。当前产品是否已普遍出现此类操纵，仍缺乏行业层面的系统统计。

[Salesforce AI Research 推出 AI Foundry](https://www.salesforce.com/news/stories/ai-foundry-announcement/)

AI Foundry 面向企业级智能体研究，讨论如何让多个 Agent 在企业系统中协同处理任务。其研究也把授权、监督和法律责任纳入自治 Agent 的设计问题。

## 第三周（3月15日—21日）

[OpenAI 发布 GPT-5.4 mini 和 nano](https://openai.com/index/introducing-gpt-5-4-mini-and-nano/)

这两款小模型面向代码、分类、数据提取和多模态工具调用等高频任务。轻量版本可以降低延迟与调用成本，但仍需按任务判断是否能达到大模型的可靠度。

[NVIDIA GTC 2026 集中发布 AI 基础设施与 Agent 软硬件](https://nvidianews.nvidia.com/online-press-kit/gtc-2026-news)

大会展示 Vera Rubin 平台、面向 Agent 的 CPU 与存储系统，以及 NemoClaw 和开放模型计划，反映产业投入正从单一 GPU 扩展到算力、网络、存储和运行时的整套基础设施。厂商路线图与量产交付时间仍需分别看待。

## 第二周（3月8日—14日）

[微软发布 Microsoft 365 E7 Frontier Suite 与 Agent 365 计划](https://blogs.microsoft.com/blog/2026/03/09/introducing-the-first-frontier-suite-built-on-intelligence-trust/)

微软把 Copilot、Agent 管理和企业安全能力组合为新的企业产品方案，并将 Agent 365 定位为管理和治理 Agent 的控制层。企业 Agent 数量增加后，可见性、身份权限和审计将成为基础设施的一部分。

## 第一周（3月1日—7日）

[苹果发布 iPhone 17e 和搭载 M4 的 iPad Air](https://www.apple.com/newsroom/2026/03/apple-introduces-iphone-17e/)（[iPad Air](https://www.apple.com/uk/newsroom/2026/03/apple-introduces-the-new-ipad-air-powered-by-m4/)）

苹果于 3 月初连续公布多款设备更新。iPhone 17e 使用 A19 芯片，苹果称其 Neural Engine 面向大型生成模型进行了优化；这也让设备端 AI 能力成为入门机型更新的一部分。

# 2026-02


## 第四周（2月22日—28日）

[Anthropic 称发现针对 Claude 的大规模蒸馏活动](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)

Anthropic 表示，三家 AI 实验室通过约 2.4 万个虚假账号与 Claude 进行超过 1,600 万次交互，试图提取模型能力用于训练。蒸馏本身是常见且合法的模型训练方法；争议焦点在于数据获取方式、服务条款和授权边界，相关指控应视作 Anthropic 的公开陈述。

## 第三周

[如何在1-2年内成为某个领域的专家](https://www.zhihu.com/question/604298189/answer/2007008280740925555?share_code=WLPxaFrQC5XT&utm_psn=2008169961105929223)

[bun 1.3来了，替代npm](https://mp.weixin.qq.com/s/qy9oGEHLx18JGBjg8Ryi-w)

[gemini 3 是最强模型吗](https://www.zhihu.com/question/1975199818042327496/answer/2006490495979909971?share_code=L8GWWeZim4Y4&utm_psn=2006813374617510293)

[国产小龙虾开源！网易有道开源 LobsterAI：国产 Agent 的"真·干活"时代来了！](https://mp.weixin.qq.com/s/mB2ru7MUOCyVWeh-YBO6ww)

## 第二周

[一个视频看完ClaudeCode过去几个月重大更新](https://www.bilibili.com/video/BV1YgzTBTEEG?-Arouter=story&buvid=XXEAF42E0D12CAAB7A17180004AFD47D57D49)

[Agent Infra: Sandbox技术和选型](https://zhuanlan.zhihu.com/p/1999938129465979624?share_code=v0vwE98ByUpm&utm_psn=2006043128814126180)

[我与agent的2025](https://zhuanlan.zhihu.com/p/2005799834565755820?share_code=112LHNaDLvPR&utm_psn=2005986208887628599)

[多智能体系统：基于A2A协议实现AI智能体编排](https://zhuanlan.zhihu.com/p/2005705701478114362?share_code=ggwj41jYcBxy&utm_psn=2005985492290791362)

[为啥coze和dify这种llmops没热度了，是不是没必要部署了？ - Jayhow的回答 - 知乎]([text](https://www.zhihu.com/question/1953809252960407580/answer/1998778960763455230))

[ai 排行榜](https://www.zhihu.com/question/1975199818042327496/answer/2006490495979909971)

[cursor trae 比较](https://www.zhihu.com/question/1946791222762014096/answer/2004939008887787533?share_code=12Ze0cu2iZ7bn&utm_psn=2005369288580690949)

[如何评价anthropic在可解释性方面工作？](https://www.zhihu.com/question/1911022705769152635/answer/2004915744811529185?share_code=PdvaGU5GgFcL&utm_psn=2005367305350169225)

## 第一周

[trae](https://zhuanlan.zhihu.com/p/1999437027184230530?share_code=2G6xSHltIClx&utm_psn=2004469742006706443)

[trae](https://zhuanlan.zhihu.com/p/2001972320089167419?share_code=1k8f0nCNvMQCo&utm_psn=2004471921446769732)



# 2026-01


## 第五周


[agent 入门指南](https://zhuanlan.zhihu.com/p/1995813479794353043?share_code=bl8f9GqJ9csl&utm_psn=1997781967228401056)

[Coze 2.0 Skill ](https://mp.weixin.qq.com/s/xcT-buTknDmCKaEEatn0Pg)

[什么样的行为极大的改善了你的心理健康？](https://www.zhihu.com/question/1937991623154852740/answer/1976405280599326735?share_code=FpaAr61Z9rij&utm_psn=1997964778161854228)

[模糊搜索插件, claude LSP的增强](https://github.com/wsdjeg/picker.nvim)

[未来程序员的展望](https://www.zhihu.com/question/1962476460834031068/answer/1998496081793812142?share_code=15y8wxP2dsSKF&utm_psn=1998498556911322652)

[RankCoT 用排序思维链 + 自反思，提升 RAG 性能上限](https://www.zhihu.com/pin/1998023052370407583?native=1&scene=share&share_code=6ALccC6vCcyP&utm_psn=1998543061576349216)

[一人开发者的技术路线  作战地图](https://github.com/XiaomingX/indie-hacker-tools-plus)

[给AI编码智能体用的简单开放格式](https://github.com/agentsmd/agents.md)

[notebooklm的使用技巧](https://www.bilibili.com/video/BV1FXvfBREHe?-Arouter=story&buvid=XXEAF42E0D12CAAB7A17180004AFD47D57D49&from_spmid=tm.recommend.0.0&is_story_h5=false&mid=6gzusIP5Ek7I2qEGhVKy2g%3D%3D&plat_id=163&share_from=ugc&share_medium=android&share_plat=android&share_session_id=1478c7f3-d64e-42dc-af3c-1f8e9017678f&share_source=WEIXIN&share_tag=s_i&spmid=main.ugc-video-detail-vertical.0.0&timestamp=1769273755&unique_k=VYz6aid&up_id=3546884870244925)

[GroupViT 深度剖析：如何仅用文本监督实现零样本语义分割？](https://zhuanlan.zhihu.com/p/1998719498753160269?share_code=1v3jC5ApjaBo&utm_psn=1998740189334507614)

[如何自己做一个类似claude code 的agent](https://zhuanlan.zhihu.com/p/1998443272360710794?share_code=15K3kMgw4yn0C&utm_psn=1998743450040944249)

[阿里开源Qwen3-tts](https://mp.weixin.qq.com/s/gVQrVAWzSJ1VnrwkHKfCJA)

[让多个agent同时帮你干活](https://github.com/eigent-ai/eigent)

[RAG、LangChain、Agent 到底有什么关系？](https://www.zhihu.com/question/2495164206/answer/23805726342?share_code=UXjNKS0GhEuL&utm_psn=1998782570024957157)

[人生问答提示词](https://mp.weixin.qq.com/s/DKEMNX76RHbNtpoqUawv9A)

[大模型方面的推荐书籍](https://www.zhihu.com/question/13137834509/answer/1996602577983406520?share_code=7KHEzH8sW6eY&utm_psn=1998853367041118867)

[Agentic Memory 思考](https://zhuanlan.zhihu.com/p/1998702974571152503?share_code=6w2szgzNwn38&utm_psn=1999039893146462061)

[Clawdbot - 会进化,可以通过聊天工具接入的个人助手](https://mp.weixin.qq.com/s/7GZxu1i4AGJ5S0uCkJyVig)[github](https://github.com/clawdbot/clawdbot)

[antigravity 使用方式 -- 摆脱地域限制](https://zhuanlan.zhihu.com/p/1997232428591371625?share_code=FMxaZnVntu1c&utm_psn=1999205420162627540)

[可视化杀进程](https://www.zhihu.com/pin/1994591422993688206?native=1&scene=share&share_code=ZjulDozgxule&utm_psn=1999213479769445468)

[Everything Claude Code  -- 如何正确使用claude code](https://mp.weixin.qq.com/s/hBShK-aD0KQpkGz43TPTgQ)[另一篇文章](https://zhuanlan.zhihu.com/p/1997978582736204425?share_code=4akMY0oPbvBS&utm_psn=1998498080161538735)

[谷歌"可编程搜索"要变天了](https://mp.weixin.qq.com/s/xBvW9NNJEg8iSnbnVyEyGQ)

[Mistral 发布 ocr 3 提高手写以及结构化文档识别准确率](https://mp.weixin.qq.com/s/h7CH6VE_W4I229dqG7K7yQ)


[使用agent 搞定ocr - 吴恩达](https://mp.weixin.qq.com/s/BzhG5cq2wizdHnJHYbaaLA)[课程地址](https://www.deeplearning.ai/short-courses/document-ai-from-ocr-to-agentic-doc-extraction/)

[什么是lovable](https://blog.logto.io/zh-TW/lovable-logto-auth)

[agent 未来的展望](https://mp.weixin.qq.com/s/v33WXh-qBSqps-pPddxXXg)

[大模型上下文优化方法](https://mp.weixin.qq.com/s/Kg5oiN4LUWPDuW6ngTlP5A)

[claude LSP插件](https://mp.weixin.qq.com/s/6irUretbQVnwM5epUk4frg)

[把github项目封装成为一个skills - 以youtube下载为例](https://mp.weixin.qq.com/s/JER462B3dVYlwVYl6rTmzw)

[OCR模型 LightOnOCR-2-1B](https://mp.weixin.qq.com/s/ptTmYm-TJaFMculcIlFgzQ)

[一个被忽视的prompt是复制粘贴](https://mp.weixin.qq.com/s/jlpaO-piFqvnxAgVJ47wyw)




## 第四周

[banana slides](https://zhuanlan.zhihu.com/p/1989349474322108982)[github](https://github.com/Anionex/banana-slides)

[gemini 本地反代](https://github.com/cliouo/aistudio-build-proxy-all)

[claude code 技术原理](https://www.zhihu.com/question/1920949805166858531/answer/1926373954517444345?share_code=vEroR7UkBCRf&utm_psn=1997255059692623213)

[Ralph Loop](https://mp.weixin.qq.com/s/bKd9Z57DoJZC1oq1pLrNHA)
[github](https://github.com/snarktank/ralph?tab=readme-ov-file)

[solidquene 替代redis](https://mp.weixin.qq.com/s/qcxn9LRQV4l0RCbskSetxg)

[让ai通过json生成UI代码](https://mp.weixin.qq.com/s/_5C9zv1ETZYXArXGKkrB7Q)

[滑块验证码破解机制](https://www.zhihu.com/question/287191234/answer/1925877980816713052?share_code=ZiZLVu08z1V9&utm_psn=1997222492343914583)

[planning-with-files 做技术预研](https://zhuanlan.zhihu.com/p/1996159235571087230?share_code=eazo9XwLnksF&utm_psn=1997028579922444851)

[Chat2DB - AI数据库连接客户端](https://github.com/CodePhiliaX/Chat2DB)

[nano banana  做ppt生成的提示词](https://zhuanlan.zhihu.com/p/1977185306399762070)  

提示词: 极简商务演示风格，苹果发布会美学，大量留白，干净的无衬线字体，高端摄影图，网格布局，Helvetica字体，4k分辨率，超干净背景。

[ai agent 记忆体系分类](https://zhuanlan.zhihu.com/p/1985435669187825983?share_code=MGCCA9B6mhU9&utm_psn=1996501582125228373)

[claude code 的设计模式解析](https://github.com/shareAI-lab/learn-claude-code)

[现代大模型一般采用哪些技术框架](https://www.zhihu.com/question/667226672/answer/1996320972941305569?share_code=UtmmRrYo9G3B&utm_psn=1996505533277045877)

[如何一天修改你的人生 - 鸡汤文学](https://zhuanlan.zhihu.com/p/1996049853562786218?share_code=1jqDmMhRinwbu&utm_psn=1996862846630393332)

[claude cowork平替](https://mp.weixin.qq.com/s/9TQfGuRfVIE5IBIAD6WN8g)

[nanobanana 生成ppt](https://zhuanlan.zhihu.com/p/1976238610337521748)

[deepseek mHC](https://zhuanlan.zhihu.com/p/1996653743056393440?share_code=1fhjuA2MGUDPE&utm_psn=1996975644815402549)

## 第三周

[google translateGemma - 先进的翻译模型](https://mp.weixin.qq.com/s/GtwrZjLd2V7PJ9wMAxZEiA)
[claude code templates -- 给claude code的提示词 保证相应准确](https://github.com/davila7/claude-code-templates)

[claude code skills](https://zhuanlan.zhihu.com/p/1995802528294646467?share_code=Et3BCY9CDni3&utm_psn=1996163291421114646)

[垂直ai agent落地](https://zhuanlan.zhihu.com/p/1994124775983970078?share_code=1kQtqEr4P62o8&utm_psn=1995864694217519537)
[Windows自动化软件zTasker - 定时软件](https://mp.weixin.qq.com/s/a4hA-MdY3MujwXyNE13bUw)


[优雅的打印日志](https://mp.weixin.qq.com/s/uuE31DPndh4OU5miYlaEmA)

[程序员需要学习的长青技能](https://www.zhihu.com/question/658581470/answer/3537010340?share_code=13LxuIBhw5qmK&utm_psn=1994135294623097989)

[使用ai生成ppt和科研绘图](https://mp.weixin.qq.com/s/EvYW0-2xXBHsUawEcNuVMQ)

## 第二周

[开源 Skills -- 让ai模仿manus的思考计划执行](https://mp.weixin.qq.com/s/xcdMQU0Ab7-dEfNHre7_4A)  --- [github](https://github.com/OthmanAdi/planning-with-files/tree/master)

[大模型推理框架，SGLang和vLLM有哪些区别？](https://www.zhihu.com/question/666943660/answer/1914348903668651349?share_code=h9km3fx6Orp5&utm_psn=1992517491310731858)

[曾对AI嗤之以鼻，如今2周生成7万行代码：Rust大佬与Claude联手打造新语言Rue](https://zhuanlan.zhihu.com/p/1992184161176396135?share_code=KmCtV9l4Zdpe&utm_psn=1992543254135198132)

[claude skills](https://zhuanlan.zhihu.com/p/1992416332776498488?share_code=ghBLWee96a06&utm_psn=1992675370751788552)

[恭喜你! 发明了 [最强] RAG测试工具](https://www.bilibili.com/video/BV1btmYBFE9L/?share_source=copy_web&vd_source=05dd0ef7887b6a935d77cde96e5a7d4b)

[Deeptutor ai帮助学习](https://mp.weixin.qq.com/s/uiovqvQlhDY2oZy-WUdiKA)

## 第一周

[autoclaude](https://github.com/AndyMik90/Auto-Claude)

[google ai studio使用教程](https://zhuanlan.zhihu.com/p/1977832770446320894?share_code=I7X3192NaNcj&utm_psn=1990033509985837570)

[deep agent](https://zhuanlan.zhihu.com/p/1979938537802597911?share_code=SJW9la3F9HpO&utm_psn=1990116568189919279)

[把 antigravity模型偷出来](https://www.bilibili.com/video/BV1c5vfBQEuN/?buvid=XXEAF42E0D12CAAB7A17180004AFD47D57D49&from_spmid=dt.dt.video.0&is_story_h5=false&mid=6gzusIP5Ek7I2qEGhVKy2g%3D%3D&p=1&plat_id=114&share_from=ugc&share_medium=android&share_plat=android&share_session_id=1649104f-2c07-4db5-83e5-1f0a09c1cd11&share_source=WEIXIN&share_tag=s_i&spmid=united.player-video-detail.0.0&timestamp=1767344255&unique_k=dx1DokC&up_id=46377861)

[whisper加速](https://mp.weixin.qq.com/s/1YpL7r-_L2tmEpyeKLSyTA)

[easy vibe](https://mp.weixin.qq.com/s/8ag9l96iXy5uyM38ZQA3ow)

[1.5K Star！GitHub 开源神器 LifeTrace，帮你找回消失的记忆与时间-- 屏幕记录工具，和我之前的想法一样](https://mp.weixin.qq.com/s/Err7QrrgaMKYqd39TiJuiw)

[11.2K Star！AI编程Agent的"赛博包工头"来了，Vibe Kanban让效率再翻 10 倍！-感觉和autoclaude类似](https://mp.weixin.qq.com/s/umgH2sbsgxGFhZonjROnIg)

[Qwen-Edit-2511](https://www.bilibili.com/video/BV1hqicBCE9N?buvid=XXEAF42E0D12CAAB7A17180004AFD47D57D49&from_spmid=dt.dt.video.0&is_story_h5=false&mid=6gzusIP5Ek7I2qEGhVKy2g%3D%3D&plat_id=114&share_from=ugc&share_medium=android&share_plat=android&share_session_id=beae95ce-b321-4bb3-9c21-3a7dcd5f04d5&share_source=WEIXIN&share_tag=s_i&spmid=united.player-video-detail.0.0&timestamp=1767450382&unique_k=A554YYB&up_id=78652351)

