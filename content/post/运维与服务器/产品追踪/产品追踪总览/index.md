---
title: 产品版本与安全更新追踪
description: 按产品整理官方版本变化、安全公告和升级判断；文章只记录可公开的信息。
date: 2026-12-05T10:00:00+08:00
lastmod: 2026-12-05
slug: software-release-watch
image: images/index/index.svg
categories:
    - 运维与服务器
tags:
    - 产品追踪
    - 容器化部署
---

这里按产品整理值得关注的版本变化与安全修复。每篇文章标明核验日期、上游来源、影响条件和实测范围。上游发布新版本不等于所有部署都必须立即升级；先确认当前使用方式是否落在受影响范围，再安排备份、兼容性验证和维护窗口。

| 产品 | 追踪入口 | 当前关注点 |
| --- | --- | --- |
| Docker Engine | [Docker Engine 版本追踪]({{< relref "post/运维与服务器/产品追踪/Docker 版本追踪/index.md" >}}) | RootlessKit 连接泄漏已在 29.9.0 修复；关注安全发布和升级兼容性。 |
| Dokploy | [Dokploy 版本追踪]({{< relref "post/运维与服务器/产品追踪/Dokploy 版本追踪/index.md" >}}) | 核对[官方安全公告](https://github.com/Dokploy/dokploy/security/advisories)的受影响版本和实际利用条件。 |

本站只记录可公开的软件信息，不包含服务器名称、部署版本、账号或升级待办。实际部署状态保存在私有运维清单中；公开文章只在有可复核的新证据时更新。
