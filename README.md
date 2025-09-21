# ContextPacker

一个用于将多个文件合并成单一结构化文本文件的桌面应用程序，专为解决向大语言模型提交多个文件时的数量限制问题而设计。

## 功能特性

- **智能文件扫描**: 递归扫描目录，自动识别常见的代码和文本文件类型
- **多种输出格式**: 支持 Markdown (.md)、纯文本 (.txt) 和 JSON (.json) 格式
- **保持文件结构**: 在输出中保留原始文件的相对路径信息
- **命令行界面**: 提供完整的CLI支持，方便自动化使用
- **错误处理**: 智能处理编码问题和文件访问错误

## 支持的文件类型

- 代码文件: `.py`, `.java`, `.js`, `.ts`, `.c`, `.cpp`, `.h`, `.go`, `.rs`, `.php`, `.rb` 等
- 配置文件: `.json`, `.xml`, `.yml`, `.yaml`, `.ini`, `.env` 等
- 文档文件: `.txt`, `.md`, `.html`, `.css` 等
- 脚本文件: `.sh`, `.dockerfile` 等

## 安装

1. 克隆或下载项目
2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

## 运行方式

ContextPacker 提供两种使用方式：

### 图形用户界面 (GUI)
```bash
# 直接启动GUI（推荐）
python main.py

# 或者明确指定GUI模式
python main.py --gui
```

### 命令行界面 (CLI)
```bash
# 使用CLI模式
python main.py <输入目录> [选项]
```

## 使用方法

### 图形界面使用

1. 启动应用程序：`python main.py`
2. 点击"选择文件夹"按钮，选择要打包的目录
3. 选择输出格式（Markdown、纯文本或JSON）
4. 点击"开始打包文件"按钮
5. 选择保存位置和文件名
6. 等待处理完成，查看操作日志

### 命令行使用

基本用法：
```bash
python main.py <输入目录>
```

指定输出文件和格式：
```bash
python main.py <输入目录> --output 输出文件名 --format md
```

### 参数说明

- `输入目录`: 要扫描的目录路径（可选，如果不提供则启动GUI）
- `--output, -o`: 输出文件名（默认: context_package.txt）
- `--format, -f`: 输出格式，可选 md/txt/json（默认: md）
- `--gui`: 强制启动图形界面

### 使用示例

```bash
# 启动图形界面
python main.py
python main.py --gui

# 将当前目录的文件合并为Markdown格式
python main.py . --output project.md --format md

# 将指定目录合并为JSON格式
python main.py /path/to/project --output data.json --format json

# 使用默认设置
python main.py /path/to/project
```

## 输出格式说明

### Markdown格式 (.md)
- 使用标题标记每个文件的路径
- 代码内容包装在相应语言的代码块中
- 适合人类阅读和在支持Markdown的平台上展示

### 纯文本格式 (.txt)
- 使用分隔符标记每个文件
- 简单的文本格式，兼容性最好
- 适合在任何文本编辑器中查看

### JSON格式 (.json)
- 结构化数据格式
- 每个文件作为一个对象，包含路径和内容
- 适合程序化处理和解析

## 运行测试

```bash
python -m unittest tests.test_logic -v
```

## 项目结构

```
ContextPacker/
├── context_packer/          # 主要源代码
│   ├── __init__.py
│   ├── scanner.py          # 文件扫描逻辑
│   └── merger.py           # 文件合并逻辑
├── tests/                  # 单元测试
│   ├── __init__.py
│   └── test_logic.py
├── main.py                 # 主入口点（CLI/GUI）
├── gui.py                  # 图形用户界面
├── icon.png                # 应用程序图标
├── requirements.txt        # 依赖列表
└── README.md              # 项目文档
```

## 从源码构建

### 安装打包工具

```bash
pip install pyinstaller
```

### 构建可执行文件

使用以下命令将应用程序打包为单个可执行文件：

```bash
pyinstaller --onefile --windowed --icon=icon.png --name=ContextPacker main.py
```

参数说明：
- `--onefile`: 打包为单个可执行文件
- `--windowed`: 隐藏控制台窗口（适用于GUI应用）
- `--icon=icon.png`: 设置应用程序图标
- `--name=ContextPacker`: 设置可执行文件名称

构建完成后，可执行文件将位于 `dist/` 目录中。

### Windows 用户

在Windows上，生成的可执行文件将是 `ContextPacker.exe`，可以直接双击运行。

### 分发说明

生成的可执行文件是完全独立的，用户无需安装Python或任何依赖即可运行。只需将 `ContextPacker.exe`（或相应平台的可执行文件）分发给用户即可。
