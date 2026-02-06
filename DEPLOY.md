# 部署指南

本项目是一个基于 Streamlit 的 Python Web 应用。我已经为您准备了 `Dockerfile`，这意味着您可以将其部署到任何支持 Docker 的云平台，或者直接使用 Streamlit Community Cloud。

## 方式一：使用 Streamlit Community Cloud（推荐，最简单）

Streamlit 官方提供的免费托管服务，直接连接 GitHub 仓库即可。

1. **将代码推送到 GitHub**：
   - 初始化 Git 仓库并提交代码。
   - 在 GitHub 上创建一个新仓库并推送。
   
2. **部署**：
   - 访问 [share.streamlit.io](https://share.streamlit.io/)。
   - 点击 "New app"。
   - 选择您的 GitHub 仓库、分支，并填写主文件路径为 `app.py`。
   - 点击 "Deploy"。

## 方式二：使用 Docker 部署（Render / Fly.io / 自有服务器）

本项目已包含 `Dockerfile`，可直接构建镜像。

### 本地运行 Docker
```bash
docker build -t bidding-assistant .
docker run -p 8501:8501 bidding-assistant
```

### 部署到 Render (免费层可用)
1. 将代码推送到 GitHub。
2. 注册/登录 [Render](https://render.com/)。
3. 新建 "Web Service"。
4. 连接您的 GitHub 仓库。
5. Runtime 选择 **Docker**。
6. 点击 "Create Web Service"。

## 方式三：部署到其他云服务器
如果您有自己的服务器（如阿里云、腾讯云），只需安装 Docker 并运行上述“本地运行 Docker”中的命令即可。
