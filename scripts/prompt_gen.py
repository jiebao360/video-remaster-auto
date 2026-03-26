#!/usr/bin/env python3
"""
生成 Seedance 2.0 提示词
"""

import json
from pathlib import Path
from datetime import datetime


def generate_seedance_prompts(shot_list, prompts_dir, frames_dir, styled_dir=None):
    """为每个分镜生成 Seedance 2.0 提示词"""
    prompts_dir = Path(prompts_dir)
    
    for i, shot in enumerate(shot_list, 1):
        prompt = generate_single_prompt(shot, i, frames_dir, styled_dir)
        
        # 保存 JSON
        prompt_file = prompts_dir / f"prompt_{i:03d}.json"
        with open(prompt_file, 'w', encoding='utf-8') as f:
            json.dump(prompt, f, ensure_ascii=False, indent=2)
        
        shot['prompt_file'] = str(prompt_file)


def generate_single_prompt(shot, index, frames_dir, styled_dir=None):
    """生成单个分镜的提示词"""
    shot_id = shot.get('shot_id', f'shot_{index:03d}')
    duration = shot.get('duration', 5)
    
    # 基于分镜信息生成提示词（简化版）
    prompt = {
        "shot_id": shot_id,
        "duration": duration,
        "ratio": "9:16",
        
        "subject": {
            "type": "person",
            "age": "25-35",
            "gender": "male",
            "description": "科技博主，穿着休闲 T 恤，坐在办公桌前",
            "expression": "面向镜头说话，表情自然"
        },
        
        "action": {
            "main": "面对镜头讲解，手势配合台词",
            "details": [
                f"0-{min(2, duration)}秒：开场动作",
                f"{min(2, duration)}-{min(duration-1, duration)}秒：讲解动作",
                f"{min(duration-1, duration)}-{duration}秒：结束动作"
            ]
        },
        
        "lighting": {
            "type": "室内柔光",
            "direction": "正面主光 + 侧面轮廓光",
            "color": "冷色调（蓝灰色系）",
            "intensity": "中等亮度"
        },
        
        "camera": {
            "shot_type": "中景",
            "angle": "平视",
            "movement": "固定机位",
            "focus": "人物面部清晰"
        },
        
        "background": {
            "type": "现代办公室/工作室",
            "elements": ["电脑屏幕", "办公桌", "简洁背景"],
            "style": "科技感，简洁"
        },
        
        "text_overlay": {
            "enabled": True,
            "content": f"分镜{index:03d} 关键台词",
            "style": "白色大字 + 黑色描边",
            "position": "屏幕下方 1/3 处"
        },
        
        "audio": {
            "voiceover": "男声，自然语气，中等语速",
            "bgm": "轻柔科技感背景音乐，音量 30%",
            "sfx": "无"
        },
        
        "reference_images": {
            "frame": f"{frames_dir}/frame_{index:03d}.jpg",
            "styled": f"{styled_dir}/styled_{index:03d}.jpg" if styled_dir else None
        },
        
        "output": {
            "resolution": "4K",
            "fps": 24,
            "format": "mp4"
        },
        
        "metadata": {
            "generated_at": datetime.now().isoformat(),
            "version": "Seedance 2.0"
        }
    }
    
    return prompt
