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

### 查看分支

- 查看**本地**工程的所有git分支名称，执行 `git branch`
- 如果要查看**远端**服务器上拥有哪些分支，执行 `git branch -r` 即可，返回的分支名带 origin 前缀，表示在远端
- 如果想要查看**远端**服务器和**本地**工程所有的分支，执行 `git branch -a` 即可

### 新建分支

**git branch 和 git branch -b 的异同**

- 相同点：git branch 和 bit branch -b 都用于新建分支（默认基于当前分支节点创建）
- 不同点：
  - git branch 新建分支后并不会切换到新分支
  - git branch -b 新建分支后会自动切换到新分支

**常用的新建分支命令格式**

- `git branch new_branch_name`
- `git branch -b new_branch_name`
- `git checkout -b new_branch_name`，也可用于新建并切换分支

### 删除分支

#### 删除本地分支

`git branch -d` 和 `git branch -D` 都可以用来删除本地分支，后者 **大写表示强制删除**。

有时当事分支中包含了未合并的改动，或者当事分支是当前所在分支，则 `-d` 无法删除，需要使用 `-D` 强制删除。

**常用的删除分支命令格式**

- `git branch -d branch_name`
- `git branch -D branch_name`

#### 删除远程分支

删除服务器上的远程分支可以使用 `git branch -d -r branch_name`，其中 `branch_name` 为本地分支名。删除后还要推送到服务器上才行，即 `git push origin : branch_name`

### 切换分支

`git checkout`：用来切换分支，比较官方的叫法是“检出”

有时当前分支工作区存在修改而未提交的文件，与目的分支上的内容冲突，会导致 `checkout` 切换失败，这时可以使用 `git checkout -f` 进行 **强制切换**。

**常用的切换分支命令格式**：`git checkout branch_name`

`git checkout` 对象可以是分时，也可以是某个提交节点或者节点下的某个文件。

### git pull

从远端服务器中获取某个分支的更新，再与本地指定的分支进行自动合并。

**常用的切换分支命令格式**：`git pull origin remote_branch:local_branch`

如果远程指定的分支与本地指定的分支相同，则可直接执行：`git pull origin remote_branch`

### git fetch

从远端服务器中获取某个分支的更新到本地仓库。

> [!NOTE] 注意
> 与 **git pull** 不同，`git fetch` 在获取更新后，并不会进行合并（`git merge`）操作，给用户一个操作空间，确认 `git fetch` 内容符合预期后，再决定是否手动合并节点。

**常用的获取远端分支更新命令格式**：`git fetch origin remote_branch:local_branch`

如果远端指定的分支与本地指定的分支相同，则可以直接执行 `git fetch origin remote_branch`

## 分支合并

### git merge

从指定的分支（节点）合并到当前分支的操作。

git会将指定的分支与当前分支进行比较，找出二者最近的一个共同节点base，之后将指定分支在base之后分离的节点合并到当前分支上。分支合并，实际上是分支间差异提交节点的合并。

**常用的切换分支命令格式**：`git merge branch_name`

### git rebase

用于合并目标分支内容到当前分支。

git rebase 这条命令用于分支合并，git merge 也是用于合并。如果你要将其他分支的提交节点合并到当前分支，那么git rebase 和 git merge 都可以达到目的。

**常用的合并命令格式**：git rebase branch_name

git rebase、git merge 背后的实现机制和对合并后节点造成的影响有很大差异，有各自的风险存在。

## 撤销操作（强制回退到历史节点）

### git reset

用于撤销当前工作区中的某些 git add / commit 操作，可将工作区内容回退到历史提交节点。

**常用的工作区回退命令格式**：`git reset commit_id`

> [!NOTE] 说明
> `git reset --mixed/hard/soft` 的三种参数模式设计概念较多，请自行学习。

### git checkout

`git checkout .`：用于回退本地所有修改而未提交的文件内容。

> [!WARNING] 须知
> `git checkout .`是条有风险的命令，因为它会取消本地工作区的修改（相对于暂存区），用暂存区的所有文件直接覆盖本地文件，达到回退内容的目的。但它不给用户确认机会，所以**谨慎使用**。

**常用的切换分支命令格式**：`git checkout .`

如果仅仅想回退某个文件的未提交改动，可以使用 `git checkout -filename` 来达到目的；如果想将工具区回退（检出）到某个提交版本，可以使用 `git checkout commit_id`。
