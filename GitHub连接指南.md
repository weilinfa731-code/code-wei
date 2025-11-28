# GitHub 连接指南

## 📝 准备工作

### 1. 确保已安装 Git
检查 Git 是否已安装:
```bash
git --version
```

如果没有安装，从 https://git-scm.com/downloads 下载安装。

### 2. 配置 Git 用户信息（首次使用）
```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱@example.com"
```

## 🌐 连接到 GitHub 的步骤

### 方法1: 创建新的 GitHub 仓库（推荐）

#### 步骤1: 在 GitHub 上创建新仓库

1. 登录 GitHub (https://github.com)
2. 点击右上角 "+" → "New repository"
3. 填写仓库信息:
   - **Repository name**: `electronic-engineering-toolkit` (或其他名称)
   - **Description**: "电子工程辅助工具 - 桌面版"
   - **Visibility**: 选择 Public 或 Private
   - ⚠️ **不要勾选** "Add a README file"
   - ⚠️ **不要勾选** "Add .gitignore"
   - ⚠️ **不要勾选** "Choose a license"
4. 点击 "Create repository"

#### 步骤2: 连接本地仓库到 GitHub

复制 GitHub 显示的仓库 URL，然后执行:

```bash
cd e:\EDC

# 添加远程仓库（将 YOUR_USERNAME 替换为你的 GitHub 用户名）
git remote add origin https://github.com/YOUR_USERNAME/electronic-engineering-toolkit.git

# 推送代码到 GitHub
git branch -M main
git push -u origin main
```

### 方法2: 使用 SSH 连接（更安全）

#### 步骤1: 生成 SSH 密钥（如果还没有）

```bash
# 生成新的 SSH 密钥
ssh-keygen -t ed25519 -C "你的邮箱@example.com"

# 按回车使用默认位置
# 可以设置密码或直接回车（不设密码）
```

#### 步骤2: 添加 SSH 公钥到 GitHub

1. 复制公钥内容:
   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```
   或在 Windows 上:
   ```bash
   type %USERPROFILE%\.ssh\id_ed25519.pub
   ```

2. 在 GitHub 上:
   - 进入 Settings → SSH and GPG keys
   - 点击 "New SSH key"
   - 粘贴公钥内容
   - 点击 "Add SSH key"

#### 步骤3: 使用 SSH URL 连接

```bash
cd e:\EDC

# 使用 SSH URL 添加远程仓库
git remote add origin git@github.com:YOUR_USERNAME/electronic-engineering-toolkit.git

# 推送代码
git branch -M main
git push -u origin main
```

## 📤 后续更新代码

### 提交并推送新更改

```bash
cd e:\EDC

# 查看修改的文件
git status

# 添加所有修改的文件
git add .

# 提交修改（附带说明信息）
git commit -m "描述你的修改内容"

# 推送到 GitHub
git push
```

### 常用命令

```bash
# 查看当前状态
git status

# 查看提交历史
git log --oneline

# 查看远程仓库信息
git remote -v

# 拉取远程更新
git pull

# 查看修改内容
git diff
```

## 🔧 常见问题

### Q1: 推送时提示需要身份验证?

**解决方法**:
- 使用 GitHub Personal Access Token (PAT)
- 或配置 SSH 密钥（推荐）

创建 Personal Access Token:
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token
3. 选择 `repo` 权限
4. 复制生成的 token
5. 推送时输入 token 作为密码

### Q2: 提示 "fatal: remote origin already exists"?

**解决方法**:
```bash
# 删除现有的 origin
git remote remove origin

# 重新添加
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
```

### Q3: 推送被拒绝?

**解决方法**:
```bash
# 先拉取远程更改
git pull origin main --allow-unrelated-histories

# 然后再推送
git push -u origin main
```

## 📋 当前项目状态

✅ Git 仓库已初始化
✅ .gitignore 文件已创建
✅ 初始代码已提交到本地仓库

**待完成**:
- [ ] 在 GitHub 上创建远程仓库
- [ ] 连接本地仓库到 GitHub
- [ ] 推送代码到 GitHub

## 🎯 推荐的仓库设置

### README.md 建议内容
当前 README.md 已包含:
- 项目简介
- 功能列表
- 运行方法
- 打包说明

### 建议添加的内容
可以考虑添加:
- 截图展示
- 在线演示链接
- 贡献指南
- License 文件

### 推荐的 License
对于开源项目，可以选择:
- MIT License (最宽松)
- Apache 2.0
- GPL v3.0

## 🚀 快速开始

```bash
# 1. 在 GitHub 创建新仓库（不要添加任何文件）

# 2. 执行以下命令（替换 YOUR_USERNAME 和 REPO_NAME）
cd e:\EDC
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
git branch -M main
git push -u origin main

# 3. 刷新 GitHub 页面，查看你的代码！
```

## 📞 需要帮助?

如果遇到问题:
1. 检查 Git 是否正确安装: `git --version`
2. 检查网络连接
3. 确认 GitHub 用户名和仓库名正确
4. 查看详细错误信息并搜索解决方案

---
*创建时间: 2025-11-28*
