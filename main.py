#!/usr/bin/env python3
"""
ContextPacker - 文件合并工具的主入口点
支持命令行界面(CLI)和图形用户界面(GUI)
"""

import sys
import click
from context_packer.scanner import scan_files
from context_packer.merger import merge_files


@click.command()
@click.argument('input_dir', type=click.Path(exists=True, file_okay=False, dir_okay=True), required=False)
@click.option('--output', '-o', default='context_package.txt',
              help='输出文件名 (默认: context_package.txt)')
@click.option('--format', '-f', type=click.Choice(['md', 'txt', 'json']), default='md',
              help='输出格式: md (Markdown), txt (纯文本), json (JSON) (默认: md)')
@click.option('--gui', is_flag=True, help='启动图形用户界面')
def main(input_dir, output, format, gui):
    """
    ContextPacker - 文件合并工具

    将指定目录中的所有文本/代码文件合并成一个结构化的文件。

    INPUT_DIR: 要扫描的输入目录路径 (可选，如果不提供则启动GUI)
    """
    # 如果指定了--gui标志或者没有提供输入目录，启动GUI
    if gui or input_dir is None:
        try:
            from gui import main as gui_main
            gui_main()
        except ImportError as e:
            click.echo(f"无法启动GUI: {e}", err=True)
            click.echo("请确保已安装PySide6: pip install PySide6", err=True)
            sys.exit(1)
        return

    # 命令行模式
    try:
        click.echo(f"正在扫描目录: {input_dir}")

        # 扫描文件
        file_paths = scan_files(input_dir)

        if not file_paths:
            click.echo("警告: 在指定目录中没有找到任何支持的文件")
            return

        click.echo(f"找到 {len(file_paths)} 个文件")

        # 合并文件
        click.echo("正在合并文件...")
        merged_content = merge_files(file_paths, format, input_dir)

        # 写入输出文件
        with open(output, 'w', encoding='utf-8') as f:
            f.write(merged_content)

        click.echo(f"成功将 {len(file_paths)} 个文件合并到 {output}")
        click.echo(f"输出格式: {format}")

    except Exception as e:
        click.echo(f"错误: {e}", err=True)
        raise click.Abort()


if __name__ == "__main__":
    main()
