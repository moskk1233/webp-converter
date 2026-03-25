#!/usr/bin/env python3

import argparse
from pathlib import Path
from PIL import Image
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger()

def convert_file(quality: int, input_path: Path, output_path: Path | None = None):
    if output_path is None:
        # ใช้ input_stem เพราะว่าต้องการตัด file extension ออก
        output_path = Path(f"{input_path.stem}-optimized.webp")
    
    with Image.open(input_path) as img:
        img.save(f'{output_path}', 'webp', quality=quality, optimize=True)

    logger.info(f'Success {input_path.name} -> {output_path}')

def convery_dir(quality: int, input_dir: Path, output_dir: Path | None = None):
    supported_extension = {'.png', '.jpg', '.jpeg'}
    
    if output_dir and not output_dir.exists():
            output_dir.mkdir(parents=True, exist_ok=True)

    count = 0
    for file_path in input_dir.iterdir():
        if file_path.suffix.lower() in supported_extension:
            target_path = None
            if output_dir:
                target_path = output_dir / f'{file_path.stem}-optimized.webp'

            if convert_file(quality, file_path, target_path):
                count += 1
            
    return count

if __name__ == "__main__":
    arg_parser = argparse.ArgumentParser(
        description="Python WebP Converter"
    )
    arg_parser.add_argument("input", type=str, help="Input file or directory Path")
    arg_parser.add_argument("-o", "--output", type=str, help="Output file or directory path")
    arg_parser.add_argument("-q", "--quality", type=str, default=80, help="WebP quality (0 - 100), default is 80")

    args = arg_parser.parse_args()

    quality = args.quality

    input_path = Path(args.input)
    output_path = Path(args.output) if args.output else None

    if not input_path.exists():
        logger.error(f'Error occured: Input path {input_path} does not exist')
        exit(1)

    if input_path.is_file():
        logger.info(f'Processing directory: {input_path}...')
        convert_file(quality, input_path, output_path)
    elif input_path.is_dir():
        logger.info(f'Processing directory: {input_path}...')
        count = convery_dir(quality, input_path, output_path)
        logger.info(f'Batch processing complete. Converted {count} files')