import argparse
import hashlib
import io
import json
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def serialized_size(writer: PdfWriter) -> int:
    buffer = io.BytesIO()
    writer.write(buffer)
    return buffer.tell()


def main() -> None:
    parser = argparse.ArgumentParser(description="Split a PDF into MinerU-safe upload slices.")
    parser.add_argument("input_pdf", type=Path)
    parser.add_argument("output_dir", type=Path)
    parser.add_argument("--max-mb", type=float, default=8.0)
    args = parser.parse_args()

    source = args.input_pdf.resolve()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    limit = int(args.max_mb * 1024 * 1024)
    reader = PdfReader(str(source))
    chunks = []
    writer = PdfWriter()
    start = 1
    part = 1

    def flush(end: int) -> None:
        nonlocal writer, start, part
        target = output / f"{source.stem}_pages_{start:02d}_{end:02d}.pdf"
        with target.open("wb") as stream:
            writer.write(stream)
        chunks.append({"part": part, "source_pages": f"{start}-{end}", "path": str(target), "size_bytes": target.stat().st_size})
        part += 1
        start = end + 1
        writer = PdfWriter()

    for index, page in enumerate(reader.pages, start=1):
        writer.add_page(page)
        if serialized_size(writer) <= limit:
            continue
        writer.remove_page(len(writer.pages) - 1)
        if not writer.pages:
            raise RuntimeError(f"Page {index} alone exceeds the {args.max_mb} MB limit")
        flush(index - 1)
        writer.add_page(page)

    if writer.pages:
        flush(len(reader.pages))

    manifest = {"source_path": str(source), "source_sha256": sha256(source), "source_pages": len(reader.pages), "max_upload_bytes": limit, "chunks": chunks}
    manifest_path = output / f"{source.stem}_split_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("CHUNKS", len(chunks))
    print("MANIFEST", manifest_path)


if __name__ == "__main__":
    main()
