#!/usr/bin/env python3
"""
文档内嵌图片提取脚本
支持：PDF, DOCX, XLSX, PPTX

用法：
    python extract_images.py "文档路径" --output-dir "输出目录/"
    python extract_images.py "文档.docx" --output-dir "./"
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def extract_from_pdf(doc_path: str, output_dir: str) -> list[str]:
    """从 PDF 提取图片（使用 pdfimages）"""
    images = []
    prefix = os.path.join(output_dir, "pdf_image")

    # pdfimages -j 转为 JPEG 格式
    result = subprocess.run(
        ["pdfimages", "-j", str(doc_path), prefix],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(f"  [警告] pdfimages 失败: {result.stderr}", file=sys.stderr)

    # 收集提取的图片
    for f in Path(output_dir).glob("pdf_image-*"):
        images.append(str(f))

    return images


def extract_from_zip(doc_path: str, output_dir: str, media_pattern: str) -> list[str]:
    """从 ZIP 打包格式提取图片（DOCX/XLSX/PPTX）"""
    images = []
    media_dir = Path(output_dir) / "media"
    media_dir.mkdir(parents=True, exist_ok=True)

    # 解压 media 目录
    result = subprocess.run(
        ["unzip", "-o", str(doc_path), media_pattern, "-d", str(output_dir)],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(f"  [警告] unzip 失败: {result.stderr}", file=sys.stderr)

    # 收集提取的图片
    for f in media_dir.glob("*"):
        if f.suffix.lower() in [".jpg", ".jpeg", ".png", ".gif", ".bmp"]:
            images.append(str(f))

    return images


def extract_images(doc_path: str, output_dir: str) -> list[str]:
    """
    从文档中提取内嵌图片

    Args:
        doc_path: 文档路径
        output_dir: 输出目录

    Returns:
        提取的图片路径列表
    """
    doc_path = Path(doc_path)
    suffix = doc_path.suffix.lower()

    print(f"提取图片 from: {doc_path.name}")

    if suffix == ".pdf":
        return extract_from_pdf(str(doc_path), output_dir)
    elif suffix in [".docx", ".xlsx", ".pptx"]:
        # ZIP 打包格式，媒体文件在 word/media/、xl/media/、ppt/media/
        prefix = {
            ".docx": "word/media/",
            ".xlsx": "xl/media/",
            ".pptx": "ppt/media/",
        }[suffix]
        return extract_from_zip(str(doc_path), output_dir, prefix + "*")
    else:
        print(f"  [跳过] 不支持的格式: {suffix}")
        return []


def main():
    parser = argparse.ArgumentParser(description="从文档提取内嵌图片")
    parser.add_argument("doc_path", help="文档路径（PDF/DOCX/XLSX/PPTX）")
    parser.add_argument("--output-dir", "-o", default=".", help="输出目录（默认当前目录）")

    args = parser.parse_args()

    if not os.path.exists(args.doc_path):
        print(f"错误: 文件不存在: {args.doc_path}", file=sys.stderr)
        sys.exit(1)

    os.makedirs(args.output_dir, exist_ok=True)

    images = extract_images(args.doc_path, args.output_dir)

    print(f"\n提取完成: {len(images)} 张图片")
    for img in images:
        print(f"  - {img}")


if __name__ == "__main__":
    main()
