# Git 基本命令

## 前置概念

### Git 版本控制下的三种工程区域

#### 1. 版本库（Repository）

在工作区中有一个隐藏目录 `.git`，这个文件夹就是 Git 的 **版本库**，里面存放了 Git 用来管理该工程的所有版本数据，也可以叫 **本地仓库**。

#### 2. 工作区（Working Directory）

日常工作的代码文件或者文档所在的文件夹。

#### 3. 暂存区（stage）

一般存放在工程目录 `.git/index` 文件夹中，所以我们也可以把 **暂存区** 叫作 **索引**（index）。

### Git 版本控制下的三种文件状态

#### 1. 已提交（committed）

该文件已经被安全地 **保存** 在 **本地数据库** 中了。

#### 2. 已修改（modified）

修改了某个文件，但还没有提交保存。

#### 3. 已暂存（staged）

把修改的文件放在下次提交时要保存的清单中。

## 工程准备

### git init

用于 **在本地目录下新建 git 项目仓库**。

执行 `git init` 后，在当前目录下自动生成一个名为 `.git` 的目录，代表当前项目所在目录已经纳入 Git 管理。`.git` 目录下存放着本项目的 Git 版本库，不建议初学者改动 `.git` 目录下的文件内容。

### git clone

用于克隆远端工程到本地磁盘。

1. 确定自己Git账号拥有访问、下载该工程的权限。
2. 获取该工程的Git仓库URL
3. 本地命令行执行 `git clone [URL]` 或 `git lfs clone [URL]`

> [!NOTE] 说明
> 如果你所在的项目git服务器已支持 git-lfs，对二进制文件进行了区别管理，那么克隆工程的时候务必使用 `git lfs clone`，否则克隆操作无法下载到工程中的二进制文件，工程内容不完整。

## 新增/删除/移动文件到暂存区

### git add

**把修改的文件提交到暂存区**。

- 如果该文件是新创建的，尚未被 git 跟踪，需要先执行 `git add [files]` 将该文件添加到暂存区，再执行提交。
- 如果文件已经被 git 追踪，即曾经提交过的。在**早期版本**的git中，需要 `git add` 再提交；在**较新版本**的git中，不需要git add 即可提交。

### git rm

将指定文件彻底从当前分支的缓存区 **删除**，因此它从当前分支的下一个提交快照中被删除。

如果一个文件被 `git rm` 后进行了提交，那么它将脱离git跟踪，这个文件在之后的节点中不再受git工程的管理。

执行 `git rm` 后，该文件会在缓存区消失。也可以直接从硬盘中删除文件，然后对该文件执行 `git commit`，git会自动将删除的文件从索引中移除，效果一样。

### git mv

用于 **移动** 文件或 **重命名** 文件。

**例1**：需要将文件 `codehunter_nginx.conf` 从当前目录 **移动** 到 `config` 目录下，可执行：

```bash
git mv codehunter_nginx.conf config
```

**例2**：需要将文件 `codehunter_nginx.conf` **重命名** 为 `new_nginx.conf`，可执行：

```bash
git mv config/codehunter_nginx.conf config/new_nginx.conf
```

## 查看工作区

### git diff

用于比较两个项目中任意两个版本（分支）的差异，也可以用来比较当前的索引和上次提交间的差异。

- 比较两个节点之间的差异：`git diff 423b7e8 f2efb7f`
- 比较两个分支之间的差异：`git diff master..lin/develop/framework`
- 当前的索引和上次提交间的差异：`git diff --cached`
- 在 `diff` 后面加上 `--name-status` 参数，只看文件列表：`git diff master..lin/develop/framework --name-status`

### git status

用于显示工作目录和暂存区的状态。

使用此命令能看到修改的git文件是否已被暂存，新增的文件是否纳入了git版本库的管理。

下例中的信息表中：

- `Git/git常见问题.md` 已被 **修改并暂存**
- `MARKDOWN/基本语法.md` 已被 **修改但未暂存**
- `Git/markdown语法.md` 已被 **删除但未暂存**
- `Git/Git基本命令.md` 已被 **新建但未跟踪**

```ini
$ git status
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        modified:   "Git/git常见问题.md" 绿色

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   "MARKDOWN/基本语法.md" 红色
        deleted：   "Git/markdown语法.md"  红色

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        "Git/Git基本命令.md" 红色

```

## 提交更改的文件

### git commit

将暂存区里的文件改动提交到本地的版本库。

> [!NOTE] 说明
> 
> - 在此强调，提交这个动作是本地动作，是往本地的版本库中记录改动，不影响远端服务。
> - `git commit`一般需要附带提交描述信息，所以常见用法是：`git commit file_name -m "描述信息"`

- 提交成功后，git日志可查到此次提交的id和提交描述信息：`git log`。
- 如果要一次性提交所有在暂存区改动的文件到版本库，可以执行：`git commit -am "描述信息"`。

## 查看日志

### git log

用于 **查看提交历史**。

默认不加其他参数的话，`git log` 会按提交时间由近到远列出所有的历史提交日志。每个日志基本包含提交节点、作者信息、提交时间、提交说明等。

`git log` 配合不同的参数具有相当强大的展示功能，常见的如`--name-status/-p/--pretty/--graph` 等。

## 推送远端仓库

### git push

在使用 `git commit` 命令将自己的修改从暂存区提交到本地版本苦后，可以使用 `git push` 将本地版本库的分支推送到远程服务器上对应的分支。

成功推送到远端仓库后，其他开发人员可以获取到你新提交的内容。

常用的推送命令格式：`git push origin branch_name`

`branch_name` 决定了你的本地分支推送成功后，在远端服务器上的分支名，其他人据此可以获取该分支上的改动内容。

你的本地分支名可以与推送到远端的分支名不同：`git push origin branchname:new_branch_name`

## 分支管理

### git branch

### git checkout & git branch -d

### git pull

## 分支合并 - git merge & git rebase

## 撤销操作（强制回退到历史节点） - git reset & git checkout
