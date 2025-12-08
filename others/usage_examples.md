# File Organizer CLI 使用示例

## 安装依赖
```bash
pip install -r requirements.txt
```

## 基本使用

### 1. 查看帮助信息
```bash
python file_organizer.py --help
```

### 2. 预览模式（推荐先使用）
```bash
# 预览当前目录的文件整理
python file_organizer.py . --dry-run

# 预览指定目录的文件整理
python file_organizer.py /path/to/messy/folder --dry-run
```

### 3. 实际执行文件整理
```bash
# 整理当前目录
python file_organizer.py .

# 整理指定目录
python file_organizer.py /path/to/messy/folder
```

### 4. 查看版本信息
```bash
python file_organizer.py --version
```

## 输出示例

### 预览模式输出
```
开始整理目录: /Users/username/Downloads
🔍 预览模式 - 不会实际移动文件
------------------------------------------------------------
[预览] 将创建目录: /Users/username/Downloads/images
[预览] 将创建目录: /Users/username/Downloads/docs
[预览] 将创建目录: /Users/username/Downloads/archives
[预览] 将创建目录: /Users/username/Downloads/videos
[预览] 将创建目录: /Users/username/Downloads/audio
[预览] 将创建目录: /Users/username/Downloads/code
[预览] 将创建目录: /Users/username/Downloads/others
[预览] 将移动: /Users/username/Downloads/photo.jpg -> /Users/username/Downloads/images/photo.jpg
   └─ 类别: 图片文件
[预览] 将移动: /Users/username/Downloads/document.pdf -> /Users/username/Downloads/docs/document.pdf
   └─ 类别: 文档文件
[预览] 将移动: /Users/username/Downloads/archive.zip -> /Users/username/Downloads/archives/archive.zip
   └─ 类别: 压缩文件

============================================================
整理统计:
  总文件数: 3
  移动文件: 3
  跳过文件: 0
  错误数量: 0

🔍 这是预览模式，文件未被实际移动
   如需实际整理，请去掉 --dry-run 参数
```

### 实际执行输出
```
开始整理目录: /Users/username/Downloads
------------------------------------------------------------
✓ 创建目录: /Users/username/Downloads/images
✓ 创建目录: /Users/username/Downloads/docs
✓ 创建目录: /Users/username/Downloads/archives
✓ 创建目录: /Users/username/Downloads/videos
✓ 创建目录: /Users/username/Downloads/audio
✓ 创建目录: /Users/username/Downloads/code
✓ 创建目录: /Users/username/Downloads/others
✓ 移动: /Users/username/Downloads/photo.jpg -> /Users/username/Downloads/images/photo.jpg
   └─ 类别: 图片文件
✓ 移动: /Users/username/Downloads/document.pdf -> /Users/username/Downloads/docs/document.pdf
   └─ 类别: 文档文件
✓ 移动: /Users/username/Downloads/archive.zip -> /Users/username/Downloads/archives/archive.zip
   └─ 类别: 压缩文件

============================================================
整理统计:
  总文件数: 3
  移动文件: 3
  跳过文件: 0
  错误数量: 0

✅ 文件整理完成!
```

## 支持的文件类型

| 类别 | 描述 | 支持的扩展名 |
|------|------|-------------|
| images | 图片文件 | .jpg, .jpeg, .png, .gif, .bmp, .tiff, .webp, .svg, .ico, .psd, .raw |
| docs | 文档文件 | .pdf, .doc, .docx, .txt, .rtf, .odt, .xls, .xlsx, .ppt, .pptx, .csv |
| archives | 压缩文件 | .zip, .rar, .7z, .tar, .gz, .bz2, .xz, .tar.gz, .tar.bz2, .tar.xz |
| videos | 视频文件 | .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm, .m4v, .3gp, .mpg, .mpeg |
| audio | 音频文件 | .mp3, .wav, .flac, .aac, .ogg, .wma, .m4a, .opus, .ape, .aiff |
| code | 代码文件 | .py, .js, .html, .css, .java, .cpp, .c, .go, .rs, .php, .rb, .swift, .kt |
| others | 其他文件 | 所有其他未分类的文件 |

## 特性

- ✅ **智能分类**：根据文件扩展名自动分类
- ✅ **预览模式**：支持 dry-run 预览操作，避免误操作
- ✅ **文件名冲突处理**：自动重命名避免覆盖
- ✅ **跳过系统文件**：自动跳过隐藏文件和脚本本身
- ✅ **详细日志**：提供详细的操作日志和统计信息
- ✅ **现代 CLI**：使用 Click 构建，支持自动补全和彩色输出
- ✅ **错误处理**：完善的异常处理机制