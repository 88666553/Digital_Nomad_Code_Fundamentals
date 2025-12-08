#!/usr/bin/env python3
"""
文件整理脚本 - 按扩展名将文件移动到子文件夹

功能：
- 按文件扩展名将文件分类整理到对应的子文件夹
- 支持 --dry-run 标志预览操作
- 包含详细的日志输出和异常处理
- 支持自定义文件类型映射
- 使用 Click 构建现代化的命令行界面

使用方法：
python file_organizer.py [目录路径] [--dry-run]

示例：
python file_organizer.py . --dry-run  # 预览模式，不实际移动文件
python file_organizer.py .            # 实际整理文件
"""

import click
import os
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Tuple


class FileOrganizer:
    """文件整理器类"""
    
    def __init__(self, target_directory: str = "."):
        """
        初始化文件整理器
        
        Args:
            target_directory: 要整理的目标目录路径
        """
        self.target_dir = Path(target_directory).resolve()
        self.dry_run = False
        
        # 文件类型映射配置
        self.file_mapping = {
            'images': {
                'extensions': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', 
                               '.webp', '.svg', '.ico', '.psd', '.raw'],
                'description': '图片文件'
            },
            'docs': {
                'extensions': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt',
                              '.xls', '.xlsx', '.ppt', '.pptx', '.csv'],
                'description': '文档文件'
            },
            'archives': {
                'extensions': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2',
                               '.xz', '.tar.gz', '.tar.bz2', '.tar.xz'],
                'description': '压缩文件'
            },
            'videos': {
                'extensions': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv',
                              '.webm', '.m4v', '.3gp', '.mpg', '.mpeg'],
                'description': '视频文件'
            },
            'audio': {
                'extensions': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma',
                              '.m4a', '.opus', '.ape', '.aiff'],
                'description': '音频文件'
            },
            'code': {
                'extensions': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c',
                              '.go', '.rs', '.php', '.rb', '.swift', '.kt'],
                'description': '代码文件'
            }
        }
        
        # 统计信息
        self.stats = {
            'total_files': 0,
            'moved_files': 0,
            'skipped_files': 0,
            'errors': 0
        }
        
    def get_file_category(self, file_path: Path) -> Tuple[str, str]:
        """
        根据文件扩展名确定文件类别
        
        Args:
            file_path: 文件路径
            
        Returns:
            Tuple[类别名, 类别描述]
        """
        extension = file_path.suffix.lower()
        
        for category, config in self.file_mapping.items():
            if extension in config['extensions']:
                return category, config['description']
                
        return 'others', '其他文件'
    
    def create_directory(self, dir_path: Path) -> bool:
        """
        创建目录（如果不存在）
        
        Args:
            dir_path: 目录路径
            
        Returns:
            bool: 创建成功或已存在返回True，失败返回False
        """
        try:
            if not dir_path.exists():
                if self.dry_run:
                    click.echo(f"[预览] 将创建目录: {dir_path}")
                    return True
                else:
                    dir_path.mkdir(parents=True, exist_ok=True)
                    click.echo(f"✓ 创建目录: {dir_path}")
                    return True
            return True
        except Exception as e:
            click.echo(f"✗ 创建目录失败 {dir_path}: {e}", err=True)
            return False
    
    def move_file(self, source_path: Path, target_dir: Path) -> bool:
        """
        移动文件到目标目录
        
        Args:
            source_path: 源文件路径
            target_dir: 目标目录路径
            
        Returns:
            bool: 移动成功返回True，失败返回False
        """
        try:
            target_path = target_dir / source_path.name
            
            # 处理文件名冲突
            counter = 1
            original_target = target_path
            while target_path.exists():
                stem = original_target.stem
                suffix = original_target.suffix
                target_path = target_dir / f"{stem}_{counter}{suffix}"
                counter += 1
            
            if self.dry_run:
                if target_path != original_target:
                    click.echo(f"[预览] 将移动: {source_path} -> {target_path} (重命名避免冲突)")
                else:
                    click.echo(f"[预览] 将移动: {source_path} -> {target_path}")
                return True
            else:
                shutil.move(str(source_path), str(target_path))
                if target_path != original_target:
                    click.echo(f"✓ 移动: {source_path} -> {target_path} (重命名避免冲突)")
                else:
                    click.echo(f"✓ 移动: {source_path} -> {target_path}")
                return True
                
        except Exception as e:
            click.echo(f"✗ 移动文件失败 {source_path}: {e}", err=True)
            return False
    
    def should_skip_file(self, file_path: Path) -> bool:
        """
        判断是否应该跳过该文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            bool: 应该跳过返回True，否则返回False
        """
        # 跳过目录
        if file_path.is_dir():
            return True
            
        # 跳过隐藏文件
        if file_path.name.startswith('.'):
            return True
            
        # 跳过脚本本身
        if file_path.name == 'file_organizer.py':
            return True
            
        return False
    
    def organize_files(self) -> None:
        """
        执行文件整理
        """
        click.echo(f"开始整理目录: {self.target_dir}")
        if self.dry_run:
            click.echo("🔍 预览模式 - 不会实际移动文件")
        click.echo("-" * 60)
        
        # 创建所有需要的目录
        for category in self.file_mapping.keys():
            category_dir = self.target_dir / category
            self.create_directory(category_dir)
        
        # 创建others目录
        others_dir = self.target_dir / 'others'
        self.create_directory(others_dir)
        
        # 遍历目录中的所有文件
        try:
            for item in self.target_dir.iterdir():
                if self.should_skip_file(item):
                    continue
                    
                self.stats['total_files'] += 1
                
                try:
                    # 获取文件类别
                    category, description = self.get_file_category(item)
                    target_dir = self.target_dir / category
                    
                    # 移动文件
                    if self.move_file(item, target_dir):
                        self.stats['moved_files'] += 1
                        click.echo(f"   └─ 类别: {description}")
                    else:
                        self.stats['errors'] += 1
                        
                except Exception as e:
                    click.echo(f"✗ 处理文件失败 {item}: {e}", err=True)
                    self.stats['errors'] += 1
                    
        except Exception as e:
            click.echo(f"✗ 遍历目录失败: {e}", err=True)
            sys.exit(1)
        
        # 打印统计信息
        self.print_statistics()
    
    def print_statistics(self) -> None:
        """
        打印整理统计信息
        """
        click.echo("\n" + "=" * 60)
        click.echo("整理统计:")
        click.echo(f"  总文件数: {self.stats['total_files']}")
        click.echo(f"  移动文件: {self.stats['moved_files']}")
        click.echo(f"  跳过文件: {self.stats['skipped_files']}")
        click.echo(f"  错误数量: {self.stats['errors']}")
        
        if self.dry_run:
            click.echo("\n🔍 这是预览模式，文件未被实际移动")
            click.echo("   如需实际整理，请去掉 --dry-run 参数")
        else:
            click.echo("\n✅ 文件整理完成!")
    
    def add_custom_mapping(self, category: str, extensions: List[str], description: str = "") -> None:
        """
        添加自定义文件类型映射
        
        Args:
            category: 类别名
            extensions: 扩展名列表
            description: 类别描述
        """
        if not description:
            description = category
            
        self.file_mapping[category] = {
            'extensions': [ext.lower() if ext.startswith('.') else f'.{ext.lower()}' 
                          for ext in extensions],
            'description': description
        }
        click.echo(f"✓ 添加自定义映射: {category} -> {', '.join(extensions)}")


