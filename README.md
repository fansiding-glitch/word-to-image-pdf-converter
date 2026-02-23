# Word to Image PDF Converter

把 Word 文档转换为**图片版 PDF**，防止内容被编辑和复制。

## 功能特点

- 一键将 Word (.docx) 转为图片版 PDF
- 自动识别同目录下的 Word 文档
- 输出文件带 `_safe` 后缀，方便区分
- 转换后的 PDF 内容为图片，无法直接编辑/复制

## 使用场景

- 向甲方交付文档时防止内容被篡改
- 发送重要合同/方案时增加保护
- 国企、事业单位文档防编辑需求

> **提示**: 建议先在 Word 中加水印，再转换，双重保护！

## 演示截图

### WPS 的"扫描型PDF"需要充值会员
![wps截图](./wps截图.png)

### 运行界面 - 自动识别同目录 Word 文档
![demo-1](./demo-1.png)

### 转换成功
![demo-2](./demo-2.png)

## 安装步骤

### 1. 安装 Poppler

**Windows**:
- 下载: [poppler-for-windows](https://github.com/oschwartz10612/poppler-windows/releases/)
- 解压到 `C:\poppler\`
- 确保路径为 `C:\poppler\Library\bin`

**Mac**:
```bash
brew install poppler
```

**Linux**:
```bash
sudo apt install poppler-utils
```

### 2. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

## 使用方法

1. 把 `converter.py` 放到有 Word 文档的文件夹
2. 双击运行 `converter.py`
3. 输入文件编号，按回车
4. 等待转换完成！

输出文件: `原文件名_safe.pdf`

## 依赖库

- `docx2pdf` - Word 转 PDF
- `pdf2image` - PDF 转图片
- `pillow` - 图片处理

## 许可

MIT License

## 作者

Made with ❤️ by Claude Code
