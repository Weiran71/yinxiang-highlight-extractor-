#!/usr/bin/env python3
"""
从印象笔记分享链接中提取黄色高亮文字

用法:
    python3 extract_highlights.py <印象笔记URL> <输出MD文件路径>

示例:
    python3 extract_highlights.py "https://app.yinxiang.com/fx/..." "/path/to/output.md"
"""

import sys
from playwright.sync_api import sync_playwright
from datetime import datetime


def extract_highlights(url, output_file):
    """从印象笔记链接提取黄色高亮文字并追加到 MD 文件"""

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        print(f"正在访问: {url}")
        page.goto(url, wait_until='networkidle', timeout=30000)
        page.wait_for_timeout(3000)

        # 获取 iframe 并提取高亮内容
        frame = page.frame('cepreview')
        if not frame:
            print("❌ 无法找到笔记内容 iframe")
            browser.close()
            return False

        # 从 iframe 内部获取笔记标题
        note_title = frame.evaluate("""
            () => {
                // 尝试多种选择器获取标题
                const selectors = [
                    'h1',
                    '[class*="title"]',
                    '[id*="title"]',
                    'div[contenteditable="true"]',
                    '.note-title'
                ];

                for (const selector of selectors) {
                    const el = document.querySelector(selector);
                    if (el && el.innerText && el.innerText.trim()) {
                        return el.innerText.trim();
                    }
                }

                // 如果都找不到，返回第一个非空的标题级别元素
                const headings = document.querySelectorAll('h1, h2, h3');
                if (headings.length > 0) {
                    return headings[0].innerText.trim();
                }

                return '未命名笔记';
            }
        """)

        highlighted_data = frame.evaluate("""
            () => {
                const elements = document.querySelectorAll('*');
                const highlighted = [];

                elements.forEach(el => {
                    const style = window.getComputedStyle(el);
                    const bgColor = style.backgroundColor;

                    // 检查黄色背景
                    if (bgColor === 'rgb(255, 250, 205)' ||
                        bgColor === 'rgb(255, 255, 0)' ||
                        bgColor === 'rgb(255, 255, 153)' ||
                        bgColor.match(/rgb\\(255,\\s*2[0-9]{2},/)) {

                        const text = el.textContent || el.innerText;
                        if (text && text.trim() && text.trim().length > 2) {
                            highlighted.push({
                                text: text.trim(),
                                tag: el.tagName.toLowerCase()
                            });
                        }
                    }
                });

                return highlighted;
            }
        """)

        print(f"找到 {len(highlighted_data)} 个高亮元素")

        # 去重 - 保留最短的文本
        seen_texts = {}
        for item in highlighted_data:
            text = item['text']
            if text not in seen_texts:
                is_substring = False
                for existing_text in list(seen_texts.keys()):
                    if existing_text in text and existing_text != text:
                        is_substring = True
                        break
                    elif text in existing_text and text != existing_text:
                        del seen_texts[existing_text]
                        seen_texts[text] = item
                        is_substring = True
                        break

                if not is_substring:
                    seen_texts[text] = item

        unique_items = list(seen_texts.values())
        print(f"去重后剩余 {len(unique_items)} 个独特的高亮文本")

        # 追加到 MD 文件
        if unique_items:
            current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            with open(output_file, 'a', encoding='utf-8') as f:
                f.write(f'\n## {note_title}\n\n')
                f.write(f'> 提取时间：{current_time}\n')
                f.write(f'> 来源：[{url}]({url})\n')
                f.write(f'> 高亮数量：{len(unique_items)}\n\n')

                for i, item in enumerate(unique_items, 1):
                    f.write(f'{i}. {item["text"]}\n\n')

                f.write('---\n\n')

            print(f"✅ 成功追加 {len(unique_items)} 段高亮文本到: {output_file}")
            browser.close()
            return True
        else:
            print("❌ 未找到黄色高亮文本")
            browser.close()
            return False


if __name__ == '__main__':
    if len(sys.argv) != 3:
        print("用法: python3 extract_highlights.py <印象笔记URL> <输出MD文件路径>")
        sys.exit(1)

    url = sys.argv[1]
    output_file = sys.argv[2]

    success = extract_highlights(url, output_file)
    sys.exit(0 if success else 1)