@click.command()
@click.argument('directory', type=click.Path(exists=True, file_okay=False, dir_okay=True), 
                default='.', required=False)
@click.option('--dry-run', is_flag=True, default=False, 
              help='预览模式，只显示将要执行的操作，不实际移动文件')
@click.version_option(version='1.0.0', prog_name='file-organizer')
def main(directory, dry_run):
    """
    文件整理工具 - 按扩展名将文件分类整理到子文件夹
    
    DIRECTORY: 要整理的目录路径 (默认: 当前目录)
    
    示例:
      \b
      file-organizer . --dry-run    # 预览模式
      file-organizer /path/to/folder # 整理指定目录
      file-organizer                 # 整理当前目录
    """
    try:
        # 检查目录路径
        target_dir = Path(directory).resolve()
        
        if not target_dir.is_dir():
            click.echo(f"✗ 错误: 路径不是目录: {target_dir}", err=True)
            sys.exit(1)
        
        # 创建文件整理器并执行整理
        organizer = FileOrganizer(str(target_dir))
        organizer.dry_run = dry_run
        organizer.organize_files()
        
    except KeyboardInterrupt:
        click.echo("\n\n⚠ 用户中断操作", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"\n✗ 程序执行出错: {e}", err=True)
        sys.exit(1)


if __name__ == "__main__":
    main()