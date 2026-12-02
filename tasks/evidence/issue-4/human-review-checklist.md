# Issue #4 人工审阅清单

**人工决策：** 审阅 12 月 1 日四条动态的来源、日期归档和客观表述；如需调整，请在 Draft PR 中提出。

**Issue：** [#4 每日科技新闻更新（2026-12-02）](https://github.com/ZataZhang/ZataTree/issues/4)

**分支 / PR：** `kc/zatazhang/zatatree/issue-4`（目标分支 `hugo`）；[PR #5](https://github.com/ZataZhang/ZataTree/pull/5)（Draft）。

## 改动与证据

- 更新 [`content/post/科技月报/科技月报-2026/index.md`](../../../content/post/科技月报/科技月报-2026/index.md)：设置 `lastmod: 2026-12-02`，新增 12 月第一周及四条 12 月 1 日动态。
- 原始来源：[Ai2 / DR Tulu 2](https://huggingface.co/blog/allenai/dr-tulu2)、[Amazon / Ergo](https://www.aboutamazon.com/amazon-ergo)、[AWS / Greenlight](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-greenlight-preview/)、[OpenAI / AWS 合作](https://openai.com/index/openai-aws-reinvent-2026/)。文章已注明发布方评测、许可、预览或资格限制。

## 校验与未验证事项

- Hugo 0.165.0 extended 执行 `hugo --gc --minify`，使用临时缓存、资源及输出目录和 `--noBuildLock`，退出码 0，生成英文 9 页、简中 903 页。构建输出包含配置弃用及 search、archives 页面缺失警告。首次尝试使用了当前版本不支持的 `--resourceDir`，改用环境变量 `HUGO_RESOURCEDIR` 后通过。仓库指定的 0.141.0 extended 未复测。
- `python3 tools/readme_index.py --check` 通过。

- PR #5 基线为 `d1a1f84bcfc8e613409b72b6283c97ad9d33ce96`。修复前的远端头提交 `e85e5bcd3a37f65749e61196be6a67f61660eb86` 与基线比较，包含月报、人审清单和审阅状态文件三项，`git diff --check` 通过。
- 交付月报的 Git blob 为 `62381962dedc476afe6c055cdef328d3174bbcfe`，可用 `git rev-parse <交付提交>:content/post/科技月报/科技月报-2026/index.md` 核对。
- 交付树以基线和修复后的文件内容重建。对基线运行 `git diff --check <基线> <交付树>` 通过，`git diff --name-status <基线> <交付树>` 仅列出以下两项。Runner 生成提交后，可用实际提交替换命令中的交付树重新核对。

  | 状态 | 路径 |
  | --- | --- |
  | M | `content/post/科技月报/科技月报-2026/index.md` |
  | A | `tasks/evidence/issue-4/human-review-checklist.md` |

## 交接与 Issue 关闭条件

Issue 原要求仅提交文章改动。本轮审阅明确要求在分支中保留人审清单，因此本清单是 PR 中唯一的额外文件。

在人审时确认新闻取舍和摘要表述；该清单是审阅辅助，不增加 Issue 验收门槛。Issue 的关闭条件是 Draft PR 包含 `Closes #4` 并在审阅后合并。
