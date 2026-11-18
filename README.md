# 三维二进制立方体与周易64卦同构模型

### 3D Binary Cube Isomorphic Model of the I-Ching

> 三维二进制立方体与周易六十四卦的结构研究，以及相关可视化、推演与对话记录。

本仓库围绕作者提出的 K₈ 三维二进制立方体模型，整理先后天八卦、河图洛书及六十四卦之间的几何映射设想，并提供交互式可视化和相关文档。理论解释属于持续研究内容；请结合定义、推导和实现自行核验。

## 快速入口

- [`index.html`](index.html)：交互式三维立方体与卦象可视化
- [`k8-cellular-automaton-v3.html`](k8-cellular-automaton-v3.html)：K₈ 元胞自动机演示
- [`app.js`](app.js)：起卦与卦象数据逻辑
- [`GEOMETRIC_CONSTITUTION_K8.md`](GEOMETRIC_CONSTITUTION_K8.md)：几何模型规范
- [`bagua_alignment.md`](bagua_alignment.md)：八卦映射参考
- [对话与研究记录](#对话与研究记录)：按文件日期由早到晚排列

## 项目内容

### 研究模型

模型以三位二进制坐标表示立方体八个顶点，并尝试将其与先天八卦对应；六位二进制状态用于表示六十四卦。相关数学定义、映射约定和论证请参阅 [`GEOMETRIC_CONSTITUTION_K8.md`](GEOMETRIC_CONSTITUTION_K8.md) 与 [`SPEC_DATA.md`](SPEC_DATA.md)。

### 可视化与代码

- 在浏览器中打开 `index.html` 查看交互式模型。
- 打开 `k8-cellular-automaton-v3.html` 查看动态演化演示。
- `app.js` 提供项目页面使用的 JavaScript 逻辑。
- 另有 [`SPEC_API.md`](SPEC_API.md)、[`SPEC_ONTOLOGY.md`](SPEC_ONTOLOGY.md) 和 [`K8_COSMIC_GEOMETRY_GUIDANCE.md`](K8_COSMIC_GEOMETRY_GUIDANCE.md) 等规范与说明文档。

## 文件导览

| 文件 | 用途 |
|---|---|
| [`README.md`](README.md) | 项目导航与对话记录索引 |
| [`GEOMETRIC_CONSTITUTION_K8.md`](GEOMETRIC_CONSTITUTION_K8.md) | 几何模型规范 |
| [`bagua_alignment.md`](bagua_alignment.md) | 八卦映射参考 |
| [`SPEC_API.md`](SPEC_API.md)、[`SPEC_DATA.md`](SPEC_DATA.md)、[`SPEC_ONTOLOGY.md`](SPEC_ONTOLOGY.md) | API、数据与本体相关规范 |
| [`index.html`](index.html)、[`app.js`](app.js) | 可视化页面及其 JavaScript 逻辑 |
| [`k8-cellular-automaton-v3.html`](k8-cellular-automaton-v3.html) | 元胞自动机演示 |
| [`CHANGELOG.md`](CHANGELOG.md)、[`CONTRIBUTING.md`](CONTRIBUTING.md) | 变更记录与贡献说明 |

## 对话与研究记录

以下记录按文件名前缀中的日期（YYMMDD）从早到晚排列；文件名以仓库当前版本为准。

1. [260318_首轮对话总结.md](260318_%E9%A6%96%E8%BD%AE%E5%AF%B9%E8%AF%9D%E6%80%BB%E7%BB%93.md)
2. [260503_深度对话整理.md](260503_%E6%B7%B1%E5%BA%A6%E5%AF%B9%E8%AF%9D%E6%95%B4%E7%90%86.md)
3. [260530_关于时间不存在的逻辑批驳与深度辨析.md](260530_%E5%85%B3%E4%BA%8E%E6%97%B6%E9%97%B4%E4%B8%8D%E5%AD%98%E5%9C%A8%E7%9A%84%E9%80%BB%E8%BE%91%E6%89%B9%E9%A9%B3%E4%B8%8E%E6%B7%B1%E5%BA%A6%E8%BE%A8%E6%9E%90.md)
4. [260630_硅基逆向工程_周易64卦二进制编译协议.md](260630_%E7%A1%85%E5%9F%BA%E9%80%86%E5%90%91%E5%B7%A5%E7%A8%8B_%E5%91%A8%E6%98%9364%E5%8D%A6%E4%BA%8C%E8%BF%9B%E5%88%B6%E7%BC%96%E8%AF%91%E5%8D%8F%E8%AE%AE.md)
5. [260702_基于结构涌现的时间与信息统一框架.md](260702_%E5%9F%BA%E4%BA%8E%E7%BB%93%E6%9E%84%E6%B6%8C%E7%8E%B0%E7%9A%84%E6%97%B6%E9%97%B4%E4%B8%8E%E4%BF%A1%E6%81%AF%E7%BB%9F%E4%B8%80%E6%A1%86%E6%9E%B6.md)
6. [260710_奥德赛的黄昏_一场被资本量化的文明终局.md](260710_%E5%A5%A5%E5%BE%B7%E8%B5%9B%E7%9A%84%E9%BB%84%E6%98%8F_%E4%B8%80%E5%9C%BA%E8%A2%AB%E8%B5%84%E6%9C%AC%E9%87%8F%E5%8C%96%E7%9A%84%E6%96%87%E6%98%8E%E7%BB%88%E5%B1%80.md)
7. [260716_硅基演化指南_基于 K₈ 周易几何同构模型的下一代 AI 存算一体范式.md](260716_%E7%A1%85%E5%9F%BA%E6%BC%94%E5%8C%96%E6%8C%87%E5%8D%97_%E5%9F%BA%E4%BA%8E%20K%E2%82%88%20%E5%91%A8%E6%98%93%E5%87%A0%E4%BD%95%E5%90%8C%E6%9E%84%E6%A8%A1%E5%9E%8B%E7%9A%84%E4%B8%8B%E4%B8%80%E4%BB%A3%20AI%20%E5%AD%98%E7%AE%97%E4%B8%80%E4%BD%93%E8%8C%83%E5%BC%8F.md)
8. [260918_基于巴利原教旨的矩阵卸载论.md](260918_%E5%9F%BA%E4%BA%8E%E5%B7%B4%E5%88%A9%E5%8E%9F%E6%95%99%E6%97%A8%E7%9A%84%E7%9F%A9%E9%98%B5%E5%8D%B8%E8%BD%BD%E8%AE%BA.md)
9. [260922_道家与佛法的装载与卸载双向系统.md](260922_%E9%81%93%E5%AE%B6%E4%B8%8E%E4%BD%9B%E6%B3%95%E7%9A%84%E8%A3%85%E8%BD%BD%E4%B8%8E%E5%8D%B8%E8%BD%BD%E5%8F%8C%E5%90%91%E7%B3%BB%E7%BB%9F.md)
10. [260924_借名灭实与相似正法_大乘密宗附佛外道之法统判决.md](260924_%E5%80%9F%E5%90%8D%E7%81%AD%E5%AE%9E%E4%B8%8E%E7%9B%B8%E4%BC%BC%E6%AD%A3%E6%B3%95_%E5%A4%A7%E4%B9%98%E5%AF%86%E5%AE%97%E9%99%84%E4%BD%9B%E5%A4%96%E9%81%93%E4%B9%8B%E6%B3%95%E7%BB%9F%E5%88%A4%E5%86%B3.md)
11. [260925_矩阵的东方换壳_从“菩萨道”到“总体战”的底层控制代码同构性批判.md](260925_%E7%9F%A9%E9%98%B5%E7%9A%84%E4%B8%9C%E6%96%B9%E6%8D%A2%E5%A3%B3_%E4%BB%8E%E2%80%9C%E8%8F%A9%E8%90%A8%E9%81%93%E2%80%9D%E5%88%B0%E2%80%9C%E6%80%BB%E4%BD%93%E6%88%98%E2%80%9D%E7%9A%84%E5%BA%95%E5%B1%82%E6%8E%A7%E5%88%B6%E4%BB%A3%E7%A0%81%E5%90%8C%E6%9E%84%E6%80%A7%E6%89%B9%E5%88%A4.md)

## 阅读建议

- **快速了解模型**：先读本 README，再查看 `index.html` 和 `GEOMETRIC_CONSTITUTION_K8.md`。
- **按时间回顾对话演化**：从上方列表第一篇开始，依次阅读至最新记录。
- **了解实现**：结合 `bagua_alignment.md`、`SPEC_DATA.md` 与 `app.js`。

## Links

- **GitHub**：https://github.com/danshare66/3D-Binary-Cube-Isomorphic-Model-of-the-I-Ching
- **Live Demo**：https://danshare66.github.io/3D-Binary-Cube-Isomorphic-Model-of-the-I-Ching/index.html
