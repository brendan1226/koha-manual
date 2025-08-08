# This script was generated with the help of ChatGPT on 2025-08-06 by Caroline Cyr La Rose, Solution inLibro. The GPLv3 or later does not apply to this script.

import os
import re
import argparse
import sys
import argparse

def main():
    parser = argparse.ArgumentParser(
        description="Find unused images in Koha manual.",
        epilog="""
EXAMPLES:

  # Default: check all images, print unused only to terminal
  python3 find_unused_images.py

  # Verbose output (show referenced images too)
  python3 find_unused_images.py -v

  # Check only 'tools' subfolder
  python3 find_unused_images.py --subfolder tools

  # Check 'tools' subfolder, verbose output, write to file
  python3 find_unused_images.py --subfolder tools -v --output unused_tools_images.txt
        """,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument('--subfolder', type=str, default=None,
                        help='Analyze only a subfolder under source/images (e.g., "tools"). Default is entire images folder.')
    parser.add_argument('--output', type=str, default=None,
                        help='Write output to a file instead of printing to terminal.')
    parser.add_argument('-v', '--verbose', action='store_true',
                        help='Print detailed referenced image lists.')

    args = parser.parse_args()

def get_all_image_files(base_folder):
    image_files = []
    for root, _, files in os.walk(base_folder):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.svg')):
                full_path = os.path.join(root, file)
                image_files.append(os.path.normpath(full_path))
    return image_files

def get_base_name(path):
    # Remove language codes like .fr, .zh_Hant before extension
    return re.sub(r'\.[a-z]{2,}(_[A-Za-z]+)?(?=\.\w+$)', '', path)

def find_image_references_in_rst(rst_path):
    referenced = set()
    image_re = re.compile(r'image::\s+images/([^\s]+)')
    with open(rst_path, 'r', encoding='utf-8') as f:
        for line in f:
            match = image_re.search(line)
            if match:
                referenced.add(os.path.normpath(match.group(1)))
    return referenced

def main():
    parser = argparse.ArgumentParser(description="Find unused images in Koha manual.")
    parser.add_argument('--subfolder', type=str, default=None,
                        help='Analyze only a subfolder under source/images (e.g., "tools"). Default is entire images folder.')
    parser.add_argument('--output', type=str, default=None,
                        help='Write output to a file instead of printing to terminal.')
    parser.add_argument('-v', '--verbose', action='store_true',
                        help='Print detailed referenced image lists.')
    args = parser.parse_args()

    manual_source_dir = 'source'
    images_rst = os.path.join(manual_source_dir, 'images.rst')

    # Determine images folder to scan
    if args.subfolder:
        images_folder = os.path.join(manual_source_dir, 'images', args.subfolder)
    else:
        images_folder = os.path.join(manual_source_dir, 'images')

    # Check if folder exists
    if not os.path.isdir(images_folder):
        print(f"Error: Images folder does not exist: {images_folder}", file=sys.stderr)
        sys.exit(1)

    all_images = get_all_image_files(images_folder)
    referenced_images_relative = find_image_references_in_rst(images_rst)

    # Full paths of referenced images, relative to source/
    referenced_full_paths = {
        os.path.normpath(os.path.join(manual_source_dir, 'images', ref))
        for ref in referenced_images_relative
    }

    # If subfolder specified, filter referenced images accordingly
    if args.subfolder:
        referenced_full_paths = {p for p in referenced_full_paths if p.startswith(os.path.normpath(images_folder))}

    # Create base names for referenced and all images
    referenced_basenames = {get_base_name(p) for p in referenced_full_paths}
    all_image_basenames = {}
    for p in all_images:
        base = get_base_name(p)
        all_image_basenames.setdefault(base, []).append(p)

    # Separate used and unused images
    used_images = []
    unused_images = []
    for base, paths in all_image_basenames.items():
        if base in referenced_basenames:
            used_images.extend(paths)
        else:
            unused_images.extend(paths)

    # Prepare output lines
    output_lines = []

    if args.verbose:
        output_lines.append("🔍 All images referenced in images.rst:\n")
        for img in sorted(referenced_full_paths):
            output_lines.append(f" - {img}")
        output_lines.append("")

        output_lines.append("✅ Referenced base images in images.rst (filtered):\n")
        for img in sorted(used_images):
            output_lines.append(f" - {img}")
        output_lines.append("")

    output_lines.append(f"❌ Unused images in {images_folder}:\n")
    if unused_images:
        for img in sorted(unused_images):
            output_lines.append(f" - {img}")
    else:
        output_lines.append("None — all images are used or accounted for.")

    output_text = "\n".join(output_lines)

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(output_text)
        print(f"Output written to {args.output}")
    else:
        print(output_text)

if __name__ == "__main__":
    main()
