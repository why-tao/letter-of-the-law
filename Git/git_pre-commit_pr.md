以下是以 **GitCode** 平台为例，主分支为 `master` 的完整指南。每条命令的作用已用注释或简短说明标出，方便初级测试工程师和资料工程师理解。

---

## 1. 环境准备

### 1.1 Git 安装与基础配置
```bash
# 查看 Git 是否安装及版本
git --version

# 设置提交代码时显示的用户名（与 GitCode 账号一致）
git config --global user.name "你的名字"

# 设置提交代码时显示的邮箱
git config --global user.email "你的邮箱@example.com"
```

### 1.2 配置 SSH 密钥（GitCode）
```bash
# 生成一对 SSH 密钥，-t ed25519 指定密钥类型，-C 添加注释（通常是邮箱）
ssh-keygen -t ed25519 -C "你的邮箱@example.com"

# 查看并复制生成的公钥，后续粘贴到 GitCode 中
cat ~/.ssh/id_ed25519.pub
```
- 登录 GitCode → 右上角头像 → 设置 → SSH 密钥，粘贴公钥并保存。
- 作用：让 GitCode 通过密钥认证你的身份，无需每次输入密码。

### 1.3 配置网络代理（如公司内网需要）
如果访问 GitCode 需要代理，根据实际代理地址修改以下命令。

#### HTTP/HTTPS 代理（推荐）
```bash
# 设置全局 HTTP 代理，用于 git clone/push 走 HTTP/HTTPS 协议时
git config --global http.proxy http://代理地址:端口

# 设置全局 HTTPS 代理
git config --global https.proxy http://代理地址:端口

# 取消代理设置
git config --global --unset http.proxy
git config --global --unset https.proxy
```

#### SSH 代理（当使用 git@ 地址时）
在 `~/.ssh/config` 文件中添加（如无则新建该文件）：
```
Host gitcode.com
    # 通过代理服务器的 connect 连接目标主机
    ProxyCommand nc -X connect -x 代理地址:端口 %h %p
```
- 作用：让 SSH 连接也走代理，适用于 `git@gitcode.com` 这种地址。

### 1.4 安装并配置 pre-commit
```bash
# 使用 pip 安装 pre-commit 工具（需要 Python 3 环境）
pip install pre-commit

# 进入你的项目目录（其中需要有 .pre-commit-config.yaml 配置文件）
cd 项目目录

# 在本地 Git 仓库中安装 pre-commit 钩子，之后每次 git commit 会自动触发检查
pre-commit install

# 【可选】手动对所有已跟踪文件运行一次 pre-commit 检查，验证环境是否正常
pre-commit run --all-files
```
- 作用：在每次提交前自动运行代码风格、格式等检查，避免不符合规范的代码推送到远端。

---

## 2. 工作流程（GitCode Fork + PR 模式）

### 2.1 Fork 并克隆仓库
1. 在 GitCode 项目页面右上角点击 **Fork**，将原项目复制到你的个人空间。
2. 执行以下命令克隆你自己的 Fork 到本地。

```bash
# 从你的远程 Fork 仓库克隆到本地（默认分支为 master）
git clone git@gitcode.com:你的用户名/仓库名.git

# 进入项目目录
cd 仓库名
```

### 2.2 添加并同步上游仓库
```bash
# 将原始项目仓库添加为名为 upstream 的远程源（只需执行一次）
git remote add upstream git@gitcode.com:原始命名空间/仓库名.git

# 查看已配置的远程源，确认 origin（你的Fork）和 upstream（原项目）均已存在
git remote -v
```

**始终保持本地 master 与上游 master 同步：**
```bash
# 抓取上游仓库的所有分支及提交记录（不会自动合并）
git fetch upstream

# 切换到本地 master 分支
git checkout master

# 将本地 master 变基到上游 master 的最新位置，使提交历史保持线性
git rebase upstream/master

# 将更新后的本地 master 推送到你自己的 Fork 仓库，确保远程也同步
git push origin master
```
- 作用：避免你的代码基础版本过旧，减少后续 PR 时的冲突。

### 2.3 创建功能分支并开发
```bash
# 切换到本地最新的 master 分支
git checkout master

# 拉取 origin/master 的最新更新（相当于 fetch + merge）
git pull

# 基于当前 master 创建一个新的分支并切换到该分支
git checkout -b feature/my-change

# 【开始修改代码...】
# 将改动添加到暂存区（. 表示所有改动，也可指定单个文件）
git add 修改的文件

# 提交改动，并添加说明信息
git commit -m "描述你的改动"
```
- `git commit` 执行时，pre-commit 钩子会自动运行检查；检查通过后才会生成提交。
- 若检查失败，根据提示修改错误后，重新 `git add` 并再次 `git commit` 即可。

