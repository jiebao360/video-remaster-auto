---
name: video-remaster-auto
description: 视频自动复刻拆解技能 - 下载视频、拆解分镜、截图首帧、jimeng-ai 生成彩铅风格、生成 Seedance 提示词、自动发布 GitHub
---

# 🎬 视频自动复刻拆解技能

## 概述

一键式视频复刻拆解自动化技能。从抖音视频链接开始，自动完成下载、分镜拆解、首帧截图、jimeng-ai 图生图（黑白彩铅风格）、Seedance 提示词生成，最后自动发布到 GitHub。

### 🎯 核心价值

- **全自动流程**: 一个命令完成所有步骤
- **智能分镜**: 自动识别视频镜头切换点
- **彩铅风格**: jimeng-ai 图生图生成黑白彩铅风格
- **提示词生成**: 自动生成 Seedance 2.0 格式提示词
- **GitHub 发布**: 自动创建仓库并发布完整复刻方案

---

## 核心能力

### 1️⃣ 视频下载
- 支持抖音/快手/视频号链接
- 自动解析无水印下载链接
- 支持多种格式（mp4/mov）

### 2️⃣ 智能分镜
- FFmpeg 自动检测镜头切换
- 生成时间轴标记
- 输出分镜列表

### 3️⃣ 首帧截图
- 每个分镜自动截取首帧
- 高清 JPG 格式（质量 95%）
- 自动命名和归档

### 4️⃣ jimeng-ai 图生图
- 黑白彩铅风格转换
- 保持原图构图
- 批量处理支持

### 5️⃣ Seedance 提示词
- 自动生成 Seedance 2.0 格式
- 包含完整镜头信息
- 支持中文/英文

### 6️⃣ GitHub 发布
- 自动创建仓库
- 上传所有文件（视频/截图/提示词）
- 生成 README 文档

---

## 使用方式

### 快速开始

```bash
# 基础用法
python3 ~/.openclaw/skills/video-remaster-auto/scripts/remaster.py \
  --url "https://v.douyin.com/xxxxx/" \
  --output "~/videos/remaster"

# 完整用法（包含 GitHub 发布）
python3 ~/.openclaw/skills/video-remaster-auto/scripts/remaster.py \
  --url "https://v.douyin.com/xxxxx/" \
  --output "~/videos/remaster" \
  --jimeng-api-key "your_key" \
  --github-token "your_token" \
  --publish-github
```

### 交互式用法

```
帮我复刻这个视频
https://v.douyin.com/xxxxx/
```

---

## 完整工作流

```
用户提供视频链接
    ↓
【1】解析并下载视频
    ├─ 识别平台（抖音/快手/视频号）
    ├─ 获取无水印链接
    └─ 下载到本地
    ↓
【2】智能分镜拆解
    ├─ FFmpeg 检测镜头切换
    ├─ 生成时间轴标记
    └─ 输出分镜列表（JSON）
    ↓
【3】截取每个分镜首帧
    ├─ 遍历分镜列表
    ├─ 截取首帧（JPG 95% 质量）
    └─ 保存到 frames/ 目录
    ↓
【4】jimeng-ai 图生图
    ├─ 读取每张首帧
    ├─ 调用 jimeng-ai API
    ├─ 生成黑白彩铅风格
    └─ 保存到 styled/ 目录
    ↓
【5】生成 Seedance 提示词
    ├─ 分析每个分镜内容
    ├─ 生成 Seedance 2.0 提示词
    ├─ 输出 JSON + Markdown
    └─ 保存到 prompts/ 目录
    ↓
【6】生成完整报告
    ├─ 视频信息
    ├─ 分镜列表
    ├─ 所有提示词
    └─ 执行建议
    ↓
【7】GitHub 自动发布
    ├─ 创建仓库
    ├─ 上传所有文件
    ├─ 生成 README
    └─ 返回仓库链接
```

---

## 输出结构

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

## 配置要求

### 必需配置

创建 `~/.openclaw/skills/video-remaster-auto/config.json`:

```json
{
  "jimeng": {
    "api_key": "your_jimeng_api_key",
    "api_base": "https://api.jimeng.ai/v1",
    "style": "pencil_sketch",
    "strength": 0.8
  },
  
  "github": {
    "token": "your_github_token",
    "username": "your_github_username",
    "auto_publish": true
  },
  
  "ffmpeg": {
    "path": "/usr/bin/ffmpeg",
    "detect_threshold": 30,
    "min_shot_duration": 2
  },
  
  "output": {
    "base_dir": "~/videos/remaster",
    "frame_quality": 95,
    "save_original": true,
    "save_shots": true
  }
}
```

### 获取 API Key

**jimeng-ai**:
1. 访问 https://jimeng.volcengine.com/
2. 注册/登录账号
3. 进入控制台获取 API Key

**GitHub Token**:
1. 访问 https://github.com/settings/tokens
2. 创建 Personal Access Token
3. 勾选 repo 权限

---

## 使用示例

### 示例 1：基础复刻

**输入**:
```
帮我复刻这个视频
https://v.douyin.com/sJj3rk44H5k/
```

