# Git

## Git常用命令

PR中有多个提交记录，每个提交记录中对多个文件进行了修改，如何单独回退某个提交中对某个文件的修改？要在包含多个提交、多个文件的 PR 中，只撤销某一个特定 commit 对某一个特定文件所做的修改，最安全且不破坏提交历史的方法是使用 git restore 或 git checkout。

你可以通过以下两个步骤精准搞定：

第一步：获取你要回退的那个提交的哈希值（Commit ID）

在 VS Code 终端运行以下命令查看提交历史，找到你想撤销的那次提交的前一次提交的 ID，或者直接找到那次错误的 Commit ID：

```bash
git log --oneline
```

假设你的提交历史如下：
c333333 (最新提交) - 修改了文件 A, 
Bb222222 (你想回退的提交) - 修改了文件 B, C（你只想把这里文件 B 的修改退回）
a111111 (你想回退的提交的前一个状态)

第二步：精准回退单个文件

方法 A：将文件恢复到该提交“之前”的状态（最推荐，逻辑最清晰）如果你想彻底抹去 b222222 对文件 B 的修改，只需把文件 B 恢复到它在 a111111 时的样子：

```bash
git restore --source=<目标版本ID> <文件路径>
git restore --source=a111111 path/to/fileB
```

方法 B：反向撤销该提交对单个文件的修改（适合复杂的中间提交）
如果你只想把 b222222 这一步里对文件 B 做的改动“倒腾回去”，而不影响其他文件，可以利用 git show 生成反向补丁并应用：bash# 生成该提交对单个文件的反向修改，并直接应用到当前工作区

```bash
git show b222222 -- path/to/fileB | git apply -R
```

第三步：提交并推送到 PR

执行完上述恢复命令后，运行 git status 会发现文件 B 已经变成了修改状态（内容已经退回去了）。
重新暂存该文件：`bashgit add path/to/fileB`
提交这个修复：`bashgit commit -m "revert changes to fileB from previous commit"`
请推送到远程，PR 会自动更新，此时该文件的多余修改就被抹平了：`bashgit push origin <你的分支名>`

## pre-commit

[pre-commit本地运行指南](https://gitcode.com/Ascend/community/blob/master/docs/contributor/pre-commit-guide.md)

```bash
pip install pre-commit  # 安装pre-commit工具
pre-commit install --install-hooks # 安装git hook，请在代码仓根目录执行，注释掉.pre-commit-config.yaml 文件中的 gitleaks

git add .   # 将改动的文件放入暂存区，准备对其进行扫描
pre-commit run --all-files --show-diff-on-failure   # 显示不同
SKIP=gitleaks pre-commit run --all-files --show-diff-on-failure   # SKIP=gitleaks 相当于注释掉.pre-commit-config.yaml 文件中的 gitleaks

pre-commit run clang-format --all-files     # 单独跑 clang-format

```

跳过认证提交：`git commit -m "修改" --no-verify`
将本次修改合入到上次commit中：`git commit --amend --no-edit`

## 查找中英文之间的空格并删除

- 查找文本框：`([\u4e00-\u9fa5])\s+([a-zA-Z])|([a-zA-Z])\s+([\u4e00-\u9fa5])`
- 替换文本框：`$1$2$3$4`
