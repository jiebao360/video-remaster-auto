# 🚀 video-remaster-auto 发布指南

**版本**: v1.0.0  
**创建时间**: 2026-03-27  
**状态**: ✅ 已本地提交，待推送 GitHub

---

## 📦 Skill 文件结构

```
~/.openclaw/skills/video-remaster-auto/
├── SKILL.md                      # 技能说明文档
├── config.example.json           # 配置示例
├── requirements.txt              # Python 依赖
├── scripts/
│   ├── remaster.py              # 主脚本
│   ├── video_downloader.py      # 视频下载
│   ├── shot_detect.py           # 分镜检测
│   ├── jimeng_stylize.py        # jimeng-ai 风格转换
│   ├── prompt_gen.py            # Seedance 提示词生成
│   └── github_publish.py        # GitHub 发布
└── docs/                        # 文档目录
```

---

## 🔧 配置步骤

### 步骤 1：复制配置文件

```bash
cd ~/.openclaw/skills/video-remaster-auto
cp config.example.json config.json
```

### 步骤 2：编辑配置

```bash
nano config.json
```

**必需配置**:

```json
{
  "jimeng": {
    "api_key": "你的_jimeng_API_Key"
  },
  "github": {
    "token": "你的_GitHub_Token",
    "username": "你的_GitHub_用户名",
    "auto_publish": true
  }
}
```

### 步骤 3：获取 API Key

**jimeng-ai**:
1. 访问 https://jimeng.volcengine.com/
2. 注册/登录
3. 控制台 → API 管理 → 创建 Key

**GitHub Token**:
1. 访问 https://github.com/settings/tokens
2. Create new token
3. 勾选 `repo` 权限
4. 生成并复制 Token

---

## 📥 安装依赖

```bash
cd ~/.openclaw/skills/video-remaster-auto
pip3 install -r requirements.txt --break-system-packages
```

---

## 🎬 使用方式

### 方式 1：命令行

```bash
python3 scripts/remaster.py \
  --url "https://v.douyin.com/xxxxx/" \
  --output "~/videos/remaster" \
  --publish-github
```

### 方式 2：对话触发

```
帮我复刻这个视频
https://v.douyin.com/xxxxx/
```

### 方式 3：批量处理

```bash
python3 scripts/remaster.py \
  --url "https://v.douyin.com/video1/" \
  --url "https://v.douyin.com/video2/" \
  --publish-github
```

---

## 📊 完整工作流

```
用户提供视频链接
    ↓
【1】下载视频 (10-30 秒)
    ↓
【2】智能分镜检测 (< 5 秒)
    ↓
【3】截取首帧 (< 10 秒)
    ↓
【4】jimeng-ai 生成彩铅风格 (30-60 秒/张)
    ↓
【5】生成 Seedance 提示词 (< 5 秒)
    ↓
【6】生成完整报告 (< 5 秒)
    ↓
【7】GitHub 自动发布 (30-60 秒)
    ↓
返回仓库链接
```

**总耗时**: 5-10 分钟/视频

---

## 📁 输出结构

```
~/videos/remaster/视频 ID/
├── original.mp4                    # 原视频
├── shots/                          # 分镜视频
│   ├── shot_001.mp4
│   ├── shot_002.mp4
│   └── ...
├── frames/                         # 首帧截图
│   ├── frame_001.jpg
│   ├── frame_002.jpg
│   └── ...
├── styled/                         # 彩铅风格图片
│   ├── styled_001.jpg
│   ├── styled_002.jpg
│   └── ...
├── prompts/                        # Seedance 提示词
│   ├── prompt_001.json
│   ├── prompt_002.json
│   └── ...
├── remaster_report.md              # 完整报告
├── shot_list.json                  # 分镜列表
└── README.md                       # GitHub README
```

---

## 🚀 发布到 GitHub

### 自动发布（推荐）

在配置文件中设置：
```json
{
  "github": {
    "token": "ghp_xxx",
    "username": "your-username",
    "auto_publish": true
  }
}
```

运行命令时添加 `--publish-github` 参数：
```bash
python3 scripts/remaster.py \
  --url "https://v.douyin.com/xxxxx/" \
  --publish-github
```

### 手动发布

```bash
cd ~/.openclaw/skills/video-remaster-auto

# 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/video-remaster-auto.git

# 推送
git push -u origin main
```

---

## 📝 示例输出

### 命令行输出

```
🎬 开始视频复刻拆解...

📥 步骤 1/7: 下载视频
✅ 视频下载完成：7603635788504485146.mp4 (2.2MB, 21 秒)

🎞️  步骤 2/7: 智能分镜
✅ 检测到 5 个分镜
   - 分镜 1: 0-5 秒
   - 分镜 2: 5-10 秒
   - 分镜 3: 10-15 秒
   - 分镜 4: 15-19 秒
   - 分镜 5: 19-21 秒

📸 步骤 3/7: 截取首帧
✅ 已截取 5 张首帧

🎨 步骤 4/7: jimeng-ai 生成彩铅风格
✅ 已生成 5 张彩铅风格图片

📝 步骤 5/7: 生成 Seedance 提示词
✅ 已生成 5 个分镜提示词

📊 步骤 6/7: 生成完整报告
✅ 报告已保存：remaster_report.md

🚀 步骤 7/7: 发布到 GitHub
✅ 仓库已创建：https://github.com/your-username/remaster-7603635788504485146

🎉 复刻完成！
```

### GitHub 仓库内容

```
remaster-7603635788504485146/
├── README.md
├── original.mp4
├── shots/
├── frames/
├── styled/
├── prompts/
├── remaster_report.md
└── shot_list.json
```

---

## ⚠️ 注意事项

### API 限制
- **jimeng-ai**: 每日免费额度有限
- **GitHub**: 注意 API 调用频率

### 版权合规
- 复刻仅用于学习参考
- 请勿直接抄袭原视频
- 商业用途请确保不侵权

### 隐私保护
- 分析结果仅用于个人学习
- 不要公开分享原视频
- 尊重原作者知识产权

---

## 🐛 故障排查

### 问题 1：视频下载失败

```bash
# 检查链接格式
# 正确：https://v.douyin.com/xxxxx/

# 检查依赖
pip3 list | grep requests
```

### 问题 2：jimeng-ai 生成失败

```bash
# 检查 API Key
cat config.json | grep api_key

# 检查图片格式
file frames/frame_001.jpg
```

### 问题 3：GitHub 推送失败

```bash
# 检查 Token 权限
# 确保有 repo 权限

# 检查用户名
cat config.json | grep username
```

---

## 📚 相关文档

| 文档 | 说明 |
|------|------|
| SKILL.md | 技能完整说明 |
| config.example.json | 配置示例 |
| requirements.txt | Python 依赖 |

---

## 🎯 下一步

1. **配置 API Key** - 获取 jimeng 和 GitHub 的 Key
2. **安装依赖** - `pip3 install -r requirements.txt`
3. **测试运行** - 用一个视频测试完整流程
4. **推送到 GitHub** - 发布 Skill 仓库

---

**创建人**: 虾导 🦐  
**创建时间**: 2026-03-27 01:52  
**版本**: v1.0.0
