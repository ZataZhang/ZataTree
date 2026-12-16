---
title: Docker Engine 版本追踪：升级前该看什么
description: 持续记录 Docker Engine 的关键版本、已验证的问题和升级影响，重点关注 rootless、Swarm 与生产兼容性。
date: 2026-12-04T18:00:00+08:00
lastmod: 2026-12-05
image: images/index/index.svg
categories:
    - 运维与服务器
tags:
    - 容器化部署
    - Docker
---

这篇文章持续追踪 **Docker Engine** 的版本变化，重点回答一个实际问题：正在运行容器和 CI 的服务器，什么时候值得升级，升级前要核对什么。这里的版本号指 Linux 上的 Docker Engine；Docker Desktop、Compose 插件、RootlessKit 各有自己的版本，不能混为一谈。

**截至 2026-12-04：**官方发布说明列出的最新 Engine 版本是 **29.10.1**。如果使用 rootless Docker，且 `dockerd` 与 `rootlesskit` 的文件描述符随 `/version` 请求持续增加，应优先升级到包含修复的 **29.9.0 或更新版本**。生产主机还要评估其他容器和管理工具的兼容性，不能只因 CI 受影响就直接升级整机。[Docker Engine 29 发布说明](https://docs.docker.com/engine/release-notes/29/) · [连接泄漏修复](https://github.com/moby/moby/pull/53836)

## 版本记录

| Engine 版本 | 发布时间 | 值得关注的变化 | 升级时的检查点 |
| --- | --- | --- | --- |
| 29.10.1 | 2026-11-24 | 修复多项安全问题，以及部分构建、AppArmor 和网络问题。 | 核对构建流程、容器健康状态和 Swarm 网络。 |
| 29.10.0 | 2026-11-16 | 调整显式配置 `insecure-registries` 时对 loopback 地址的处理。 | 使用本机 HTTP 或不受信 TLS 镜像仓库的机器，核对仓库地址是否明确列在配置中。 |
| 29.9.0 | 2026-10-08 | 修复 rootless 模式下每次 `GET /version` 都会留下一个 RootlessKit API 连接的问题。 | 升级后重复请求 `/version`，观察 `dockerd` 和 `rootlesskit` 的 FD 数量是否保持稳定。 |
| 29.3.0 | 2026-03-05 | 将 29.x 的最低 Engine API 版本从 1.44 调回 1.40。 | 使用较旧 Docker SDK、Traefik 或管理面板时，确认它们请求的 API 版本。 |

以上变化均来自[Docker Engine 29 官方发布说明](https://docs.docker.com/engine/release-notes/29/)。表格只记录对实际升级决策有影响的事项，不替代完整的发布说明。

## 一次 rootless Docker 连接泄漏实测

2026-12-04，在一台运行 Docker Engine 28.5.0 的 rootless CI 主机上，我看到 `dockerd` 和 `rootlesskit` 各持有大量 Unix socket。向 rootless Docker socket 连续发送 **5 次只读 `GET /version`** 后，两者的打开文件描述符数量都**恰好增加 5 个**，短暂等待后没有回落。重启 rootless Docker 能释放已有连接，但后续请求又会继续积累。

这与 Moby 的[问题记录](https://github.com/moby/moby/issues/53814)及[修复提交](https://github.com/moby/moby/pull/53836)吻合。问题出在 daemon 处理版本请求时建立的 RootlessKit API 连接没有关闭；它不要求有正在运行的容器。高频监控或反复探测 Docker 版本会加速积累。这里没有定位到该主机每一个请求的发起者，因此不能把增长全部归因于某个 CI 步骤。

同日将该主机的 Engine 升级到 **29.10.1** 后，rootful 与 rootless daemon 均正常启动；再次连续发送 5 次相同请求，`dockerd` 和 `rootlesskit` 的 FD 数量分别保持在 **28** 和 **16**，没有增加。升级后的完整 CI 也通过了前端构建、后端验证和两项 Playwright 测试，其中 live-stack 使用了 rootless Docker。这些结果验证了该主机上的关键工作负载，仍不代表其他环境或客户端都已验证。

若要在自己的机器上检查，可以先记录 `dockerd` 和 `rootlesskit` 的 FD 数，再对**rootless 专用 socket**少量请求 `/version`，比较前后数量。不要把 `/var/run/docker.sock` 与 rootless 用户的 `$XDG_RUNTIME_DIR/docker.sock` 混用；它们可能连接不同的 daemon。此测试在受影响版本上会新增少量未释放的连接，完成后应安排修复升级。

## 生产主机升级检查

1. **先区分 daemon。** 同一台主机可以同时运行 rootful Docker 和供 CI 使用的 rootless Docker。通过 `docker info` 核对各自的服务端版本、数据目录与 socket，避免只升级了客户端或检查错实例。
2. **确认受影响的工作负载。** 记录容器与 Swarm service 的健康状态、节点数量、Docker 配置和当前包版本。升级软件包可能重启 rootful daemon；单节点 Swarm 的服务会短暂受影响。Docker 的 [live restore](https://docs.docker.com/engine/daemon/live-restore/) 不适用于 Swarm service。
3. **核对客户端兼容性。** 检查 Traefik、部署面板、监控工具以及 CI 使用的 Docker API。不要只看 `docker --version`：管理服务可能自带不同版本的 SDK。Docker 29.3.0 起最低 API 版本为 1.40，但仍应以目标版本和实际客户端测试为准。[官方发布说明](https://docs.docker.com/engine/release-notes/29/)
4. **保留恢复材料。** 保存 daemon 配置、Swarm 状态及版本清单，并确保应用数据有独立备份。预先确认旧软件包是否仍可取得；不能假定降级一定兼容升级后的数据状态。
5. **升级后验证真实入口。** 检查 rootful 与 rootless daemon、Swarm service 副本数、应用健康检查、网关访问，以及 CI 中实际需要 Docker 的 job。对本次连接泄漏，还要重复少量 `/version` 请求并比较 FD 数量。

## 后续如何更新本文

有新版本时，先核对[官方 Engine 发布说明](https://docs.docker.com/engine/release-notes/)与受影响组件的发布说明，再更新文首的「截至日期」、版本表和实际验证结果。只记录会改变升级判断的修复、兼容性变化及一手验证；未实际运行的版本明确标为仅依据发布说明。

**更新记录**

- 2026-12-05：补充升级后的完整 CI 验证结果。
- 2026-12-04：建立追踪页；记录 29.10.1、rootless `/version` 连接泄漏及升级检查项。
