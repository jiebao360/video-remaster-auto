#!/usr/bin/env python3
"""
自动发布到 GitHub
"""

import subprocess
import json
from pathlib import Path
from datetime import datetime


def publish_to_github(output_dir, video_id, config):
    """发布到 GitHub"""
    output_dir = Path(output_dir)
    token = config.get("token", "")
    username = config.get("username", "")
    
    if not token:
        raise ValueError("未配置 GitHub Token")
    
    repo_name = f"remaster-{video_id}"
    repo_dir = output_dir.parent / repo_name
    
    # 复制文件到仓库目录
    if repo_dir.exists():
        import shutil
        shutil.rmtree(repo_dir)
    
    import shutil
    shutil.copytree(output_dir, repo_dir)
    
    # 生成 README
    generate_readme(repo_dir, video_id)
    
    # Git 操作
    subprocess.run(['git', 'init'], cwd=repo_dir, capture_output=True)
    subprocess.run(['git', 'add', '-A'], cwd=repo_dir, capture_output=True)
    subprocess.run(['git', 'commit', '-m', f'feat: 视频复刻 {video_id}'], cwd=repo_dir, capture_output=True)
    
    # 设置远程仓库
    remote_url = f"https://{token}@github.com/{username}/{repo_name}.git"
    subprocess.run(['git', 'remote', 'add', 'origin', remote_url], cwd=repo_dir, capture_output=True)
    
    # 推送
    result = subprocess.run(['git', 'push', '-u', 'origin', 'main'], cwd=repo_dir, capture_output=True, text=True)
    
    if result.returncode != 0:
        # 可能仓库已存在，尝试 force push
        subprocess.run(['git', 'push', '-u', 'origin', 'main', '-f'], cwd=repo_dir, capture_output=True)
    
    repo_url = f"https://github.com/{username}/{repo_name}"
    return repo_url


def generate_readme(repo_dir, video_id):
    """生成 README.md"""
    readme_content = f"""# 🎬 视频复刻拆解 - {video_id}

**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**工具**: video-remaster-auto v1.0

---

## 📊 视频信息

| 属性 | 值 |
|------|-----|
| **视频 ID** | {video_id} |
| **分镜数** | 待统计 |
| **生成工具** | video-remaster-auto |

---

## 📁 文件结构

```
{repo_dir.name}/
├── original.mp4          # 原视频
├── shots/                # 分镜视频
├── frames/               # 首帧截图
├── styled/               # 彩铅风格图片
├── prompts/              # Seedance 提示词
├── remaster_report.md    # 完整报告
└── shot_list.json        # 分镜列表
```

---

## 🎬 分镜列表

| 分镜 | 时间 | 时长 | 首帧 | 彩铅图 | 提示词 |
|------|------|------|------|--------|--------|
| 分镜 001 | 0-5 秒 | 5 秒 | [查看](frames/frame_001.jpg) | [查看](styled/styled_001.jpg) | [查看](prompts/prompt_001.json) |

---

## 🛠️ 使用工具

**video-remaster-auto** - 视频自动复刻拆解技能

功能：
- ✅ 视频下载
- ✅ 智能分镜
- ✅ 首帧截图
- ✅ jimeng-ai 彩铅风格
- ✅ Seedance 提示词生成
- ✅ GitHub 自动发布

---

## 📝 使用说明

```bash
# 安装依赖
pip install -r requirements.txt

# 使用技能
python3 ~/.openclaw/skills/video-remaster-auto/scripts/remaster.py \\
  --url "视频链接" \\
  --output "~/videos/remaster" \\
  --publish-github
```

---

## 📄 许可证

MIT License

---

**创建人**: 虾导 🦐  
**创建时间**: {datetime.now().strftime('%Y-%m-%d')}
"""
    
    readme_file = repo_dir / "README.md"
    with open(readme_file, 'w', encoding='utf-8') as f:
        f.write(readme_content)
