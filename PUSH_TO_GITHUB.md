# GitHub 推送指南 / GitHub Push Guide

## 前置条件 / Prerequisites

需要 GitHub CLI (`gh`) 已安装并认证。

## 步骤 / Steps

### 1. 检查 gh 认证状态

```bash
gh auth status
```

如果未认证，执行:

```bash
gh auth login
```

按照提示选择:
- GitHub.com
- HTTPS
- Login with a web browser
- 复制代码并在浏览器中完成认证

### 2. 创建 GitHub 仓库

```bash
cd /root/.openclaw/workspace/skills/market-predictor

# 创建仓库 (替换为你的 GitHub 用户名)
gh repo create GIS-blackCaat/market-predictor --public --source=. --remote=origin --push
```

或者手动创建:
1. 访问 https://github.com/new
2. 仓库名：market-predictor
3. 描述：Market Predictor - Time-series analysis and prediction skill for market analysis
4. 选择 Public
5. 点击 Create repository

### 3. 推送代码

```bash
cd /root/.openclaw/workspace/skills/market-predictor

# 初始化 git (如果还没有)
git init

# 添加所有文件
git add .

# 首次提交
git commit -m "Initial commit: Market Predictor skill v1.0.0"

# 添加远程仓库
git remote add origin https://github.com/GIS-blackCaat/market-predictor.git

# 推送到 GitHub
git push -u origin main
```

### 4. 验证推送

访问 https://github.com/GIS-blackCaat/market-predictor 确认文件已上传。

---

## 快速命令 / Quick Commands

```bash
# 一键推送 (如果 gh 已认证)
cd /root/.openclaw/workspace/skills/market-predictor && \
git init && \
git add . && \
git commit -m "Initial commit: Market Predictor v1.0.0" && \
gh repo create GIS-blackCaat/market-predictor --public --source=. --remote=origin --push
```

---

## 后续更新 / Future Updates

```bash
cd /root/.openclaw/workspace/skills/market-predictor
git add .
git commit -m "Update: [描述更新内容]"
git push
```

---

## 注意事项 / Notes

1. **数据文件不推送**: `.gitignore` 已配置，`data/` 目录下的文件不会被推送
2. **配置文件**: `config/settings.json` 会被推送，敏感信息请单独管理
3. **版本管理**: 每次重要更新后记得提交和推送

---

## 仓库结构预览 / Repository Structure Preview

```
market-predictor/
├── SKILL.md              # Skill 文档
├── README.md             # 使用说明
├── LICENSE               # MIT License
├── .gitignore            # Git 忽略配置
├── PUSH_TO_GITHUB.md     # 本文件
├── scripts/
│   └── analyze.sh        # 分析脚本
├── data/                 # (不推送)
│   ├── daily/
│   ├── predictions/
│   └── summaries/
├── config/
│   └── settings.json     # 配置文件
└── examples/
    └── 2026-03-09-sample.md  # 示例数据
```

---

**Created**: 2026-03-09  
**Author**: 黑猫 🐈‍⬛