**输出**:
```
🎬 开始视频复刻拆解...

📥 步骤 1/7: 下载视频
✅ 视频下载完成：7603635788504485146.mp4 (2.2MB, 21 秒)

🎞️ 步骤 2/7: 智能分镜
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

---

### 示例 2：批量复刻

**输入**:
```
批量复刻这些视频
https://v.douyin.com/video1/
https://v.douyin.com/video2/
https://v.douyin.com/video3/
```

**输出**:
```
🎬 开始批量视频复刻（3 个视频）...

视频 1/3: https://v.douyin.com/video1/
✅ 完成

视频 2/3: https://v.douyin.com/video2/
✅ 完成

视频 3/3: https://v.douyin.com/video3/
✅ 完成

🎉 批量复刻完成！共处理 3 个视频，生成 15 个分镜
```

---

## 输出格式规范

### 分镜列表 JSON

```json
{
  "video_id": "7603635788504485146",
  "video_title": "视频标题",
  "total_duration": 21.34,
  "total_shots": 5,
  "shots": [
    {
      "shot_id": "shot_001",
      "start_time": 0.0,
      "end_time": 5.0,
      "duration": 5.0,
      "frame_file": "frames/frame_001.jpg",
      "styled_file": "styled/styled_001.jpg",
      "prompt_file": "prompts/prompt_001.json",
      "description": "人物中景，面对镜头说话"
    }
  ]
}
```

### Seedance 提示词 JSON

```json
{
  "shot_id": "shot_001",
  "duration": 5,
  "ratio": "9:16",
  
  "subject": {
    "type": "person",
    "age": "25-35",
    "description": "科技博主，穿着休闲 T 恤"
  },
  
  "action": {
    "main": "面对镜头说话，手势指向电脑屏幕",
    "details": ["0-2 秒：右手指向屏幕", "2-5 秒：双手摊开"]
  },
  
  "lighting": {
    "type": "室内柔光",
    "color": "冷色调"
  },
  
  "camera": {
    "shot_type": "中景",
    "angle": "平视"
  },
  
  "text_overlay": {
    "content": "刚装好 AI 工具",
    "style": "白色大字"
  },
  
  "output": {
    "resolution": "4K",
    "fps": 24
  }
}
```

---

## 故障排查

### 问题 1：视频下载失败

**可能原因**:
- 链接格式不正确
- 视频已删除
- API 额度不足

**解决方案**:
```bash
# 检查链接格式
# 正确格式：https://v.douyin.com/xxxxx/ 或 https://www.douyin.com/video/xxxxx

# 检查 API 额度
cat ~/.openclaw/skills/video-remaster-auto/config.json | grep tikhub
```

### 问题 2：分镜检测不准确

**解决方案**:
```bash
# 调整检测阈值
ffmpeg -i video.mp4 -filter_complex "select='gt(scene,0.3)'" -vsync vfr frames/frame_%03d.jpg

# 在 config.json 中调整：
"ffmpeg": {
  "detect_threshold": 30  # 调整为 20-40
}
```

### 问题 3：jimeng-ai 生成失败

**解决方案**:
```bash
# 检查 API Key
echo $JIMENG_API_KEY

# 检查图片格式
file frames/frame_001.jpg

# 重试生成
python3 scripts/jimeng_stylize.py --input frames/frame_001.jpg --retry
```

---

## 性能指标

| 操作 | 耗时 | 备注 |
|------|------|------|
| 视频下载 | 10-30 秒 | 依赖网络和文件大小 |
| 分镜检测 | < 5 秒 | 本地处理 |
| 首帧截图 | < 10 秒 | 本地处理 |
| jimeng-ai 生成 | 30-60 秒/张 | API 调用 |
| 提示词生成 | < 5 秒 | 本地处理 |
| GitHub 发布 | 30-60 秒 | 依赖网络 |
| **单视频完整流程** | **5-10 分钟** | 端到端 |

---

## 注意事项

### ⚠️ 版权合规
- 复刻仅用于学习参考
- 请勿直接抄袭原视频内容
- 商业用途请确保不侵权

### ⚠️ API 限制
- **jimeng-ai**: 每日免费额度有限
- **GitHub**: 注意 API 调用频率
- **抖音解析**: 避免短时间大量请求

### ⚠️ 隐私保护
- 分析结果仅用于个人学习
- 不要公开分享原视频
- 尊重原作者知识产权

---

## 相关文件

| 文件 | 路径 |
|------|------|
| 主配置 | `~/.openclaw/skills/video-remaster-auto/config.json` |
| 技能定义 | `~/.openclaw/skills/video-remaster-auto/SKILL.md` |
| 主脚本 | `~/.openclaw/skills/video-remaster-auto/scripts/remaster.py` |
| 分镜脚本 | `~/.openclaw/skills/video-remaster-auto/scripts/shot_detect.py` |
| jimeng 脚本 | `~/.openclaw/skills/video-remaster-auto/scripts/jimeng_stylize.py` |
| 提示词脚本 | `~/.openclaw/skills/video-remaster-auto/scripts/prompt_gen.py` |
| GitHub 脚本 | `~/.openclaw/skills/video-remaster-auto/scripts/github_publish.py` |

---

## 版本历史

| 版本 | 日期 | 更新内容 |
|------|------|----------|
| v1.0 | 2026-03-26 | 初始版本，整合视频下载、分镜拆解、截图、jimeng-ai、Seedance 提示词、GitHub 发布 |

---

**创建**: 2026-03-26  
**维护**: 虾导 🦐  
**基于**: FFmpeg + jimeng-ai + Seedance Director + GitHub API
