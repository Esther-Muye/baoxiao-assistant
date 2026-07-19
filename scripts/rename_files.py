#!/usr/bin/env python3
"""在原文件所在目录安全重命名报销凭证，不复制文件。"""

from __future__ import annotations

import argparse
import os
import re
from pathlib import Path


INVALID_FILENAME_CHARS = re.compile(r'[\\/:*?"<>|\x00-\x1f]')


def _clean_component(value: str, field: str) -> str:
    cleaned = INVALID_FILENAME_CHARS.sub("-", str(value)).strip(" .-")
    if not cleaned:
        raise ValueError(f"{field} 不能为空或仅包含文件名禁用字符")
    return cleaned


def _format_amount(amount: str) -> str:
    try:
        formatted = f"{float(amount):.2f}"
    except ValueError as exc:
        raise ValueError("金额必须是数字") from exc
    if float(amount) < 0:
        raise ValueError("金额不能为负数")
    return formatted.rstrip("0").rstrip(".")


def rename_file(
    src_path: str | Path,
    date: str,
    location: str,
    amount: str | float,
    file_type: str,
    ext: str | None = None,
    *,
    overwrite: bool = False,
) -> Path:
    """重命名文件并返回新路径；默认不覆盖已有目标文件。"""
    source = Path(src_path).expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError(f"找不到源文件：{source}")

    suffix = ext if ext is not None else source.suffix
    if suffix and not suffix.startswith("."):
        suffix = f".{suffix}"
    filename = "-".join(
        (
            _clean_component(date, "日期"),
            _clean_component(location, "地点"),
            _format_amount(str(amount)),
            _clean_component(file_type, "资料类型"),
        )
    ) + suffix
    destination = source.with_name(filename)

    if destination == source:
        return source
    if destination.exists() and not overwrite:
        raise FileExistsError(f"目标文件已存在，未重命名：{destination}")
    if destination.exists() and destination.is_dir():
        raise IsADirectoryError(f"目标路径是目录：{destination}")

    # os.replace only runs after explicit overwrite authorization; otherwise os.rename.
    if overwrite:
        os.replace(source, destination)
    else:
        os.rename(source, destination)
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description="在原路径直接重命名报销凭证，不复制文件")
    parser.add_argument("source", help="待重命名的原始文件")
    parser.add_argument("date", help="凭证日期，例如 20260410")
    parser.add_argument("location", help="地点")
    parser.add_argument("amount", help="金额")
    parser.add_argument("file_type", help="资料类型，例如 发票 或 水单")
    parser.add_argument("--ext", help="覆盖原始扩展名，例如 pdf")
    parser.add_argument("--overwrite", action="store_true", help="允许覆盖已有同名文件")
    args = parser.parse_args()
    print(rename_file(args.source, args.date, args.location, args.amount, args.file_type, args.ext, overwrite=args.overwrite))


if __name__ == "__main__":
    main()
