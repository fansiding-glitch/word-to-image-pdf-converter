import os
import sys
import time
import logging
import tempfile

# ==========================================
# 🛡️ 核心修复：给导入库加上防闪退保护
# ==========================================
try:
    from docx2pdf import convert
    from pdf2image import convert_from_path
    from PIL import Image
except ImportError as e:
    print("!" * 50)
    print(f"❌ 程序无法启动，缺少必要库：{e.name}")
    print("请打开 CMD 运行以下命令修复：")
    print(f"pip install docx2pdf pdf2image pillow")
    print("!" * 50)
    input("\n按回车键退出...")
    sys.exit(1)
# ==========================================

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# ========== 你的 Poppler 路径 (请确保正确) ==========
# 建议：检查路径是否存在，不存在则报错
POPPLER_PATH = r"C:\poppler\Library\bin"
if not os.path.exists(POPPLER_PATH):
    print(f"❌ 警告：未找到 Poppler 路径: {POPPLER_PATH}")
    print("请确保已安装 Poppler 并配置正确路径。")
    input("按回车键退出...")
    sys.exit(1)
# =============================================

def word_to_image_pdf(input_file, output_file):
    temp_pdf = None
    try:
        # 步骤 1: 转换 Word 到 PDF
        logging.info(f"正在将 {os.path.basename(input_file)} 转换为中间 PDF...")
        # 创建临时文件，使用 delete=False 防止权限问题，手动删除
        temp_pdf_obj = tempfile.NamedTemporaryFile(suffix=".pdf", delete=False)
        temp_pdf = temp_pdf_obj.name
        temp_pdf_obj.close() # 关闭文件句柄，让 docx2pdf 去写入

        convert(input_file, temp_pdf)

        # 步骤 2: 转换 PDF 到图片
        logging.info("正在将 PDF 转换为图片序列...")
        images = convert_from_path(temp_pdf, poppler_path=POPPLER_PATH)

        if not images:
            raise Exception("PDF 转图片失败，未生成任何图片。")

        # 步骤 3: 保存图片为 PDF
        logging.info(f"正在合成最终 PDF: {output_file}")
        images[0].save(
            output_file, "PDF", resolution=100.0, save_all=True, append_images=images[1:]
        )

        logging.info("✅ 转换成功!")
        
    except Exception as e:
        logging.error(f"转换失败: {str(e)}")
        # 抛出异常以便主函数捕获
        raise e
    finally:
        # 清理临时文件 (即使报错也要清理)
        if temp_pdf and os.path.exists(temp_pdf):
            try:
                os.unlink(temp_pdf)
            except:
                pass

def main():
    try:
        # 获取当前脚本所在目录
        current_dir = os.path.dirname(os.path.abspath(__file__))
        
        # 列出当前目录下的所有 .docx 文件
        # 排除以 ~$ 开头的 Word 临时锁文件
        docx_files = [f for f in os.listdir(current_dir) if f.endswith('.docx') and not f.startswith('~$')]
        
        if not docx_files:
            print("\n❌ 当前目录下没有找到 .docx 文件。")
            return

        print("\n" + "="*40)
        print("   Word 转 图片PDF 工具 (防编辑版)")
        print("="*40)
        print("请选择要转换的文件：")
        for i, file in enumerate(docx_files, 1):
            print(f"{i}. {file}")

        choice = input("\n请输入文件编号: ")
        
        choice = int(choice)
        if choice < 1 or choice > len(docx_files):
            raise ValueError
            
        input_file = os.path.join(current_dir, docx_files[choice-1])
        # 输出文件名加上 _safe 后缀
        output_file = os.path.splitext(input_file)[0] + "_safe.pdf"
        
        word_to_image_pdf(input_file, output_file)
        print(f"\n🎉 搞定！文件已保存为: \n{output_file}")
        
    except ValueError:
        print("❌ 无效的选择，请输入正确的数字编号。")
    except Exception as e:
        print(f"\n❌ 发生未预期的错误: {str(e)}")
    
    # 最后这一行确保窗口不关闭
    print("\n" + "-"*30)
    input("按回车键退出程序...")

if __name__ == "__main__":
    main()