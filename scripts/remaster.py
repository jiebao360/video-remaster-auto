#!/usr/bin/env python3
"""
视频自动复刻拆解技能 - 主脚本

功能：
1. 下载抖音视频
2. 智能分镜拆解
3. 截取每个分镜首帧
4. jimeng-ai 生成黑白彩铅风格
5. 生成 Seedance 2.0 提示词

使用示例：
python3 remaster.py --url "https://v.douyin.com/xxxxx/" --output "~/videos/remaster"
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
    
    def process(self, video_url, output_dir=None):
        """完整处理流程"""
        print("🎬 开始视频复刻拆解...\n")
        
        # 步骤 1：下载视频
        print("📥 步骤 1/6: 下载视频")
        self.output_dir = Path(output_dir or self.config["output"]["base_dir"]).expanduser()
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        video_path, self.video_info = download_douyin_video(
            video_url, 
            str(self.output_dir)
        )
        print(f"✅ 视频下载完成：{Path(video_path).name} ({self.video_info.get('duration', 0):.1f}秒)\n")
        
        # 步骤 2：智能分镜
        print("🎞️  步骤 2/6: 智能分镜")
        frames_dir = self.output_dir / "frames"
        shots_dir = self.output_dir / "shots"
        frames_dir.mkdir(exist_ok=True)
        shots_dir.mkdir(exist_ok=True)
        
        self.shot_list = detect_shots(str(video_path), str(frames_dir), str(shots_dir))
        print(f"✅ 检测到 {len(self.shot_list)} 个分镜\n")
        
        # 步骤 3：jimeng-ai 生成彩铅风格
        print("🎨 步骤 3/6: jimeng-ai 生成彩铅风格")
        styled_dir = self.output_dir / "styled"
        styled_dir.mkdir(exist_ok=True)
        
        if not self.config["jimeng"]["api_key"]:
            print("⚠️  未配置 jimeng API Key，跳过风格生成")
            print("💡 请在 config.json 中配置 jimeng.api_key\n")
        else:
            stylize_with_jimeng(
                str(frames_dir),
                str(styled_dir),
                self.config["jimeng"]
            )
            print(f"✅ 已生成 {len(self.shot_list)} 张彩铅风格图片\n")
        
        # 步骤 4：生成 Seedance 提示词
        print("📝 步骤 4/6: 生成 Seedance 提示词")
        prompts_dir = self.output_dir / "prompts"
        prompts_dir.mkdir(exist_ok=True)
        
        prompts = generate_seedance_prompts(
            self.shot_list,
            str(prompts_dir),
            self.video_info
        )
        print(f"✅ 已生成 {len(prompts)} 个分镜提示词\n")
        
        # 步骤 5：生成完整报告
        print("📊 步骤 5/6: 生成完整报告")
        report_path = self.output_dir / "remaster_report.md"
        self.generate_report(report_path, prompts)
        print(f"✅ 报告已保存：{report_path.name}\n")
        
        # 步骤 6：保存分镜列表
        print("💾 步骤 6/6: 保存分镜列表")
        shot_list_path = self.output_dir / "shot_list.json"
        self.save_shot_list(shot_list_path)
        print(f"✅ 分镜列表已保存：{shot_list_path.name}\n")
        
        print("🎉 复刻完成！")
        print(f"📁 输出目录：{self.output_dir}")
        print(f"📄 查看报告：{report_path}")
        
        return str(self.output_dir)
    
    def generate_report(self, report_path, prompts):
        """生成完整报告"""
        video_id = self.video_info.get('id', 'unknown')
        video_title = self.video_info.get('title', '无标题')
        duration = self.video_info.get('duration', 0)
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(f"# 🎬 视频复刻拆解报告\n\n")
            f.write(f"**视频 ID**: {video_id}\n")
            f.write(f"**标题**: {video_title}\n")
            f.write(f"**时长**: {duration:.1f}秒\n")
            f.write(f"**分镜数**: {len(self.shot_list)}\n")
            f.write(f"**生成时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            f.write("## 📋 分镜列表\n\n")
            for i, shot in enumerate(self.shot_list, 1):
                f.write(f"### 分镜 {i}\n")
                f.write(f"- **时间**: {shot['start_time']:.1f}s - {shot['end_time']:.1f}s\n")
                f.write(f"- **时长**: {shot['duration']:.1f}秒\n")
                f.write(f"- **首帧**: `frames/{Path(shot['frame']).name}`\n")
                if Path(shot.get('styled', '')).exists():
                    f.write(f"- **彩铅风格**: `styled/{Path(shot['styled']).name}`\n")
                f.write(f"- **提示词**: `prompts/{Path(shot['prompt']).name}`\n\n")
            
            f.write("## 🎯 使用建议\n\n")
            f.write("1. 参考每个分镜的 Seedance 提示词进行视频生成\n")
            f.write("2. 结合彩铅风格图理解镜头构图\n")
            f.write("3. 注意分镜之间的转场和节奏\n")
    
    def save_shot_list(self, shot_list_path):
        """保存分镜列表 JSON"""
        data = {
            "video_id": self.video_info.get('id', 'unknown'),
            "video_title": self.video_info.get('title', '无标题'),
            "total_duration": self.video_info.get('duration', 0),
            "total_shots": len(self.shot_list),
            "shots": self.shot_list
        }
        
        with open(shot_list_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="视频自动复刻拆解技能")
    parser.add_argument("--url", required=True, help="抖音视频链接")
    parser.add_argument("--output", "-o", help="输出目录")
    parser.add_argument("--config", "-c", help="配置文件路径")
    parser.add_argument("--jimeng-api-key", help="jimeng API Key（可选，覆盖配置文件）")
    
    args = parser.parse_args()
    
    # 创建 remaster 实例
    config_path = Path(args.config).expanduser() if args.config else None
    remaster = VideoRemaster(config_path)
    
    # 覆盖 API Key
    if args.jimeng_api_key:
        remaster.config["jimeng"]["api_key"] = args.jimeng_api_key
        remaster.save_config()
    
    # 执行处理流程
    try:
        remaster.process(args.url, args.output)
    except Exception as e:
        print(f"\n❌ 处理失败：{e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
