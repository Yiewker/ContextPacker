"""
ContextPacker 核心逻辑单元测试
"""

import unittest
import tempfile
import os
import shutil
import json
from context_packer.scanner import scan_files
from context_packer.merger import merge_files


class TestScanner(unittest.TestCase):
    """测试文件扫描器"""
    
    def setUp(self):
        """设置测试环境"""
        self.test_dir = tempfile.mkdtemp()
        
        # 创建测试文件结构
        # 顶级文件
        with open(os.path.join(self.test_dir, 'a.txt'), 'w', encoding='utf-8') as f:
            f.write('这是文件a的内容')
        
        with open(os.path.join(self.test_dir, 'b.py'), 'w', encoding='utf-8') as f:
            f.write('print("Hello from b.py")')
        
        # 创建子目录
        subdir = os.path.join(self.test_dir, 'subdir')
        os.makedirs(subdir)
        
        with open(os.path.join(subdir, 'c.md'), 'w', encoding='utf-8') as f:
            f.write('# 这是markdown文件')
        
        # 不支持的文件类型
        with open(os.path.join(self.test_dir, 'image.jpg'), 'wb') as f:
            f.write(b'fake image data')
        
        # 空文件
        with open(os.path.join(self.test_dir, 'empty.txt'), 'w', encoding='utf-8') as f:
            pass
    
    def tearDown(self):
        """清理测试环境"""
        shutil.rmtree(self.test_dir)
    
    def test_scan_files_finds_all_supported_files(self):
        """测试能正确找到所有支持的文件"""
        files = scan_files(self.test_dir)
        
        # 应该找到4个文件：a.txt, b.py, c.md, empty.txt
        self.assertEqual(len(files), 4)
        
        # 检查文件名
        file_names = [os.path.basename(f) for f in files]
        expected_files = ['a.txt', 'b.py', 'c.md', 'empty.txt']
        
        for expected_file in expected_files:
            self.assertIn(expected_file, file_names)
    
    def test_scan_files_ignores_unsupported_files(self):
        """测试忽略不支持的文件类型"""
        files = scan_files(self.test_dir)
        
        # 不应该包含image.jpg
        file_names = [os.path.basename(f) for f in files]
        self.assertNotIn('image.jpg', file_names)
    
    def test_scan_files_with_empty_directory(self):
        """测试空目录的行为"""
        empty_dir = tempfile.mkdtemp()
        try:
            files = scan_files(empty_dir)
            self.assertEqual(len(files), 0)
        finally:
            shutil.rmtree(empty_dir)
    
    def test_scan_files_with_invalid_path(self):
        """测试无效路径抛出异常"""
        with self.assertRaises(FileNotFoundError):
            scan_files('/this/path/does/not/exist')


class TestMerger(unittest.TestCase):
    """测试文件合并器"""
    
    def setUp(self):
        """设置测试环境"""
        self.test_dir = tempfile.mkdtemp()
        
        # 创建测试文件
        self.file1_path = os.path.join(self.test_dir, 'test1.py')
        with open(self.file1_path, 'w', encoding='utf-8') as f:
            f.write('print("Hello World")')
        
        self.file2_path = os.path.join(self.test_dir, 'test2.txt')
        with open(self.file2_path, 'w', encoding='utf-8') as f:
            f.write('这是一个文本文件')
        
        self.file_paths = [self.file1_path, self.file2_path]
    
    def tearDown(self):
        """清理测试环境"""
        shutil.rmtree(self.test_dir)
    
    def test_merge_files_markdown_format(self):
        """测试Markdown格式输出"""
        result = merge_files(self.file_paths, 'md', self.test_dir)
        
        # 检查是否包含标题
        self.assertIn('# ContextPacker 文件合并结果', result)
        
        # 检查是否包含文件路径作为标题
        self.assertIn('## test1.py', result)
        self.assertIn('## test2.txt', result)
        
        # 检查是否包含代码块
        self.assertIn('```python', result)
        self.assertIn('```text', result)
        
        # 检查是否包含文件内容
        self.assertIn('print("Hello World")', result)
        self.assertIn('这是一个文本文件', result)
    
    def test_merge_files_text_format(self):
        """测试纯文本格式输出"""
        result = merge_files(self.file_paths, 'txt', self.test_dir)
        
        # 检查是否包含标题
        self.assertIn('ContextPacker 文件合并结果', result)
        
        # 检查是否包含文件分隔符
        self.assertIn('--- FILE: test1.py ---', result)
        self.assertIn('--- FILE: test2.txt ---', result)
        
        # 检查是否包含文件内容
        self.assertIn('print("Hello World")', result)
        self.assertIn('这是一个文本文件', result)
    
    def test_merge_files_json_format(self):
        """测试JSON格式输出"""
        result = merge_files(self.file_paths, 'json', self.test_dir)
        
        # 解析JSON
        data = json.loads(result)
        
        # 检查结构
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 2)
        
        # 检查第一个文件
        file1_data = data[0]
        self.assertEqual(file1_data['path'], 'test1.py')
        self.assertEqual(file1_data['content'], 'print("Hello World")')
        
        # 检查第二个文件
        file2_data = data[1]
        self.assertEqual(file2_data['path'], 'test2.txt')
        self.assertEqual(file2_data['content'], '这是一个文本文件')


if __name__ == '__main__':
    unittest.main()
