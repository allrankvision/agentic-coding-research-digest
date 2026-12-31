# Agentic Coding Research Digest

[打开在线双语阅读器](https://allrankvision.github.io/agentic-coding-research-digest/)

A bilingual research digest on software-engineering agents, their runtimes, and the evidence behind reported results.

每天北京时间 09:00 后台检索，周三、周六发布双语精选，月末发布专题，完成来源、构建、测试和桌面／手机验证后自动发布。发布前合并本地与 main 归档；发布后核对线上完整日期、研究编号及阅读器内容，并同步本地阅读器。

Open or download `index.html` and double-click it in a browser. Research cards open with the authors’ figures. Click an embedded figure to inspect it at a larger size, or expand **Detailed results** for the evaluation setup and exact values. The edition picker, language switch, filters, embedded figures, and evidence tables work offline. Hosted previews and external sources need an internet connection. For a dated edition, append `?edition=YYYY-MM-DD`.

The first edition, December 11, 2026, covers five works from a 21-day opening scan. See [the published data](editions/2026-12-11.json) and [the discovery log](discovery/2026-12-11.json). Coverage was targeted; each published result was checked at its primary source.

Build and validate the reader with Python 3.9 or later.

```sh
python3 render_digest.py
python3 render_digest.py --check
python3 -m unittest discover -s tests
```

[WORKFLOW.md](WORKFLOW.md) defines the daily research, evidence, and publishing process. Send a title, alias, or primary link in the digest chat to nominate a work for [the watchlist](WATCHLIST.md).

Reader and validation code adapted from [Robotics Research Digest](https://github.com/allrankvision/robotics-research-digest/tree/d18bbde).