### 2.4 推送分支并发起 Pull Request
```bash
# 将本地 feature/my-change 分支推送到你的 Fork 仓库（-u 建立追踪关系）
git push -u origin feature/my-change
```
- 推送成功后，回到 GitCode 你的 Fork 页面，点击 **创建 Pull Request**。
- 填写标题和描述，目标分支选择 **上游仓库的 master**，提交 PR 等待审核。

---

## 3. 冲突处理

### 3.1 功能分支与上游 master 冲突
在开发期间，如果原始仓库的 `master` 分支有了新提交，你的功能分支就会落后，可能产生冲突。

```bash
# 先获取上游最新的提交记录
git fetch upstream

# 切回你的功能分支
git checkout feature/my-change

# 将你的功能分支上的提交，重新应用到最新的 upstream/master 之上
git rebase upstream/master
```
- 如果出现冲突，Git 会提示哪些文件有冲突，你需要手动编辑这些文件，解决冲突标记。
- 解决冲突后：
```bash
# 将解决冲突后的文件标记为已解决
git add 解决冲突的文件

# 继续 rebase 过程
git rebase --continue
```
- 如果想放弃本次 rebase 操作，恢复原状：
```bash
git rebase --abort
```
- rebase 完成（且无冲突）后，由于提交历史被改写，需要强制推送到你的远程分支：
```bash
git push --force-with-lease origin feature/my-change
```
> `--force-with-lease` 比 `-f` 更安全，可防止意外覆盖他人新推送的提交。
- 强制推送后，GitCode 上对应的 PR 页面会自动更新，冲突标记消失。

### 3.2 合并多个提交（按项目要求 squash）
如果项目要求 PR 中只包含一个或少量清晰提交，可以将多个小提交合并。
```bash
# 进入交互式 rebase，以 upstream/master 为基准
git rebase -i upstream/master
```
- 在打开的文本编辑器中，保留第一行的 `pick`，将后面几行的 `pick` 改为 `squash`(s) 或 `fixup`(f)。
- 保存退出后，会提示你编辑新的合并提交信息。
- 编辑并保存后，合并完成。

```bash
# 再次强制推送更新远端分支
git push --force-with-lease origin feature/my-change
```

---

## 4. 私有仓库的处理

私有仓库的协作方式有两种，冲突解决命令完全相同，仅权限和远程地址不同。

### 4.1 你有直接推送权限（无 Fork）
```bash
# 直接克隆团队仓库
git clone git@gitcode.com:团队/仓库.git
cd 仓库

# 创建功能分支
git checkout -b feature/my-change

# 开发、暂存、提交（略）
git push -u origin feature/my-change
```
- 在 GitCode 上从 `feature/my-change` 向 `master` 发起 PR。

**同步目标分支并解决冲突：**
```bash
git fetch origin
git rebase origin/master   # 或 git merge origin/master
# 如有冲突，按前面步骤解决
git push --force-with-lease origin feature/my-change
```

### 4.2 使用内部 Fork 模式
流程与公共仓库完全一致，只需将 `upstream` 地址换为内部主仓库地址。

---

## 5. 常见问题速查

| 场景 | 命令 | 作用说明 |
|------|------|----------|
| 手动全量运行 pre-commit | `pre-commit run --all-files` | 对项目中所有文件执行检查，验证环境或修复后验证 |
| 跳过 pre-commit 提交（慎用） | `git commit --no-verify -m "..."` | 绕过 pre-commit 钩子直接提交，紧急情况使用 |
| 查看工作区状态 | `git status` | 显示哪些文件被修改、哪些已暂存 |
| 查看精简提交历史 | `git log --oneline` | 以一行一个提交的方式快速浏览历史 |
| 丢弃工作区改动 | `git checkout -- 文件名` | 将文件恢复到最近一次提交或暂存的状态 |
| 撤销最近一次提交但保留改动 | `git reset --soft HEAD~1` | 取消提交，文件改动回到暂存区，可重新修改后提交 |
| 查看远程仓库地址 | `git remote -v` | 列出所有远程源及对应地址 |
| 临时保存当前修改 | `git stash` | 将未提交的改动暂存起来，让工作区干净 |
| 恢复最近一次暂存 | `git stash pop` | 将 stash 中保存的修改还原到工作区并删除该暂存 |
| 查看 Git 代理设置 | `git config --global --get http.proxy` | 输出当前设置的 http 代理，未设置则无输出 |

---

这份指南按 GitCode 实际流程（Fork + PR），以 `master` 为主分支，加入了代理配置，每条命令都有简明解释。按照步骤操作即可顺利完成环境准备、日常开发和冲突处理。