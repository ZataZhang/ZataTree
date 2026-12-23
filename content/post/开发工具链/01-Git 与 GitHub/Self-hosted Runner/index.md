---
title: Self-hosted Runner
description: "从一次 42 分钟的 CI 看懂排队、同机并发和 Docker 匿名卷清理，附 Linux 与 Windows 的安装和调度示例。"
date: 2026-02-24T09:22:30+08:00
lastmod: 2026-12-23T14:00:00+08:00
draft: false
image: images/index/index.png
categories:
    - 开发工具链
tags:
    - Git 与 GitHub
    - git&github
---


一次 CI 跑了 **42 分 04 秒**。展开日志，Python 常规测试用时 164 秒，慢测试又用了 53 秒。即使能把这两步都省掉，也只省下 3 分 37 秒。剩下的时间去哪了？

## 先查同一台机器上谁在等谁

下面是这次运行里几个任务的时间线。时间从工作流启动算起，仓库和机器名称已省略。

| 任务 | 创建 | 开始 | 结束 | 启动前等待 |
|---|---:|---:|---:|---:|
| 范围检查 | 00:01 | 16:26 | 16:39 | 16:25 |
| Python 验证 | 16:41 | 33:46 | 38:26 | 17:05 |
| 前端构建 | 16:41 | 38:29 | 40:10 | 21:48 |
| 浏览器集成测试 | 16:41 | 40:13 | 42:03 | 23:32 |

后三个任务在同一秒创建，按顺序开始。它们的 `runner_name` 相同，前一个任务结束后，后一个等了 3 秒就开始了。三个等待区间互相重叠，直接把最后一列相加会得到比整条流水线还长的时间。

这次有两个仓库共用一个组织级 Runner。把其中一个仓库的前端构建分给新注册的专属 Runner 后，原来的 Runner 还在跑浏览器测试，新的已经用 95 秒完成了构建。**这能证明任务可以同时执行。** 要回答日常 PR 快了多少，还得对比改造前后同类 PR 的排队时间和总耗时，尤其要把全量与增量分开。

### 第二个 Runner 怎么放

先看机器是否有余量。一次 pytest 可能已经开了 8 个 worker，第二个 Runner 再开 8 个，磁盘、内存和数据库也要一起承受。Linux 上可以在测试高峰查看 `vmstat 1 5`、`free -h` 和工作盘的 `df -h`，再对照服务的 CPU 配额、内存上限与 OOM 记录。

这次在一台 8 核主机上保留了原 Runner，给另一个仓库加了专属 Runner。两个服务的 CPU 权重相同，新服务的 `CPUQuota=400%` 最多允许它使用相当于 4 个逻辑核的 CPU 时间。权重决定有竞争时如何分配，机器空闲时原任务仍可以多用 CPU。另一个用户服务启动的 Docker 容器要单独检查资源限制。

同机并发前，我会先核对三件事。

