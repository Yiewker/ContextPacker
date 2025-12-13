以下我给你5个prompt（有序），你要按照里面的指示，按顺序构建本项目。
记得跟我说中文

全局上下文条件：{
   本机部署了clash for windows，端口7890，不翻墙你是连不上外网的
   本机的系统盘是J盘而不是传统的C
   本机有python3、java、node等等工具，具体版本你需要用到的时候自己探索
}

本项目的概览如下：{
   您希望创建一个名为【ContextPacker 】的桌面应用程序，其核心目标是解决向大语言模型（如Gemini）提交多个文件时存在的数量限制问题。

这个工具的核心功能、特性和交付标准如下：

核心功能：文件合并

输入：用户指定一个文件夹。

处理：程序会自动递归地遍历该文件夹及其所有子文件夹，寻找所有文本类型的文件。

文件类型支持：能智能识别并处理常见的代码和文本文档，如 .txt, .md, .py, .java, .js, .json, .xml, .ini, .c, .cpp, .pom 等。

输出：生成一个单一的、结构化的文本文件，而非压缩包。

结构化体现：在最终的合并文件中，每个原始文件的内容都会被清晰地标记出来，并附带其元信息，例如它在原始文件夹中的相对路径和文件名，确保上下文不会丢失。

用户界面与交互

图形界面 (GUI)：拥有一个现代化的、用户友好的图形界面（例如使用 PyQt, Electron, Tauri 等技术，而不是传统的 Tkinter），让用户可以通过点击来选择文件夹、设置输出格式和执行合并。

命令行界面 (CLI)：同时支持在命令行（CMD, Terminal）中运行。这意味着它需要能解析命令行参数，例如指定输入文件夹、输出文件路径、输出格式等，并且必须包含一个标准的 --help 命令来显示使用说明。

输出格式

用户可以灵活选择最终合并文件的格式，至少支持 JSON、Markdown (.md) 和纯文本 (.txt) 三种。

Markdown 格式可能最适合人类阅读，可以用标题和代码块来组织。

JSON 格式则更便于其他程序进行解析和处理。

打包与分发

最终产品需要是一个独立的、可执行的文件（例如 Windows下的 .exe 或 macOS下的 .app），用户下载后无需安装复杂的依赖环境（如Python解释器）即可直接运行。这通常被称为“编译合一”或“打包”。

文档

项目需要配备清晰的文档（例如一个 README.md 文件），说明如何安装、如何通过GUI和CLI使用这个工具，以及各个参数的含义。
}

接下来你按照要求去做吧！

Prompt 1: 项目初始化与技术栈选择
Initialize a new project named "ContextPacker".

The primary language will be Python 3. For the command-line interface, we will use the "Click" library, as it's modern and powerful.

Please perform the following initial setup:

1. Create a root directory named `context-packer`.
2. Inside `context-packer`, create the following structure:
   - A `context_packer/` subdirectory for the main application source code.
   - A `tests/` subdirectory for unit tests.
   - A `main.py` file in the root, which will serve as the entry point for the CLI application.
   - A basic `README.md` file with the project title "# ContextPacker".
   - A `requirements.txt` file listing the initial dependency: `click`.
3. Inside the `context_packer/` subdirectory, create an empty `__init__.py` file to mark it as a Python package.

Confirm when the project structure is created.

Prompt 2: 实现核心文件扫描逻辑
Now, let's implement the core file scanning logic.

1. Create a new file: `context_packer/scanner.py`.
2. In this file, define a function `scan_files(directory_path: str) -> list[str]`.
3. This function should:
   - Accept a directory path as input.
   - Define a list of common text/code file extensions to look for, for example: `.txt`, `.md`, `.py`, `.java`, `.js`, `.json`, `.xml`, `.ini`, `.c`, `.cpp`, `.h`, `.pom`, `.sh`, `.yml`, `.yaml`, `.html`, `.css`.
   - Recursively walk through the given directory and all its subdirectories.
   - Collect the full paths of all files that match the defined extensions.
   - Handle potential errors, such as the directory not existing (it should raise a `FileNotFoundError`).
   - Return a sorted list of the collected file paths.

Prompt 3: 实现文件合并逻辑
Next, we'll create the logic to merge the content of the scanned files into different formats.

1. Create a new file: `context_packer/merger.py`.
2. In this file, define a function `merge_files(file_paths: list[str], output_format: str, base_dir: str) -> str`.
3. This function should:
   - Iterate through the list of `file_paths`.
   - For each file, read its content. Handle potential `UnicodeDecodeError` by trying 'utf-8' and falling back to 'latin-1' with a warning.
   - Calculate the relative path of each file with respect to the `base_dir`. This is crucial for context.
   - Based on the `output_format` ('md', 'txt', or 'json'), format the combined output:
     - If 'md': Create a Markdown string. For each file, use a level-2 heading for the relative path (e.g., `## src/main.py`) followed by its content in a fenced code block.
     - If 'txt': Create a plain text string. For each file, use a clear separator like `--- FILE: src/main.py ---` followed by its content and a couple of newlines.
     - If 'json': Create a JSON string representing a list of objects. Each object should have two keys: `"path"` (the relative file path) and `"content"` (the file's content).
   - Return the final formatted string.

Prompt 4: 构建命令行界面 (CLI)
Let's wire everything together in `main.py` using the Click library to create our CLI.

1. Open `main.py`.
2. Import the `click` library, and the `scan_files` and `merge_files` functions you created.
3. Create a main CLI function using `click.command()` and `click.option()` decorators.
4. Define the following command-line options:
   - An argument `input_dir` for the input directory path (this is required).
   - An option `--output` or `-o` for the output file name. Default it to 'context_package.txt'.
   - An option `--format` or `-f` to specify the output format. It should be a choice between 'md', 'txt', and 'json', with 'md' as the default.
5. In the function body:
   - Call `scan_files` with the `input_dir`.
   - Call `merge_files` with the result from the scanner, the chosen format, and the `input_dir` as the base directory.
   - Write the merged content to the specified output file.
   - Print a success message to the console, like "Successfully packed X files into output.txt".
   - Ensure the standard `--help` functionality works correctly.

Prompt 5: 编写单元测试
To ensure our core logic is robust, please write unit tests.

1. In the `tests/` directory, create a `test_logic.py` file.
2. Use Python's built-in `unittest` module or `pytest` if you prefer.
3. Create a temporary directory structure for testing purposes. It should contain:
   - A few text files at the top level (e.g., `a.txt`, `b.py`).
   - A subdirectory with more files inside (`subdir/c.md`).
   - A file with an unsupported extension that should be ignored (`image.jpg`).
   - An empty file.
4. Write test cases for `scanner.py`:
   - Test that it correctly finds all target files recursively.
   - Test that it ignores unsupported file types.
   - Test its behavior with an empty directory.
   - Test that it raises `FileNotFoundError` for an invalid path.
5. Write test cases for `merger.py`:
   - For each output format ('md', 'txt', 'json'), test that the output string is structured exactly as expected.

Run the tests and confirm they all pass.

第二阶段还有构建图形界面的prompt，我待会会发给你，你先不要管图形部分吧