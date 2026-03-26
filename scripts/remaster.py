#!/usr/bin/env python3
"""
视频自动复刻拆解技能 - 主脚本

功能：
1. 下载抖音视频
2. 智能分镜拆解
3. 截取每个分镜首帧
4. jimeng-ai 生成黑白彩铅风格
5. 生成 Seedance 2.0 提示词
6. 自动发布到 GitHub

使用示例：
python3 remaster.py --url "https://v.douyin.com/xxxxx/" --output "~/videos/remaster" --publish-github
"""

import os
import sys
import json
import argparse
import shutil
from pathlib import Path
from datetime import datetime

# 添加脚本路径
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

from shot_detect import detect_shots, extract_frames
from jimeng_stylize import stylize_with_jimeng
from prompt_gen import generate_seedance_prompts
from github_publish import publish_to_github
from video_downloader import download_douyin_video


class VideoRemaster:
    """视频复刻拆解主类"""
    
    def __init__(self, config_path=None):
        """初始化"""
        self.config_path = config_path or SCRIPT_DIR.parent / "config.json"
        self.config = self.load_config()
        self.output_dir = None
        self.video_info = None
        self.shot_list = []
        
    def load_config(self):
        """加载配置"""
        if self.config_path.exists():
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            print("⚠️  配置文件不存在，使用默认配置")
            return {
                "jimeng": {
                    "api_key": "",
                    "api_base": "https://api.jimeng.ai/v1",
                    "style": "pencil_sketch",
                    "strength": 0.8
                },
                "github": {
                    "token": "",
                    "username": "",
                    "auto_publish": False
                },
                "ffmpeg": {
                    "path": "/usr/bin/ffmpeg",
                    "detect_threshold": 30,
                    "min_shot_duration": 2
                },
                "output": {
                    "base_dir": "~/videos/remaster",
                    "frame_quality": 95,
                    "save_original": True,
                    "save_shots": True
                }
            }
    
    def save_config(self):
        """保存配置"""
        with open(self.config_path, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=2)
    
    def process(self, video_url, output_dir=None, publish_github=False):
        """完整处理流程"""
        print("🎬 开始视频复刻拆解...\n")
        
        # 步骤 1：下载视频
        print("📥 步骤 1/7: 下载视频")
        self.output_dir = Path(output_dir or self.config["output"]["base_dir"]).expanduser()
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        video_path, self.video_info = download_douyin_video(
            video_url, 
            str(self.output_dir)
        )
        print(f"✅ 视频下载完成：{Path(video_path).name} ({self.video_info.get('duration', 0):.1f}秒)\n")
        
        # 步骤 2：智能分镜
        print("🎞️  步骤 2/7: 智能分镜")
        shots_dir = self.output_dir / "shots"
        shots_dir.mkdir(exist_ok=True)
        
        self.shot_list = detect_shots(
            video_path,
            str(shots_dir),
            threshold=self.config["ffmpeg"]["detect_threshold"],
            min_duration=self.config["ffmpeg"]["min_shot_duration"]
        )
        print(f"✅ 检测到 {len(self.shot_list)} 个分镜\n")
        
        # 保存分镜列表
        shot_list_file = self.output_dir / "shot_list.json"
        with open(shot_list_file, 'w', encoding='utf-8') as f:
            json.dump({
                "video_id": self.video_info.get("video_id", ""),
                "video_title": self.video_info.get("title", ""),
                "total_duration": self.video_info.get("duration", 0),
                "total_shots": len(self.shot_list),
                "shots": self.shot_list
            }, f, ensure_ascii=False, indent=2)
        
        # 步骤 3：截取首帧
        print("📸 步骤 3/7: 截取首帧")
        frames_dir = self.output_dir / "frames"
        frames_dir.mkdir(exist_ok=True)
        
        extract_frames(
            video_path,
            str(frames_dir),
            self.shot_list
        )
        print(f"✅ 已截取 {len(self.shot_list)} 张首帧\n")
        
        # 步骤 4：jimeng-ai 生成彩铅风格
        print("🎨 步骤 4/7: jimeng-ai 生成彩铅风格")
        styled_dir = self.output_dir / "styled"
        styled_dir.mkdir(exist_ok=True)
        
        if self.config["jimeng"]["api_key"]:
            stylize_with_jimeng(
                str(frames_dir),
                str(styled_dir),
                self.shot_list,
                self.config["jimeng"]
            )
            print(f"✅ 已生成 {len(self.shot_list)} 张彩铅风格图片\n")
        else:
            print("⚠️  未配置 jimeng API Key，跳过此步骤\n")
        
        # 步骤 5：生成 Seedance 提示词
        print("📝 步骤 5/7: 生成 Seedance 提示词")
        prompts_dir = self.output_dir / "prompts"
        prompts_dir.mkdir(exist_ok=True)
        
        generate_seedance_prompts(
            self.shot_list,
            str(prompts_dir),
            str(frames_dir),
            str(styled_dir) if styled_dir.exists() else None
        )
        print(f"✅ 已生成 {len(self.shot_list)} 个分镜提示词\n")
        
        # 步骤 6：生成完整报告
        print("📊 步骤 6/7: 生成完整报告")
        report_path = self.output_dir / "remaster_report.md"
        self.generate_report(str(report_path))
        print(f"✅ 报告已保存：remaster_report.md\n")
        
        # 步骤 7：GitHub 发布
        if publish_github or self.config["github"]["auto_publish"]:
            print("🚀 步骤 7/7: 发布到 GitHub")
            if self.config["github"]["token"]:
                repo_url = publish_to_github(
                    str(self.output_dir),
                    self.video_info.get("video_id", ""),
                    self.config["github"]
                )
                print(f"✅ 仓库已创建：{repo_url}\n")
            else:
                print("⚠️  未配置 GitHub Token，跳过此步骤\n")
        
        print("🎉 复刻完成！")
        print(f"\n📁 输出目录：{self.output_dir}")
        
        return str(self.output_dir)
    
    def generate_report(self, report_path):
        """生成完整报告"""
        video_id = self.video_info.get("video_id", "")
        title = self.video_info.get("title", "")
        duration = self.video_info.get("duration", 0)
        
        report = f"""# 🎬 视频复刻拆解报告

**视频 ID**: {video_id}  
**标题**: {title}  
**时长**: {duration:.1f}秒  
**分镜数**: {len(self.shot_list)}  
**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

---

## 📊 分镜列表

| 分镜 | 时间 | 时长 | 首帧 | 彩铅图 | 提示词 |
|------|------|------|------|--------|--------|
"""
        
        for i, shot in enumerate(self.shot_list, 1):
            report += f"| 分镜{i:03d} | {shot['start_time']:.1f}-{shot['end_time']:.1f}秒 | {shot['duration']:.1f}秒 | [查看](frames/frame_{i:03d}.jpg) | [查看](styled/styled_{i:03d}.jpg) | [查看](prompts/prompt_{i:03d}.json) |\n"
        
        report += f"""
---

## 🎬 完整口播文案

```
{self.video_info.get('transcript', '待提取')}
```

---

## 📋 执行建议

### 拍摄设备
- 手机（iPhone 12+ 或同级安卓）
- 三脚架
- 领夹麦
- 环形灯

### 拍摄时间
- 最佳：上午 9-11 点（自然光好）
- 备选：晚上 7-9 点（灯光稳定）

### 口播语速
- 节奏：稍快，保持活力感
- 停顿：关键点停顿 0.5 秒
- 重音：数字和关键词加重

### BGM 推荐
- 类型：科技感/励志类
- 音量：低于人声 30%
- 推荐：抖音搜索"科技 vlog"

---

**生成工具**: video-remaster-auto v1.0  
**创建人**: 虾导 🦐
"""
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(report)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="视频自动复刻拆解技能",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 基础用法
  python3 remaster.py --url "https://v.douyin.com/xxxxx/" --output "~/videos/remaster"
  
  # 完整用法（包含 GitHub 发布）
  python3 remaster.py --url "https://v.douyin.com/xxxxx/" --output "~/videos/remaster" --publish-github
  
  # 使用配置文件
  python3 remaster.py --url "https://v.douyin.com/xxxxx/" --config config.json
        """
    )
    
    parser.add_argument("--url", "-u", required=True, help="抖音视频链接")
    parser.add_argument("--output", "-o", default=None, help="输出目录")
    parser.add_argument("--config", "-c", default=None, help="配置文件路径")
    parser.add_argument("--publish-github", action="store_true", help="发布到 GitHub")
    parser.add_argument("--quiet", "-q", action="store_true", help="安静模式")
    
    args = parser.parse_args()
    
    try:
        remaster = VideoRemaster(
            config_path=Path(args.config).expanduser() if args.config else None
        )
        
        output_dir = remaster.process(
            args.url,
            args.output,
            args.publish_github
        )
        
        if not args.quiet:
            print(f"\n✅ 所有文件已保存到：{output_dir}")
            
    except Exception as e:
        print(f"\n❌ 错误：{e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
