# 印象笔记高亮提取 Skill

自动提取印象笔记分享链接中的黄色高亮文字，并保存到 Markdown 文件。

## 功能特点

- ✅ 自动识别印象笔记分享链接
- ✅ 提取所有黄色高亮文字
- ✅ 按文章标题分组
- ✅ 带序号编号
- ✅ 自动追加到指定 MD 文件

## 安装

### 前置要求

- Python 3.7+
- Playwright

### 安装步骤

1. **下载 Skill 文件**
   ```bash
   # 下载 .skill 文件或克隆仓库
   git clone https://github.com/你的用户名/yinxiang-highlight-extractor.git
   ```

2. **安装到 Claude Code**
   ```bash
   # 如果是 .skill 文件
   cd ~/.claude/skills
   unzip /path/to/yinxiang-highlight-extractor.skill
   
   # 或者直接复制文件夹
   cp -r /path/to/yinxiang-highlight-extractor ~/.claude/skills/
   ```

3. **安装 Playwright**
   ```bash
   pip3 install playwright
   playwright install chromium
   ```

## 使用方法

在 Claude Code 中：

```bash
# 方法1：直接发送链接
https://app.yinxiang.com/fx/[UUID]

# 方法2：调用 Skill
/yinxiang-highlight-extractor
```

## 输出格式

```markdown
## [文章标题]

> 提取时间：2026-02-24 15:36:12
> 来源：[链接](链接)
> 高亮数量：10

1. 第一条高亮文字

2. 第二条高亮文字

---
```

## 技术细节

- 使用 Playwright 进行浏览器自动化
- 支持动态网页内容提取
- 自动处理 iframe 嵌套结构
- 智能去重（避免父子元素重复）

## 许可证

MIT

## 贡献

欢迎提交 Issue 和 Pull Request！
