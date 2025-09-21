"""
文件扫描模块
负责递归扫描目录并找到所有支持的文本/代码文件
"""

import os
from typing import List


def scan_files(directory_path: str) -> List[str]:
    """
    递归扫描指定目录，找到所有支持的文本/代码文件
    
    Args:
        directory_path: 要扫描的目录路径
        
    Returns:
        排序后的文件路径列表
        
    Raises:
        FileNotFoundError: 当指定的目录不存在时
    """
    # 检查目录是否存在
    if not os.path.exists(directory_path):
        raise FileNotFoundError(f"目录不存在: {directory_path}")
    
    if not os.path.isdir(directory_path):
        raise FileNotFoundError(f"指定路径不是目录: {directory_path}")
    
    # 定义支持的文件扩展名
    supported_extensions = {
        '.txt', '.md', '.py', '.java', '.js', '.json', '.xml', '.ini',
        '.c', '.cpp', '.h', '.pom', '.sh', '.yml', '.yaml', '.html', '.css',
        '.ts', '.jsx', '.tsx', '.go', '.rs', '.php', '.rb', '.swift',
        '.kt', '.scala', '.clj', '.hs', '.ml', '.r', '.sql', '.dockerfile',
        '.gitignore', '.gitattributes', '.editorconfig', '.env'
    }
    
    collected_files = []
    
    try:
        # 递归遍历目录
        for root, dirs, files in os.walk(directory_path):
            for file in files:
                file_path = os.path.join(root, file)
                
                # 获取文件扩展名（转为小写）
                _, ext = os.path.splitext(file)
                ext = ext.lower()
                
                # 检查是否为支持的文件类型
                if ext in supported_extensions:
                    collected_files.append(file_path)
                # 特殊处理没有扩展名但可能是文本文件的情况
                elif not ext and file.lower() in ['readme', 'license', 'changelog', 'makefile']:
                    collected_files.append(file_path)
    
    except PermissionError as e:
        print(f"警告: 无法访问某些文件或目录: {e}")
    except Exception as e:
        print(f"扫描过程中发生错误: {e}")
    
    # 返回排序后的文件列表
    return sorted(collected_files)
