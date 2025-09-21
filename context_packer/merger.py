"""
文件合并模块
负责将多个文件的内容合并成不同格式的输出
"""

import os
import json
from typing import List


def merge_files(file_paths: List[str], output_format: str, base_dir: str) -> str:
    """
    将多个文件合并成指定格式的字符串
    
    Args:
        file_paths: 要合并的文件路径列表
        output_format: 输出格式 ('md', 'txt', 'json')
        base_dir: 基础目录，用于计算相对路径
        
    Returns:
        合并后的格式化字符串
    """
    if output_format not in ['md', 'txt', 'json']:
        raise ValueError(f"不支持的输出格式: {output_format}")
    
    merged_data = []
    
    for file_path in file_paths:
        try:
            # 尝试读取文件内容
            content = None
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
            except UnicodeDecodeError:
                print(f"警告: 无法使用UTF-8编码读取 {file_path}，尝试使用latin-1编码")
                with open(file_path, 'r', encoding='latin-1') as f:
                    content = f.read()
            
            # 计算相对路径
            relative_path = os.path.relpath(file_path, base_dir)
            # 统一使用正斜杠作为路径分隔符
            relative_path = relative_path.replace('\\', '/')
            
            merged_data.append({
                'path': relative_path,
                'content': content
            })
            
        except Exception as e:
            print(f"警告: 无法读取文件 {file_path}: {e}")
            continue
    
    # 根据输出格式生成最终字符串
    if output_format == 'md':
        return _generate_markdown(merged_data)
    elif output_format == 'txt':
        return _generate_text(merged_data)
    elif output_format == 'json':
        return _generate_json(merged_data)


def _generate_markdown(data: List[dict]) -> str:
    """生成Markdown格式的输出"""
    lines = ["# ContextPacker 文件合并结果\n"]
    
    for item in data:
        lines.append(f"## {item['path']}\n")
        
        # 根据文件扩展名确定代码块语言
        _, ext = os.path.splitext(item['path'])
        lang = _get_language_from_extension(ext)
        
        lines.append(f"```{lang}")
        lines.append(item['content'])
        lines.append("```\n")
    
    return '\n'.join(lines)


def _generate_text(data: List[dict]) -> str:
    """生成纯文本格式的输出"""
    lines = ["ContextPacker 文件合并结果", "=" * 50, ""]
    
    for item in data:
        lines.append(f"--- FILE: {item['path']} ---")
        lines.append(item['content'])
        lines.append("")  # 空行分隔
    
    return '\n'.join(lines)


def _generate_json(data: List[dict]) -> str:
    """生成JSON格式的输出"""
    return json.dumps(data, ensure_ascii=False, indent=2)


def _get_language_from_extension(ext: str) -> str:
    """根据文件扩展名返回代码块语言标识"""
    ext = ext.lower()
    language_map = {
        '.py': 'python',
        '.js': 'javascript',
        '.ts': 'typescript',
        '.java': 'java',
        '.c': 'c',
        '.cpp': 'cpp',
        '.h': 'c',
        '.html': 'html',
        '.css': 'css',
        '.json': 'json',
        '.xml': 'xml',
        '.yml': 'yaml',
        '.yaml': 'yaml',
        '.sh': 'bash',
        '.md': 'markdown',
        '.sql': 'sql',
        '.go': 'go',
        '.rs': 'rust',
        '.php': 'php',
        '.rb': 'ruby'
    }
    return language_map.get(ext, 'text')
