#!/usr/bin/env python3
"""
抖音视频下载器
"""

import re
import json
import requests
from pathlib import Path

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15'
}


def download_douyin_video(url, output_dir):
    """下载抖音视频"""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 提取视频 ID
    video_id_match = re.search(r'video/(\d+)', url)
    if not video_id_match:
        video_id_match = re.search(r'modal_id=(\d+)', url)
    
    if not video_id_match:
        raise ValueError("无法从链接中提取视频 ID")
    
    video_id = video_id_match.group(1)
    
    # 这里简化处理，实际应该调用解析 API
    # 使用已有的下载脚本
    import subprocess
    result = subprocess.run([
        'python3',
        str(Path(__file__).parent.parent.parent / 'douyin-mcp-server' / 'douyin-video' / 'scripts' / 'douyin_downloader.py'),
        '--link', url,
        '--action', 'download',
        '--output', str(output_dir)
    ], capture_output=True, text=True)
    
    if result.returncode != 0:
        raise Exception(f"下载失败：{result.stderr}")
    
    # 找到下载的文件
    video_files = list(output_dir.glob(f"{video_id}*.mp4"))
    if not video_files:
        video_files = list(output_dir.glob("*.mp4"))
    
    if not video_files:
        raise Exception("未找到下载的视频文件")
    
    video_path = video_files[0]
    
    # 获取视频信息（简化）
    video_info = {
        "video_id": video_id,
        "title": video_path.stem,
        "duration": 0  # 需要 ffprobe 获取
    }
    
    return str(video_path), video_info
