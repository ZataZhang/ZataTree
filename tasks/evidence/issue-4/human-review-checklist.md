# Issue #4 人工审阅清单

**人工决策：** 审阅 12 月 1 日四条动态的来源、日期归档和客观表述；如需调整，请在 Draft PR 中提出。

**Issue：** [#4 每日科技新闻更新（2026-12-02）](https://github.com/ZataZhang/ZataTree/issues/4)

**分支 / PR：** `kc/zatazhang/zatatree/issue-4`（跟踪 `zata/hugo`）；[PR #5](https://github.com/ZataZhang/ZataTree/pull/5)（Draft）。

## 改动与证据

- 更新 [`content/post/科技月报/科技月报-2026/index.md`](../../../content/post/科技月报/科技月报-2026/index.md)：设置 `lastmod: 2026-12-02`，新增 12 月第一周及四条 12 月 1 日动态。
- 原始来源：[Ai2 / DR Tulu 2](https://huggingface.co/blog/allenai/dr-tulu2)、[Amazon / Ergo](https://www.aboutamazon.com/amazon-ergo)、[AWS / Greenlight](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/)、[OpenAI / AWS 合作](https://openai.com/index/openai-aws-reinvent-2026/)。文章已注明发布方评测、许可、预览或资格限制。

## 校验与未验证事项

- `hugo --gc --minify`：首次尝试因沙箱禁止创建用户缓存目录而退出；将缓存改到工作区临时目录后重跑成功（退出码 0，生成英文 9 页、简中 903 页）。本机为 Hugo 0.165.0 extended，构建有弃用提示及 search/archives 页面提示，无编译错误；临时缓存已清理。
- 审阅修复后使用 Hugo 0.165.0 extended 和临时缓存、资源及输出目录重跑 `hugo --gc --minify`，退出码 0，生成英文 9 页、简中 903 页，仍有上述提示。README 内容索引检查通过。PR 基线 `d1a1f84` 与当前 PR 头提交 `d163d82` 分别对修复后的工作树执行 `git diff --check`，均通过。
- 仓库指引要求 Hugo 0.141.0 extended，本次未在该版本复测；也未独立复现发布方公布的模型评测或验证线上部署效果。Hugo 构建不会检查站外链接的长期可用性。

## 交接与 Issue 关闭条件

Issue 原要求仅提交文章改动。本轮审阅明确要求在分支中保留人审清单，因此本清单是 PR 中唯一的额外文件。

在人审时确认新闻取舍和摘要表述；该清单是审阅辅助，不增加 Issue 验收门槛。Issue 的关闭条件是 Draft PR 包含 `Closes #4` 并在审阅后合并。
