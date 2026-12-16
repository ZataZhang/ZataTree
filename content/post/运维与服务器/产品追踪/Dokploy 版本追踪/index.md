---
title: Dokploy 版本追踪：安全公告先看利用条件
description: 记录 Dokploy 的版本变化和安全公告，区分受影响版本、实际利用条件与已确认的修复。
date: 2026-12-05T10:00:00+08:00
lastmod: 2026-12-05
slug: dokploy-release-watch
image: images/index/index.svg
categories:
    - 运维与服务器
tags:
    - 产品追踪
    - 容器化部署
---

**截至 2026-12-05：**Dokploy 的 [GitHub Releases](https://github.com/Dokploy/dokploy/releases) 将 **v0.31.8** 标为最新版本。这里记录会影响升级判断的事项；功能介绍和部署步骤仍见 [Dokploy 使用文章]({{< relref "post/运维与服务器/04-容器化部署/Dokploy/index.md" >}})。

## 当前值得关注的安全公告

[GHSA-qcf5-jjjp-7794](https://github.com/Dokploy/dokploy/security/advisories/GHSA-qcf5-jjjp-7794) 标记为 Critical，列出的受影响版本是 **0.28.8 及更早版本**。它描述了一个经过认证的命令注入路径：有权管理服务文件挂载的用户，在服务部署到 Dokploy 管理的远程服务器时，可以通过文件路径触发远程命令执行。

判断自己的实例是否受影响，要分别核对：

1. 实际运行的 Dokploy 镜像版本，而不是安装脚本或文档里写的版本。
2. 是否配置了远程受管服务器，且有服务部署到该服务器。
3. 哪些账号可以创建或更新该服务的文件挂载。

公告的 **“Patched versions” 当前未标明修复版本**。不能只凭某个新版本号就断言该问题已经完整解决；应核对目标版本的修复实现、其他[安全公告](https://github.com/Dokploy/dokploy/security/advisories)，再安排升级及真实入口验证。版本落入公告范围需要优先审查；没有远程服务器或没有相关账号权限，则应把这个条件和核验时间写入自己的运维记录。

## 更新记录

| 核验日期 | 上游状态 | 运维含义 |
| --- | --- | --- |
| 2026-12-05 | 最新发布版本为 v0.31.8；上述公告仍未给出明确的 patched version。[发布列表](https://github.com/Dokploy/dokploy/releases) · [安全公告](https://github.com/Dokploy/dokploy/security/advisories/GHSA-qcf5-jjjp-7794) | 已用旧版本应先核对实际暴露面，并为升级准备备份与兼容性验证。 |

本文只写公开上游信息，不记录任何具体服务器的部署版本或账号。后续更新仍按“官方来源 → 受影响范围 → 利用条件 → 实测或待验证”逐项补充，不把发布说明当作已完成的本机验证。
