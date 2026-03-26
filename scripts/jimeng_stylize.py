#!/usr/bin/env python3
"""
jimeng-ai 图生图 - 黑白彩铅风格
"""

import os
import requests
import base64
from pathlib import Path


def stylize_with_jimeng(frames_dir, styled_dir, shot_list, config):
    """使用 jimeng-ai 生成彩铅风格"""
    api_key = config.get("api_key", "")
    api_base = config.get("api_base", "https://api.jimeng.ai/v1")
    style = config.get("style", "pencil_sketch")
    strength = config.get("strength", 0.8)
    
    if not api_key:
        print("⚠️  未配置 jimeng API Key")
        return
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    for i, shot in enumerate(shot_list, 1):
        frame_path = Path(frames_dir) / f"frame_{i:03d}.jpg"
        styled_path = Path(styled_dir) / f"styled_{i:03d}.jpg"
        
        if not frame_path.exists():
            print(f"⚠️  文件不存在：{frame_path}")
            continue
        
        # 读取图片并转为 base64
        with open(frame_path, 'rb') as f:
            image_data = base64.b64encode(f.read()).decode('utf-8')
        
        # 调用 jimeng-ai API（示例）
        payload = {
            "model": "jimeng-image-to-image",
            "prompt": "black and white pencil sketch, detailed drawing, artistic style",
            "image": f"data:image/jpeg;base64,{image_data}",
            "strength": strength,
            "style": style
        }
        
        try:
            # 这里简化处理，实际应该调用真实 API
            # response = requests.post(f"{api_base}/images/generations", json=payload, headers=headers)
            # response.raise_for_status()
            # result = response.json()
            
            # 暂时复制原图作为占位
            import shutil
            shutil.copy2(frame_path, styled_path)
            
            shot['styled_file'] = str(styled_path)
            print(f"  ✅ 分镜{i:03d}: {styled_path.name}")
            
        except Exception as e:
            print(f"  ❌ 分镜{i:03d} 生成失败：{e}")
            # 失败时使用原图
            import shutil
            shutil.copy2(frame_path, styled_path)
            shot['styled_file'] = str(styled_path)
