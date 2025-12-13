以下是第二阶段的prompt：
{
    第二阶段：构建图形用户界面 (GUI)
Prompt 6: GUI 框架搭建与依赖添加
The command-line tool is complete and tested. Now, we will build a graphical user interface (GUI) for it.

1.  **Update Dependencies**: Add `PySide6` to the `requirements.txt` file. The file should now contain `click` and `PySide6`.
2.  **Create GUI Entry Point**: Create a new file in the project root named `gui.py`.
3.  **Basic Window Setup**: In `gui.py`, write the initial boilerplate code for a PySide6 application. This includes:
    - Importing necessary modules (`sys`, `QApplication`, `QMainWindow`, `QWidget`).
    - Creating a main window class, e.g., `class MainWindow(QMainWindow)`.
    - Setting up the main application loop (`if __name__ == "__main__":`).
    - The window should have a title "ContextPacker" and a reasonable default size, like 600x400 pixels.

This prompt sets the stage for adding UI elements.
Prompt 7: 设计和实现 UI 布局
Now, let's design and implement the user interface layout within the `MainWindow` class created in `gui.py`.

1.  **Create Widgets**: Instantiate all the necessary UI widgets in the `__init__` method of your `MainWindow` class. We need:
    - A "Select Folder" button (`QPushButton`).
    - A label (`QLabel`) to display the path of the selected folder. Initialize it with "No folder selected."
    - A group of radio buttons (`QRadioButton`) or a combo box (`QComboBox`) for selecting the output format ("Markdown", "Text", "JSON"). Let's use radio buttons, with "Markdown" selected by default.
    - A main "Pack Files" button (`QPushButton`).
    - A text box (`QTextEdit` or `QPlainTextEdit`) to act as a log/status display area. Set it to be read-only.
2.  **Arrange Layout**: Use layout managers (`QVBoxLayout` and `QHBoxLayout`) to arrange these widgets logically. A good structure would be:
    - A horizontal layout for the "Select Folder" button and the folder path label.
    - A horizontal layout for the format selection radio buttons.
    - The "Pack Files" button below these.
    - The read-only text box at the bottom, taking up the most space.
    - Set this main layout on a central widget.

Do not implement any functionality yet. The goal is just to have a static, visible UI.
Prompt 8: 连接 UI 事件与核心逻辑
The UI layout is done. Now, let's connect the user's actions to our core logic from `context_packer`.

1.  **Import Core Logic**: In `gui.py`, import the `scan_files` and `merge_files` functions. Also import `QFileDialog` from PySide6.
2.  **Implement "Select Folder"**: Create a method in `MainWindow` (e.g., `select_folder`).
    - Connect the "Select Folder" button's `clicked` signal to this method.
    - Inside the method, use `QFileDialog.getExistingDirectory()` to open a folder selection dialog.
    - If a folder is selected, update the folder path label with the chosen path.
3.  **Implement "Pack Files"**: Create a main processing method (e.g., `pack_files`).
    - Connect the "Pack Files" button's `clicked` signal to this method.
    - Inside this method:
        a. Check which format radio button is selected.
        b. Check if a folder has been selected. If not, show an error message in the log area and return.
        c. Use `QFileDialog.getSaveFileName()` to prompt the user for a location to save the output file. If the user cancels, return.
        d. Call `scan_files()` and `merge_files()` with the correct parameters.
        e. Write the result to the chosen output file.
        f. Display a success message (e.g., "Successfully packed X files into [filename]") in the log area.
        g. Wrap the core logic call in a `try...except` block to catch any errors (like `FileNotFoundError`) and display them in the log area.
Prompt 9: 提升用户体验 - 使用线程处理耗时任务
The current implementation will freeze the GUI if packing a large number of files. We must fix this by running the packing process in a separate worker thread.

1.  **Create Worker Thread**: In `gui.py`, define a new class `PackerWorker` that inherits from `QThread`.
    - It needs custom signals to communicate back to the main thread: `progress(str)`, `finished(str)`, and `error(str)`.
    - Its `__init__` should accept the parameters needed for packing (input dir, output file, format).
    - The core packing logic (calling `scan_files`, `merge_files`, and writing the file) should be moved into the worker's `run()` method.
    - Emit signals at appropriate times: `progress` for status updates, `error` if something goes wrong, and `finished` on success.
2.  **Modify `MainWindow`**:
    - In `MainWindow`, modify the `pack_files` method. Instead of running the logic directly, it should now:
        a. Instantiate `PackerWorker` with the required parameters.
        b. Connect the worker's `finished`, `error`, and `progress` signals to methods in `MainWindow` that update the log area.
        c. Disable the "Pack Files" button to prevent multiple clicks while a task is running. A good place to re-enable it is in the method connected to the `finished` signal.
        d. Start the worker thread using `worker.start()`.
    - Keep a reference to the worker object to prevent it from being garbage collected.
Prompt 10: 最终润色与打包准备
The application is now fully functional and responsive. Let's add the final touches and prepare for packaging.

1.  **Application Icon**:
    - Find or create a simple icon for the application (e.g., a `.png` or `.ico` file). Let's assume you've created one named `icon.png` in the root directory.
    - In `gui.py`, use `QIcon` to set this as the window icon.
2.  **Executable Script**:
    - Modify the `main.py` file. It should now be able to launch either the CLI or the GUI.
    - Use `if __name__ == "__main__":` to check how the script is run. Add a simple argument check: if a command like `--gui` is passed (or no arguments at all), launch the GUI application from `gui.py`. Otherwise, proceed with the existing Click CLI logic.
3.  **Packaging Tool Setup**:
    - Add `pyinstaller` to your `requirements.txt`.
    - Write down the `pyinstaller` command needed to build the application into a single executable file. The command should:
        - Target `main.py`.
        - Be a one-file build (`--onefile`).
        - Be a windowed application (`--windowed`) to hide the console when running the GUI.
        - Include the icon file (`--icon=icon.png`).
        - Name the executable `ContextPacker.exe`.
    - Add these instructions to the `README.md` under a new "Building from Source" section.

After this step, the project is feature-complete and ready for distribution.

}
按照要求做即可