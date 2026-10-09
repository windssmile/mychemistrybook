# Review — Front Matter (`content/index.md`, `content/course-guide.md`)

- **Sources:** `content/index.md` (187 lines), `content/course-guide.md` (62 lines)

## Findings

1. **Leftover test section on the home page.** `index.md` ends with "## 一个公式渲染测试" (a formula-rendering test, lines 177–187). This is a development artefact. Remove it, or move it to a hidden test page.
   - Minor: the test formula writes K with a(H₂O) in the denominator. Elsewhere (e.g., 14.2 §6.1) the book merges water activity into K_b, so the convention is inconsistent.
2. **Stale progress text.** "当前进度" (current progress) says "8.1用于建立首个单元模板，现已开始按第0章至第18章的顺序撰写" (8.1 was used to build the first unit template; writing has now started from Chapter 0 to 18). It is followed by a 115-item all-checked list. Replace it with a compact table of contents and a one-line status.
3. **Study-time budget is inconsistent.**
   - `course-guide.md` states 160–200 h of core study.
   - The `estimated_study_time` values in the 115 unit and chapter-review files sum to **≈ 290–380 h**.
   - Typical units claim 180–360 min, against a blueprint of 75–100 min per unit noted in earlier chapter reviews.
   Fix either the unit estimates or the course-level claim. A two-semester first-year course cannot absorb 380 h of core self-study plus labs.
4. **Promised layers are not visible.** The course guide promises three layers: 核心 (core), 提高 (enhanced) and 进阶 (advanced). Units rarely mark which sections are enhanced or advanced. A consistent admonition style (e.g., `!!! tip "提高"`) would let students skip safely.
5. **Promised but absent elements:**
   - The guide asks students to "重画关键图" (redraw key figures), but the book contains **no figures**.
   - "实验学习指引" (laboratory guide) is said to be "独立设置" (separate), but no such section exists in the repository.
6. **Status signalling.** The note "完整首轮自学稿…仍将接受独立科学审校…图表/版权清理" (complete first self-study draft… still to undergo independent scientific review… figure/copyright clean-up) is honest. Chapter front matter, however, says `cross-reviewed`, while every unit table says "初稿完成" (first draft done). Use one consistent status vocabulary.
