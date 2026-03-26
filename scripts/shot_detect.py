#!/usr/bin/env python3
"""
智能分镜检测与首帧截取
"""

import subprocess
import json
from pathlib import Path


def detect_shots(video_path, output_dir, threshold=30, min_duration=2):
    """检测镜头切换"""
    output_dir = Path(output_dir)
    
    # 使用 FFmpeg 检测场景切换
    cmd = [
        'ffmpeg',
        '-i', video_path,
        '-filter_complex', f'select=gt(scene,{threshold/100}),showinfo',
        '-f', 'null',
        '-'
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    # 解析时间戳（简化处理）
    shots = []
    current_time = 0.0
    
    # 这里简化，实际应该解析 showinfo 输出
    # 暂时按固定间隔分割
    import subprocess
    duration_result = subprocess.run([
        'ffprobe', '-v', 'error',
        '-show_entries', 'format=duration',
        '-of', 'default=noprint_wrappers=1:nokey=1',
        video_path
    ], capture_output=True, text=True)
    
    duration = float(duration_result.stdout.strip())
    
    # 按 5 秒间隔分割（简化）
    shot_duration = 5.0
    shot_count = int(duration / shot_duration) + 1
    
    for i in range(shot_count):
        start = i * shot_duration
        end = min((i + 1) * shot_duration, duration)
        
        if end - start < min_duration:
            continue
        
        # 切割分镜
        shot_file = output_dir / f"shot_{i+1:03d}.mp4"
        subprocess.run([
            'ffmpeg',
            '-i', video_path,
            '-ss', str(start),
            '-t', str(end - start),
            '-c', 'copy',
            str(shot_file),
            '-y'
        ], capture_output=True)
        
        shots.append({
            "shot_id": f"shot_{i+1:03d}",
            "start_time": start,
            "end_time": end,
            "duration": end - start,
            "video_file": str(shot_file)
        })
    
    return shots


def extract_frames(video_path, output_dir, shot_list):
    """截取每个分镜的首帧"""
    output_dir = Path(output_dir)
    
    for i, shot in enumerate(shot_list, 1):
        frame_file = output_dir / f"frame_{i:03d}.jpg"
        
        subprocess.run([
            'ffmpeg',
            '-i', shot['video_file'],
            '-ss', '00:00:00',
            '-vframes', '1',
            '-q:v', '2',
            str(frame_file),
            '-y'
        ], capture_output=True)
        
        shot['frame_file'] = str(frame_file)
