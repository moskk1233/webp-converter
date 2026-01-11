import argparse
from pathlib import Path
from PIL import Image
import logging
from typing import Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class Converter:
    def __init__(self, quality = 80):
        self.quality = quality
        self.supported_extension = {'.png', '.jpg', '.jpeg'}

    def convert_file(self, input_path: Path, output_path: Optional[Path] = None):
        if output_path is None:
            # ใช้ input_stem เพราะว่าต้องการตัด file extension ออก
            output_path = f'{input_path.stem}-optimized.webp'
        
        with Image.open(input_path) as img:
            img.save(f'{output_path}', 'webp', quality=self.quality)

        logger.info(f'Success {input_path.name} -> {output_path.name}')

        return True
    
    def convery_directory(self, input_dir: Path, output_dir: Optional[Path] = None):
        if output_dir and not output_dir.exists():
            output_dir.mkdir(parents=True, exist_ok=True)

        count = 0
        for file_path in input_dir.iterdir():
            if file_path.suffix.lower() in self.supported_extension:
                target_path = None
                if output_dir:
                    target_path = output_dir / f'{file_path.stem}-optimized.webp'

                if self.convert_file(file_path, target_path):
                    count += 1
                
        return count
    
class CLIApp:
    def __init__(self):
        self.parser = argparse.ArgumentParser(
            description='Python WebP Converter'
        )
        self._setup_arguments()

    def _setup_arguments(self):
        self.parser.add_argument('input', type=str, help='Input file or directory path')
        self.parser.add_argument('-o', '--output', type=str, help='Output file or directory path')
        self.parser.add_argument('-q', '--quality', type=int, default=80, help='WebP quality (0 - 100), default is 80')
    
    def run(self):
        args = self.parser.parse_args()

        input_path = Path(args.input)
        output_path = Path(args.output) if args.output else None

        if not input_path.exists():
            logger.error(f'Error occured: Input path {input_path} does not exist')
            exit(1)
            
        converter = Converter(quality=args.quality)

        if input_path.is_file():
            logger.info(f'Processing directory: {input_path}...')
            converter.convert_file(input_path, output_path)
        elif input_path.is_dir():
            logger.info(f'Processing directory: {input_path}...')
            count = converter.convery_directory(input_path, output_path)
            logger.info(f'Batch processing complete. Converted {count} files')

if __name__ == '__main__':
    app = CLIApp()
    app.run()