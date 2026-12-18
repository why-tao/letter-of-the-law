# Git 常见问题

`git commit --amend --no-edit`：合并到前一个commit，不加 `-m` 表示延续之前的说明，加`--no-edit`表示跳过对说明的编辑。

## PR冲突解决（同步源项目） 

> [!NOTE] 说明
>
> - 否则需要添加原主仓为上游：`git remote add upstream 原主仓的Git地址`
> - 验证是否添加成功：`git remote -v`，列出当前仓库配置的所有远程仓库名和地址。
> 查看分支与远程的同步状态：`git branch -vv`
> 如果添加时提示“已存在”但用了错误的地址,可以先删除再重新添加：
> 
> 1. `git remote remove upstream`
> 2. `git remote add upstream 原主仓的Git地址`

1. 拉取主仓最新代码
   `git fetch upstream`
2. 切换到本地 master 分支（如果已经在对应分支则忽略，此处已master为例）
    `git checkout master`
3. 把主仓的 master 分支合并到本地（第二步切换到的分支）
    `git merge upstream/master`
    如果想要合并commit，此处也可以使用 `git rebase -i upstream/master`，详情参见[合并commit](#合并commit)
4. 有冲突解决冲突（如果本地已有需求，需要先commit，不然git merge会失败）,解决后如果有（`master/MERGING`）就执行`git merge --continue`继续解决冲突。
5. 把合并到本地后的内容推送到私仓
   `git push origin master`
6. **如果**在拉**取主仓****新代码前**最有修改，如果没有add，上一步push不会将修改的内容push上去，之后将之后主仓的内容push上去
7. 拉回来对齐，确保一致性
    `git pull origin master`

---

## 合并commit

1. 同步主仓最新代码（可选但推荐，不涉及远程不需要fetch，涉及远程需要fetch）：`git fetch upstream`
2. 开始交互式 rebase，将本地提交变基到远程更新：**`git rebase -i upstream/develop`**（优先用这个，不急着用HEAD~N）
   
   - 如果目标分支是develop，如果不确定PR的目标分支是什么，可以`git branch -vv`查看
   - 想指定合并最近 `N` 个提交，可以用 `git rebase -i HEAD~3`（3 为提交数量，注意自己commit的个数，**多了会带入别人commit到自己的PR中**）

3. 编辑 rebase 任务列表
   
   - 执行命令后，会打开一个文本编辑器，内容类似：

    ```text
    pick abc1234 第一个 commit 说明
    pick def5678 第二个 commit 说明
    pick ghi9012 第三个 commit 说明（新增的）
    ```

     - 将第二个、第三个 `pick` 改为 `squash`（或简写`s`）
    
    ```text
    pick abc1234 第一个 commit 说明
    squash def5678 第二个 commit 说明
    squash ghi9012 第三个 commit 说明（新增的）
    ```

    `squash`表示将该提交合并到前一个提交中，并合并提交信息

4. 如果有类似 `(develop|REBASE 1/4)` 的提示，需要解决冲突后执行 `git rebase --continue`
5. 编辑合并后的提示信息

    - 删除不需要的说明行
    - 保留或重写一行作为最终提交信息

6. 如果有多个rebase，处理完冲突后需要执行：`git rebase --continue`
7. 确认rebase完成：`git log --oneline`。现在应该只能看到一个合并后的 commit。
8. 强制推送更新PR：`git push --force-with-lease origin feature/my-change`（因为rebase改写了提交历史，必须强制推送。`--force-with-lease`更安全）
9. 如果出错想恢复：`git rebase --abort`

---

## 同步主仓更新到私仓和本地

```bash
# （可选）0. 检查本地 master 分支落后主仓 master 的提交数量
git rev-list --count HEAD..upstream/master
# （可选）0. 查看落后主仓的提交列表
git log --oneline HEAD..upstream/master

# 1. 抓取主仓所有最新提交（不会自动合并）
git fetch upstream
# 2. 确保当前在 master 分支
git checkout master
# 3. 将本地 master 变基到主仓 master，保持提交历史线性 （不变基就用 git merge）
git rebase -i upstream/master
# 4. 将已同步的本地 master 推送到你的私仓
git push origin master --force-with-lease
```

如果第 4 步报错（通常因为私仓 master 与本地历史不一致），使用 **强制推送**：

```bash
git push --force-with-lease origin master
```

> [!NOTE] 说明
> `--force-with-lease` 更安全，可防止覆盖他人新推送的提交。

### 对功能分支的影响

如果本地还有基于旧 master 创建的功能分支（如 `feature/my-change`），需要将其变基到最新 master：

```bash
git checkout feature/my-change
git rebase master
# 若有冲突，按常规方法解决后 git add + git rebase --continue
# 完成后
git push --force-with-lease origin feature/my-change
```

---

## 新建远程分支并切换

`clone` 时只会下载默认分支，不会下载所有分支，其他远程分支需要手动`checkout`拉倒本地。

```bash
# 1. 查看所有分支（本地+远程）
git branch -a
# 2.拉取最新远程仓库内容，减少冲突产生
git getch origin
# 3. 拉取并切换到对应分支，此处已openEuler-24.03-LTS-SP4为例
git checkout -b openEuler-24.03-LTS-SP4 origin/openEuler-24.03-LTS-SP4
    # -b 是新建本地分支，才能正常改代码、提交、推送，不加 -b 会进入分离头指针，不能正常提交开发
    # openEuler-24.03-LTS-SP4：新本地分支的名称
    # origin/openEuler-24.03-LTS-SP4：远程跟踪分支，代表远程仓库 origin 上的
# 4. 如果 checkout 前没有执行 get fetch，可以拉取后执行
git fetch origin
git merge origin/openEuler-24.03-LTS-SP4
# 5. 如果本地已经关联了上游，可以直接用 git pull，等价于 fetch + merge
git pull 
```

---

## 单独回退PR的某个提交中对某个文件的修改

PR中有多个提交记录，每个提交记录中对多个文件进行了修改，如何单独回退某个提交中对某个文件的修改？要在包含多个提交、多个文件的 PR 中，只撤销某一个特定 commit 对某一个特定文件所做的修改，最安全且不破坏提交历史的方法是使用 git restore 或 git checkout。

你可以通过以下两个步骤精准搞定：

1. 第一步：获取你要回退的那个提交的哈希值（Commit ID）

    在 VS Code 终端运行以下命令查看提交历史，找到你想撤销的那次提交的前一次提交的 ID，或者直接找到那次错误的 Commit ID：

    ```bash
    git log --oneline
    ```

    假设你的提交历史如下：
    c333333 (最新提交) - 修改了文件 A, 
    Bb222222 (你想回退的提交) - 修改了文件 B, C（你只想把这里文件 B 的修改退回）
    a111111 (你想回退的提交的前一个状态)

2. 第二步：精准回退单个文件

    - 方法 A：将文件恢复到该提交“之前”的状态（最推荐，逻辑最清晰）如果你想彻底抹去 b222222 对文件 B 的修改，只需把文件 B 恢复到它在 a111111 时的样子：

        ```bash
        git restore --source=<目标版本ID> <文件路径>
        git restore --source=a111111 path/to/fileB
        ```

    - 方法 B：反向撤销该提交对单个文件的修改（适合复杂的中间提交）
    如果你只想把 b222222 这一步里对文件 B 做的改动“倒腾回去”，而不影响其他文件，可以利用 git show 生成反向补丁并应用：bash# 生成该提交对单个文件的反向修改，并直接应用到当前工作区

        ```bash
        git show b222222 -- path/to/fileB | git apply -R
        ```

3. 第三步：提交并推送到 PR

    执行完上述恢复命令后，运行 git status 会发现文件 B 已经变成了修改状态（内容已经退回去了）。
    重新暂存该文件：`bashgit add path/to/fileB`
    提交这个修复：`bashgit commit -m "revert changes to fileB from previous commit"`
    请推送到远程，PR 会自动更新，此时该文件的多余修改就被抹平了：`bashgit push origin <你的分支名>`

## pre-commit

[pre-commit本地运行指南](https://gitcode.com/Ascend/community/blob/master/docs/contributor/pre-commit-guide.md)

```bash
pip install pre-commit                  # 安装pre-commit工具
pre-commit install --install-hooks      # 安装git hook，请在代码仓根目录执行，注释掉.pre-commit-config.yaml 文件中的 gitleaks，相当于SKIP=gitleaks

git add .                               # 将改动的文件放入暂存区，准备对其进行扫描
pre-commit run --all-files --show-diff-on-failure                   # 显示不同
SKIP=gitleaks pre-commit run --all-files --show-diff-on-failure     # SKIP=gitleaks 相当于注释掉.pre-commit-config.yaml 文件中的 gitleaks

pre-commit run clang-format --all-files                             # 单独跑 clang-format

```

跳过认证提交：`git commit -m "修改" --no-verify`
将本次修改合入到上次commit中：`git commit --amend --no-edit`

## 查找中英文之间的空格并删除

- 查找文本框：`([\u4e00-\u9fa5])\s+([a-zA-Z])|([a-zA-Z])\s+([\u4e00-\u9fa5])`
- 替换文本框：`$1$2$3$4`