1. **任务会落在哪里？** 仓库级 Runner 只给对应仓库接单，该仓库仍可能使用组织 Runner。需要指定机器时，在 `runs-on` 里加专属标签，并核对 Runner 组的仓库授权。[所有指定标签都要匹配](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/use-in-a-workflow)。
2. **两个任务会写到哪里？** 分开服务账号、安装目录、工作目录和 [Rootless Docker](https://docs.docker.com/engine/security/rootless/) 实例。数据库用动态宿主机端口。两个 Vite 进程即使用了不同的 Docker socket，也可能同时占用宿主机的 5173 端口。固定端口的任务要限制执行位置或串行执行。
3. **哪些代码可以进这台机器？** 长期运行的自托管机器会保留状态。对来源不可信的 PR 使用隔离的临时环境，不要把部署凭据交给 PR 构建任务。

### 容器删完了，磁盘为什么还在涨？

同一次排查中，工作盘使用率达到了 91%。Runner 的 Docker 环境里有 952 个卷，951 个当时没有容器引用。[Docker 卷可以在容器删除后继续存在](https://docs.docker.com/engine/storage/volumes/)。先切换到运行任务的服务账号，确认查的是同一个 daemon。

```bash
docker context show
docker info --format '{{.DockerRootDir}}'
docker system df
docker volume ls --filter dangling=true
```

最后一条只列候选。停掉的业务数据库也可能留下需要恢复的卷。先确认 Docker 数据根专供 CI 使用，再检查卷的来源、创建时间、挂载选项，以及是否仍有容器引用。

这次只回收创建满 24 小时、已无引用、能确认来源的匿名测试卷，其中 664 个是 PostgreSQL 临时卷，215 个为空。清理后工作盘使用率从 91% 降到 28%。最近一天的 74 个候选全部保留。这个保留期只适用于这里的临时测试数据。

定时清理也用同一套筛选条件，删除前再让 Docker 检查占用。验收时重跑预览，确认近期卷和用途不明的卷还在，再检查下次运行时间。不要在共享服务器上执行全局清理。

## 从 Windows 开发机部署到另一台 Windows 机器

在 GitHub 上，进入你的代码仓库，点击 **Settings**，然后选择 **Actions**，再进入 **Runners** 页面。点击 **New self-hosted runner**，选择 **Windows** 操作系统及对应的架构（通常是 x64）。

随后，在你的目标 Windows 机器上打开 PowerShell，按照 GitHub 页面上提供的步骤逐行复制并运行命令。这些命令会下载 Runner 程序、进行身份验证并将其注册到你的仓库中。

在配置的最后一步，建议将 Runner 安装为 **Windows 服务 (Windows Service)**，这样目标机器每次开机都会自动启动 Runner，随时准备接收部署任务。

在目标机器上更新软件时，通常会遇到“文件被占用”的问题。因此，你需要写一个简单的 PowerShell 脚本来处理部署逻辑。例如，你的软件运行在 `C:\Deployments\MyApp`：

1. 停止正在运行的软件进程（或 Windows 服务）。
2. 将新编译好的文件复制到 `C:\Deployments\MyApp` 并覆盖。
3. 重新启动软件。

在你的开发机上，在项目根目录下创建一个文件夹 `.github/workflows/`，并在其中新建一个文件（例如 `deploy.yml`），填入以下内容：

```yaml
name: Windows Auto Deploy

# 当推送到 main 分支时触发
on:
  push:
    branches: [ "main" ]

jobs:
  build-and-deploy:
    # 预先给目标 Windows 机器添加 myapp-deploy 专属标签
    runs-on: [self-hosted, windows, myapp-deploy]
  
    steps:
      - name: 1. 获取最新代码
        uses: actions/checkout@v4

      - name: 2. 编译项目 (根据你的语言修改)
        run: |
          echo "开始编译..."
          # 例如 C# 项目: dotnet build -c Release
          # 例如 Node 项目: npm install && npm run build
        
      - name: 3. 停止当前运行的程序
        run: |
          # 假设你的程序叫 MyApp.exe
          Stop-Process -Name "MyApp" -ErrorAction SilentlyContinue
          # 如果是 Windows 服务，使用: Stop-Service -Name "MyService"

      - name: 4. 部署/覆盖文件
        run: |
          echo "复制文件到运行目录..."
          # 将编译好的产物复制到目标文件夹 (根据实际路径修改)
          Copy-Item -Path ".\bin\Release\net8.0\*" -Destination "C:\Deployments\MyApp" -Recurse -Force

      - name: 5. 重启程序
        run: |
          echo "启动程序..."
          # 启动进程或重启服务
          Start-Process -FilePath "C:\Deployments\MyApp\MyApp.exe"
          # 如果是 Windows 服务，使用: Start-Service -Name "MyService"
```

部署账号只授予写入目标目录、管理目标服务所需的权限。示例中的编译步骤要换成项目的实际命令。仅让受信任的发布工作流使用部署机器，提前保留上一版产物以便回滚。

目标机器性能较弱时，可以让 GitHub 托管的 Windows 机器编译并上传产物，目标机器只负责下载和部署。

## Self-hosted Runner 搭建教程

需要访问内网资源或特定硬件时，可以将自己的机器注册为 Runner。算成本时也要计入主机、存储和运维时间。

### 注册 Runner

进入仓库 **Settings → Actions → Runners → New self-hosted runner**（组织级别则在组织 Settings 中），选择对应的操作系统和架构，页面会生成一段包含一次性 registration token 的命令，照着执行即可。

### Linux 安装示例

按注册页给出的架构和版本下载压缩包，核对同一版本的校验值，在独立目录解压。用专用的普通账号执行页面生成的 `config.sh` 命令。注册成功后，在该目录安装并检查服务。

```bash
sudo ./svc.sh install
sudo ./svc.sh start
sudo ./svc.sh status
```

如果刚才用 `./run.sh` 在前台试跑，先按 Ctrl+C 退出。工作目录在独立数据盘上时，确保服务等挂载完成再启动。

### Windows 安装示例

在 PowerShell 中执行（建议在 `C:\actions-runner` 这类位于驱动器根目录下的短路径中安装；注册为服务时需要在管理员权限下执行）：

![GitHub 生成的 Windows Self-hosted Runner 配置页面](images/index/new-runner-setup.png)

下载、核验并解压注册页面指定的版本，运行页面生成的 `config.cmd` 命令，按提示选择安装为 Windows 服务。已注册但当时没选服务的机器，按 [GitHub 的服务配置说明](https://docs.github.com/en/actions/how-tos/manage-runners/self-hosted-runners/configure-the-application) 重新配置。可以用 PowerShell 查看服务状态。

```powershell
Get-Service -Name 'actions.runner.*'
```

按页面给出的命令完成下载、校验、解压和 `config.cmd` 配置后，Runner 就会注册到仓库的 **Runners** 列表中。只要状态显示为 **Idle**，说明它已经在线并等待接收任务：

![Runners 列表中显示注册完成的 Windows Runner](images/index/runners-idle.png)

配置过程中会给 Runner 起名并选择 label（默认 `self-hosted`、`linux` 或 `windows` 等）。注册为服务后，即使关闭终端或注销用户，Runner 也会在后台常驻。

### 在 Workflow 中使用

```yaml
jobs:
  build:
    runs-on: [self-hosted, linux, x64, project-ci]  # 先为构建机添加 project-ci 标签
    steps:
      - uses: actions/checkout@v4
      - name: Build
        run: echo "running on my own machine"
```

### 注意事项

- **安全**：公开仓库不要随意接入 self-hosted runner，任何 fork 的 PR 都可能执行代码。建议仅用于私有仓库，或在仓库设置中严格限制 workflow 权限。
- **环境隔离**：job 直接运行在宿主机上，会留下缓存和文件。建议用 Docker 容器或一次性虚拟机运行 Runner，或在每次 job 前后做清理。
- **服务账户权限**：Windows 下 Runner 默认以 `NETWORK SERVICE` 运行，如果 job 需要 Docker、文件系统或网络共享权限，需在安装服务时指定有权限的账户，或在 `services.msc` 中修改服务登录账户。
- **环境依赖**：确保 Runner 所在机器已安装构建所需的工具链（Node、Python、Docker 等），且服务账户的 PATH 中可访问。
- **在线要求**：Runner 需要保持在线才能接收任务，建议通过 `systemd`（Linux）或 Windows 服务常驻运行。
