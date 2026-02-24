---
name: yinxiang-highlight-extractor
description: Extract highlighted text from Yinxiang (Evernote China) shared notes. Use when the user provides a Yinxiang note URL (https://app.yinxiang.com/fx/...) and wants to extract yellow-highlighted content from the note. Automatically appends extracted highlights to a designated markdown file.
---

# Yinxiang Highlight Extractor

## Overview

This skill extracts yellow-highlighted text from Yinxiang (Evernote China) shared notes and appends them to a markdown file. It uses Playwright to render the dynamic web page, access iframe content, and extract all highlighted text segments.

## Quick Start

When the user provides a Yinxiang note URL:

1. Confirm the output file path (default: `印象笔记highlight_正式/印象笔记高亮汇总.md`)
2. Run the extraction script
3. Report the results to the user

Example usage:

```bash
python3 scripts/extract_highlights.py "https://app.yinxiang.com/fx/98eb5955-ae76-446d-9c4f-a103480a3766" "印象笔记highlight_正式/印象笔记高亮汇总.md"
```

## Workflow

### 1. Receive URL

User provides a Yinxiang note URL in the format:
- `https://app.yinxiang.com/fx/[UUID]`

### 2. Verify Prerequisites

Check that Playwright is installed:

```bash
python3 -c "import playwright" 2>/dev/null || pip3 install playwright
playwright install chromium 2>/dev/null || echo "Chromium already installed"
```

If Playwright is not installed, install it before proceeding.

### 3. Run Extraction

Execute the script with the URL and output file path:

```bash
python3 scripts/extract_highlights.py "<URL>" "<output-file-path>"
```

The script will:
- Load the Yinxiang note in a headless browser
- Wait for the page to fully render
- Access the iframe containing the note content
- Find all elements with yellow background color
- Deduplicate overlapping text (parent vs child elements)
- Append results to the specified markdown file

### 4. Report Results

After extraction completes, inform the user:
- Number of highlights found
- Where the content was saved
- Any errors encountered

## Output Format

The script appends content to the markdown file in this format:

```markdown
## [Note Title]

> 提取时间：YYYY-MM-DD HH:MM:SS
> 来源：[URL](URL)
> 高亮数量：N

1. [First highlighted text]

2. [Second highlighted text]

...

---
```

## Error Handling

Common issues and solutions:

**Playwright not installed:**
- Install with: `pip3 install playwright && playwright install chromium`

**Timeout errors:**
- Yinxiang servers may be slow; the script uses a 30-second timeout
- If it fails, try running again

**No highlights found:**
- Verify the URL is a valid Yinxiang shared note link
- Check that the note actually contains yellow highlights
- The note may use a different highlight color not detected by the script

**iframe not found:**
- The page structure may have changed
- The script looks for iframe with ID `cepreview`

## Technical Details

### Detection Method

The script identifies highlighted text by checking computed background colors:
- `rgb(255, 250, 205)` - Primary Yinxiang highlight color (#FFFACD)
- `rgb(255, 255, 0)` - Pure yellow
- `rgb(255, 255, 153)` - Light yellow
- Any RGB color matching `rgb(255, 2XX, X)` pattern

### Deduplication

Parent elements containing highlighted children will have the same background color. The script deduplicates by:
- Comparing all extracted texts
- Removing parent text if a shorter child text is found
- Keeping only the most granular highlighted segments

This prevents duplicate entries like "A full paragraph" and "highlighted phrase" when only the phrase is actually highlighted within the paragraph.

## Resources

### scripts/extract_highlights.py

Python script using Playwright to extract highlights. Can be run standalone or called from Claude.

Run with `--help` for usage information (though the script currently doesn't implement --help flag, it's simple enough that the usage is: `python3 extract_highlights.py <URL> <output-file>`).
