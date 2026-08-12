# Git 常用命令速查表（渐进式）

本速查表按由简到繁的顺序排列，便于渐进式学习：先做必要配置，然后掌握基本使用、检查与差异、分支与工作流、远程操作、撤销恢复，最后是进阶调试与示例别名。所有示例均使用 `bash` 风格命令块。

> **提示：** 本文面向想快速上手 Git 的读者。建议先阅读“快速开始”，随后按目录的顺序逐步学习。

## 快速开始（只看这部分即可运行最常用流程）

- 克隆仓库：

```bash
git clone <repo-url>
```

- 查看状态、暂存与提交：

```bash
git status
git add .
git commit -m "message"
```

- 推送到远程：

```bash
git push origin <branch>
```

## 目录

- [Git 常用命令速查表（渐进式）](#git-常用命令速查表渐进式)
  - [快速开始（只看这部分即可运行最常用流程）](#快速开始只看这部分即可运行最常用流程)
  - [目录](#目录)
  - [使用前的配置（必做）](#使用前的配置必做)
  - [基本使用（入门）](#基本使用入门)
  - [检查与差异（常用查看）](#检查与差异常用查看)
  - [分支管理与工作流（进阶）](#分支管理与工作流进阶)
    - [新功能分支并推送](#新功能分支并推送)
    - [从远程 master 更新并在本地变基你的分支](#从远程-master-更新并在本地变基你的分支)
    - [在 master 合并并推送](#在-master-合并并推送)
  - [远程仓库（协作）](#远程仓库协作)
  - [撤销与恢复（小心使用）](#撤销与恢复小心使用)
  - [进阶与调试](#进阶与调试)
  - [附录：有用别名与小贴士](#附录有用别名与小贴士)

---

## 使用前的配置（必做）

- 设置用户名和邮箱

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

- 查看当前配置

```bash
git config --list
```

- 设置常用别名（推荐，节省敲击）

```bash
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.lg "log --oneline --graph --decorate --all"
```

---

## 基本使用（入门）

- 初始化仓库

```bash
git init
```

- 克隆远程仓库

```bash
git clone <repo-url>
```

- 查看工作树状态

```bash
git status
```

- 暂存改动

```bash
git add <file>
# 或 暂存所有
git add .
```

- 提交改动

```bash
git commit -m "commit message"
```

- 修改最近一次提交（补提交信息或包含新改动）

```bash
git commit --amend
```

- 提交已跟踪文件的所有改动（快捷）

```bash
git commit -am "message"
```

---

## 检查与差异（常用查看）

- 历史（简洁带图）

```bash
git log --oneline --graph --decorate --all
```

- 工作区与暂存区差异

```bash
git diff
```

- 暂存区与上次提交差异

```bash
git diff --staged
```

- 查看某次提交中某文件内容

```bash
git show <commit>:path/to/file
```

- 查看某行最后修改者

```bash
git blame path/to/file
```

- 本地引用日志（找回丢失的 HEAD / 分支）

```bash
git reflog
```

---

## 分支管理与工作流（进阶）

- 列出本地分支

```bash
git branch
```

- 创建分支

```bash
git branch <name>
```

- 切换分支

```bash
git checkout <name>
```

- 创建并切换到新分支

```bash
git checkout -b <new-branch>
```

- 删除本地分支

```bash
git branch -d <name>    # 已合并则安全
git branch -D <name>    # 强制删除
```

- 合并分支（在目标分支上执行）

```bash
git merge <branch>
```

- 交互式变基（整理提交、线性历史）

```bash
git rebase -i <base>
```

- 解决冲突后继续

```bash
git add <conflicted-file>
git rebase --continue
# 在 merge 场景下，通常用 git add 然后 git commit
```

- 暂存区（stash）用于临时保存未提交改动

```bash
git stash push -m "msg"
git stash list
git stash apply   # 恢复但保留 stash
git stash pop     # 恢复并删除 stash
```

- 标签（用于 release）

```bash
git tag v1.0
git tag -a v1.0 -m "release 1.0"
```

- 典型本地工作流示例

### 新功能分支并推送

```bash
git checkout -b feature/xxx
git add .
git commit -m "feat: xxx"
git push -u origin feature/xxx
```

### 从远程 master 更新并在本地变基你的分支

```bash
git fetch origin
git checkout feature/xxx
git rebase origin/master
```

### 在 master 合并并推送

```bash
git checkout master
git pull
git merge --no-ff feature/xxx
git push
```

---

## 远程仓库（协作）

- 查看远程地址

```bash
git remote -v
```

- 添加远程

```bash
git remote add origin <url>
```

- 获取远程更新（仅下载，不合并）

```bash
git fetch
```

- 拉取并合并（默认为 fetch + merge；可使用 rebase）

```bash
git pull
# 或 使用 rebase 策略
git pull --rebase
```

- 推送分支到远程

```bash
git push origin <branch>
```

- 安全的强制推送（优先推荐）

```bash
git push --force-with-lease origin <branch>
```

- 推送标签

```bash
git push origin v1.0
# 或 推送所有标签
git push origin --tags
```

---

## 撤销与恢复（小心使用）

- 恢复到暂存区内容（撤销工作区改动）

```bash
git restore <file>
```

- 从暂存区撤回（取消 git add）

```bash
git restore --staged <file>
```

- 重置 HEAD（不同级别）

```bash
git reset --soft <commit>   # 只移动 HEAD，保留暂存与工作区
git reset --mixed <commit>  # 重置暂存（默认）
git reset --hard <commit>   # 重置暂存和工作区（危险）
```

- 创建反向提交以撤销历史（更安全）

```bash
git revert <commit>
```

---

## 进阶与调试

- 用二分法定位引入 bug 的提交

```bash
git bisect start
git bisect bad
git bisect good <commit>
```

- 使用 reflog 找回丢失的引用或提交

```bash
git reflog
```

---

## 附录：有用别名与小贴士

- 常用别名（可拷贝到 `~/.gitconfig`）

```bash
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.lg "log --oneline --graph --decorate --all"
```

- 常见注意点

  - 在执行破坏性命令（如 `reset --hard`、`push --force`）前先确认影响范围并备份必要分支；

  - 操作远程分支前经常使用 `git fetch` + `git status` 或 `git pull --rebase` 来保持历史整洁；

  - 经常查看 `git status` 和 `git diff` 来减少误操作。

文件已按学习难度重排并保存：`AI/git-cheatsheet.md`。
