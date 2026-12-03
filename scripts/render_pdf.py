"""Render local Markdown or LaTeX with the approved Chinese PDF layout."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


ASSETS = Path(__file__).resolve().parents[1] / "assets"


def find_pandoc():
    installed = shutil.which("pandoc")
    if installed:
        return installed
    codex_dir = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    portable = sorted((codex_dir / "tools" / "pandoc").glob("*/pandoc.exe"))
    if portable:
        return str(portable[-1])
    raise FileNotFoundError("Pandoc is required for Markdown. See https://pandoc.org/installing.html")


def run(command, cwd, env):
    process = subprocess.run(
        command, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8", errors="replace", check=False,
    )
    if process.returncode:
        raise RuntimeError(f"{Path(command[0]).name} failed:\n{process.stdout[-6000:]}")
    return process.stdout


def render(args, source, output, engine):
    env = os.environ.copy()
    # A trailing separator retains the TeX installation's default search paths.
    env["TEXINPUTS"] = os.pathsep.join(
        [ASSETS.as_posix(), env.get("TEXINPUTS", ""), ""]
    )
    with tempfile.TemporaryDirectory(prefix="academic-pdf-") as temp:
        pdf = Path(temp) / "document.pdf"
        if source.suffix.lower() == ".tex":
            command = [
                engine, "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode",
                "-file-line-error", f"-output-directory={temp}", "-jobname=document",
                str(source),
            ]
            run(command, source.parent, env)
            transcript = run(command, source.parent, env)
            if "Rerun to get" in transcript:
                transcript = run(command, source.parent, env)
        else:
            command = [
                find_pandoc(), "--from=markdown+bracketed_spans+native_spans",
                "--standalone", "--variable=documentclass:article", "--variable=indent:true",
                "--syntax-highlighting=none", f"--pdf-engine={engine}",
                "--pdf-engine-opt=-no-shell-escape",
                f"--include-in-header={ASSETS / 'pandoc-header.tex'}",
                f"--lua-filter={ASSETS / 'annotations.lua'}",
                f"--output={pdf}",
            ]
            if args.title:
                command.extend(["--metadata", f"title:{args.title}"])
            if args.number_sections:
                command.append("--number-sections")
            transcript = run([*command, str(source)], source.parent, env)

        for line in transcript.splitlines():
            if any(term in line for term in ("Missing character:", "Overfull ", "undefined references", "[WARNING]")):
                print(line)
        if not pdf.is_file() or pdf.stat().st_size == 0:
            raise RuntimeError("The conversion did not produce a PDF.")
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("wb" if args.force else "xb") as target, pdf.open("rb") as built:
            shutil.copyfileobj(built, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Local .md, .markdown, or .tex source")
    parser.add_argument("output", type=Path, help="Destination .pdf path")
    parser.add_argument("--title", help="Override the Markdown document title")
    parser.add_argument("--number-sections", action="store_true", help="Number Markdown sections")
    parser.add_argument("--force", action="store_true", help="Replace an existing destination")
    args = parser.parse_args()
    source, output = args.source.resolve(), args.output.resolve()

    if not source.is_file() or source.suffix.lower() not in {".md", ".markdown", ".tex"}:
        parser.error("Source must be an existing .md, .markdown, or .tex file.")
    if output.suffix.lower() != ".pdf":
        parser.error("Destination must end in .pdf.")
    if source.suffix.lower() == ".tex" and (args.title or args.number_sections):
        parser.error("--title and --number-sections apply to Markdown input.")
    if output.exists() and not args.force:
        parser.error("Destination already exists. Choose another path or use --force.")

    engine = shutil.which("xelatex")
    if not engine:
        parser.error("XeLaTeX must be installed and available on PATH.")
    try:
        render(args, source, output, engine)
    except (OSError, RuntimeError) as error:
        parser.exit(1, f"{error}\n")
    print(output)


if __name__ == "__main__":
    main()
