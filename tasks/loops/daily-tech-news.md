---
id: daily-tech-news
schedule: "17 17 * * *"
timezone: Asia/Shanghai
repo_id: zatatree
managed_by: agent-daemon
issue_type: feature
agent: mcode
labels:
  - direct-pr
  - auto-merge
output: issue
queue_ready: true
run_now: false
priority: P2
slug: daily-tech-news
---

# 每日科技新闻更新（{{date}}）

为 ZataTree 博客追加 **{{date}}**（北京时间）的精选科技与 AI 动态。

## 任务目标

1. 联网检索近 24–48 小时内（以北京时间 `{{date}}` 为基准）人工智能、Agent、大模型、开发者工具、软件与基础设施领域 **3–5 条**高价值一手科技动态。
   - 优先选择官方博客、Changelog、论文、开源仓库发布页或权威技术媒体，确保每条都有真实、准确、可访问的原始链接。
   - 避免与 `content/post/科技月报/科技月报-2026/index.md` 已有条目重复。
2. 编辑 `content/post/科技月报/科技月报-2026/index.md`，严格保持现有格式与克制客观的文风：
   - 更新 frontmatter 中的 `lastmod: {{date}}`。
   - 按时间倒序组织：`# YYYY-MM` → `本月选录更新至M月D日（北京时间），各条日期按来源页面的发布日期归档。` → `## 第X周（M月D日—D日）`（附一句 `本周主线：...`）→ `### M月D日（周X）`。若当前月份或周次尚未建立，按同格式在顶部新建。
   - 每条动态采用：
     ```markdown
     [简明中文标题](一手原文链接)

     2–4 句客观中文摘要：说清发布了什么、关键能力或变化、适用范围与限制（厂商自报数据需注明来源，不做夸张宣传）。
     ```
3. 本地校验：运行 `hugo --gc --minify`，确认静态站点构建通过。在 Draft PR 正文用一句话记录构建结果即可，无需撰写独立验证报告、录制截图或提交 `tasks/evidence/` 文件。若构建失败，在 Issue 中简述报错与阻塞原因。
4. 仅提交文章改动（不要提交 `public/`、`.hugo_build.lock` 等构建产物），创建 Draft PR 并关联本 Issue。

## 触发上下文

- Trigger date: {{date}}
- Trigger time: {{datetime}}
- Loop id: {{loop_id}}
- Target repository: {{repo_id}}
