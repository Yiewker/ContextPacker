# GitHub 设置指南

## 步骤 1: 创建 GitHub 仓库

1. 访问 https://github.com/yiewker
2. 点击 "New repository" 按钮
3. 仓库名称设置为: `ContextPacker`
4. 描述设置为: `A powerful file merging tool for LLM context preparation with GUI and CLI support`
5. 选择 "Public" (公开仓库)
6. **不要**勾选 "Add a README file"、"Add .gitignore" 或 "Choose a license"
7. 点击 "Create repository"

## 步骤 2: 推送代码到 GitHub

创建仓库后，在命令行中运行：

```bash
git push -u origin main
```

## 步骤 3: 创建 Release

### 方法 1: 通过 GitHub 网页界面

1. 在你的仓库页面，点击右侧的 "Releases"
2. 点击 "Create a new release"
3. 填写以下信息：
   - **Tag version**: `v1.0.0`
   - **Release title**: `ContextPacker v1.0.0 - Initial Release`
   - **Description**: 使用下面提供的发布说明
4. 上传 `dist/ContextPacker.exe` 文件作为附件
5. 点击 "Publish release"

### 方法 2: 使用 GitHub CLI (如果已安装)

```bash
# 创建标签
git tag -a v1.0.0 -m "ContextPacker v1.0.0 - Initial Release"
git push origin v1.0.0

# 创建 release (需要 GitHub CLI)
gh release create v1.0.0 dist/ContextPacker.exe --title "ContextPacker v1.0.0 - Initial Release" --notes-file release_notes.md
```

## 发布说明模板

```markdown
# ContextPacker v1.0.0 - Initial Release 🎉

ContextPacker 是一个强大的文件合并工具，专为解决向大语言模型提交多个文件时的数量限制问题而设计。

## ✨ 主要特性

### 🖥️ 双界面支持
- **图形用户界面 (GUI)**: 基于 PySide6 的现代化桌面应用
- **命令行界面 (CLI)**: 完整的命令行支持，适合自动化使用

### 📁 智能文件处理
- 支持 30+ 种常见文件类型 (.py, .js, .java, .md, .txt, .json, .xml 等)
- 递归目录扫描
- 保持文件结构和相对路径信息

### 📄 多格式输出
- **Markdown (.md)**: 适合人类阅读，支持语法高亮
- **纯文本 (.txt)**: 简单兼容的文本格式
- **JSON (.json)**: 结构化数据，便于程序处理

### 🚀 用户体验
- 多线程处理，防止界面冻结
- 实时进度反馈和操作日志
- 完善的错误处理和用户提示
- 现代化的用户界面设计

## 📦 下载和使用

### Windows 用户 (推荐)
下载 `ContextPacker.exe` 文件，双击即可运行，无需安装 Python 或任何依赖。

### 从源码运行
```bash
# 克隆仓库
git clone https://github.com/yiewker/ContextPacker.git
cd ContextPacker

# 安装依赖
pip install -r requirements.txt

# 启动 GUI
python main.py

# 或使用 CLI
python main.py <目录路径> --format md --output result.md
```

## 🛠️ 技术栈
- **Python 3.11+**
- **PySide6** - 现代化 GUI 框架
- **Click** - 命令行界面
- **PyInstaller** - 可执行文件打包

## 📋 系统要求
- Windows 10/11 (64-bit)
- 或任何支持 Python 3.11+ 的系统

## 🧪 测试覆盖
项目包含完整的单元测试，确保代码质量和功能稳定性。

## 🤝 贡献
欢迎提交 Issue 和 Pull Request！

## 📄 许可证
MIT License

---

**首次发布** - 感谢使用 ContextPacker！如有问题或建议，请在 Issues 中反馈。
```

## 步骤 4: 验证发布

发布完成后：
1. 检查 release 页面是否正确显示
2. 下载并测试 ContextPacker.exe 文件
3. 确认所有链接和描述都正确

## 后续维护

### 创建新版本的流程：
1. 更新版本号和功能
2. 运行测试: `python -m unittest tests.test_logic -v`
3. 重新构建: `build.bat`
4. 提交更改: `git add . && git commit -m "版本更新信息"`
5. 创建新标签: `git tag -a v1.x.x -m "版本说明"`
6. 推送: `git push origin main && git push origin v1.x.x`
7. 在 GitHub 上创建新的 release
