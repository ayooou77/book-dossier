# 经纬脉络图 · 七套 SVG 范式（L2-b / 读后图谱）

本文档给 L2-b「经纬脉络」的六种体裁图（范式 1–6），以及硬科普/指导类专属的**重型四层图谱**（范式 7），各一套**细化到可复制**的 SVG 范式。
写页面时：判体裁 → 从这里复制对应 `<svg>` → 替换占位 `{{}}` → 保留 `.specimen` 容器与 `<p class="cap">`。

**共同纪律**（先读，再画）：

1. **一个页面只放一块图**。文学不配时间线，历史不配关系图。
2. **节点必须带文字**，不许只靠色块区分类别。
3. **连线要带语义**：`谁掌握什么信息` / `依据哪份材料` / `判断：是/否` / `可推出` / `无信息流动`。
4. **细化到底层**：不能只画「标题 + 副题」两层，要画到结论 / 证据 / 材料 / 判断分支这一层。
5. **判断与计数分开**：元信息小字 `.smeta` 交代哪几格是编者判断、哪几格是书里原话。
6. **读屏 aria-label** 一句话描述整图，不许写「论证链图」这种内部名。

---

## 通用节点与连线类名

| 类名 | 含义 | 样式 |
|---|---|---|
| `.snode.core` | 核心主张 / 主线 | 主色软底 + 主色描边 |
| `.snode` | 支路 / 中间结论 / 人物 | 白底 + 细线 |
| `.snode.key` | 关键节点（必须被记住的那格） | 白底 + 主色描边 |
| `.sleaf` | 叶子 / 子结论 / 子概念 | 更小更浅 |
| `.sev` | 证据框（实验名 + 证明了什么） | 虚线两行 |
| `.smeta` | 元信息小字（材料依据 / 判断口径） | 等宽 10px 灰 |
| `.sedge` | 实线连接 | 主色 30% |
| `.sedge.dir` | 带箭头（推导 / 导致） | 需 `<defs>` 里定义 `#arr` |
| `.sedge.weak` | 弱线（否定 / 互不知情） | 灰虚线 |
| `.sedgelabel` | 线上小字（关系语义） | 等宽 9.5px 灰 |

**箭头定义**（需要 `.sedge.dir` 时，放在 `<svg>` 开头）：

```svg
<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M0 0 L10 5 L0 10 z" fill="var(--primary)" opacity="0.6"/>
  </marker>
</defs>
```

---

## 范式 1 · 论证链（非虚构论述）

**层级**：核心主张 → 中间结论（带「凭什么」）→ 子结论（叶子）→ 证据（实验名 + 证明了什么）。

**画之前问**：画得出三层依赖吗？画不出就换「五条并列」——五条并列的框不是论证链。

```svg
<svg viewBox="0 0 680 470" role="img" aria-label="{{一句话描述}}">
  <defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--primary)" opacity="0.6"/></marker></defs>

  <g class="snode core">
    <rect x="230" y="20" width="220" height="60" rx="3"></rect>
    <text class="nm" x="340" y="44" text-anchor="middle">{{核心主张}}</text>
    <text x="340" y="62" text-anchor="middle">{{一句话补充}}</text>
  </g>

  <path class="sedge dir" d="M340 80 V108 M110 108 H570 M110 108 V130 M340 108 V130 M570 108 V130"></path>

  <g class="snode"><rect x="20" y="130" width="180" height="56" rx="3"></rect><text class="nm" x="110" y="152" text-anchor="middle">{{支路一}}</text><text x="110" y="170" text-anchor="middle">{{凭什么}}</text></g>
  <g class="snode key"><rect x="250" y="130" width="180" height="56" rx="3"></rect><text class="nm" x="340" y="152" text-anchor="middle">{{支路二 · 关键}}</text><text x="340" y="170" text-anchor="middle">{{凭什么}}</text></g>
  <g class="snode"><rect x="480" y="130" width="180" height="56" rx="3"></rect><text class="nm" x="570" y="152" text-anchor="middle">{{支路三}}</text><text x="570" y="170" text-anchor="middle">{{凭什么}}</text></g>

  <path class="sedge" d="M110 186 V216 M110 216 H220 M340 186 V216 M340 216 H220 M340 216 H460 M570 186 V216 M570 216 H460"></path>
  <text class="sedgelabel" x="160" y="212">{{可推出}}</text>
  <text class="sedgelabel" x="400" y="212">{{可推出}}</text>

  <g class="sleaf"><rect x="20" y="244" width="150" height="40" rx="3"></rect><text x="95" y="262" text-anchor="middle">{{子结论A}}</text><text x="95" y="276" text-anchor="middle">{{一句话}}</text></g>
  <g class="sleaf"><rect x="200" y="244" width="150" height="40" rx="3"></rect><text x="275" y="262" text-anchor="middle">{{子结论B}}</text><text x="275" y="276" text-anchor="middle">{{一句话}}</text></g>
  <g class="sleaf"><rect x="440" y="244" width="150" height="40" rx="3"></rect><text x="515" y="262" text-anchor="middle">{{子结论C}}</text><text x="515" y="276" text-anchor="middle">{{一句话}}</text></g>

  <path class="sedge" d="M95 284 V312 M275 284 V312 M515 284 V312"></path>
  <g class="sev"><rect x="20" y="316" width="180" height="54" rx="2"></rect><text class="nm" x="110" y="338" text-anchor="middle">{{证据名一}}</text><text x="110" y="356" text-anchor="middle">{{证明了什么}}</text></g>
  <g class="sev"><rect x="250" y="316" width="180" height="54" rx="2"></rect><text class="nm" x="340" y="338" text-anchor="middle">{{证据名二}}</text><text x="340" y="356" text-anchor="middle">{{证明了什么}}</text></g>
  <g class="sev"><rect x="480" y="316" width="180" height="54" rx="2"></rect><text class="nm" x="570" y="338" text-anchor="middle">{{证据名三}}</text><text x="570" y="356" text-anchor="middle">{{证明了什么}}</text></g>

  <text class="smeta" x="340" y="404" text-anchor="middle">{{位置口径：按全书结构，不按章节顺序}}</text>
  <text class="smeta" x="340" y="420" text-anchor="middle">{{哪几格是编者判断}}</text>
</svg>
```

---

## 范式 2 · 人物关系图（文学）

**核心**：节点=人物，连线标「谁掌握什么信息」，`.weak` 标「互不知情」。**不画「谁爱谁」**。

```svg
<svg viewBox="0 0 680 360" role="img" aria-label="{{一句话描述}}">
  <defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--primary)" opacity="0.6"/></marker></defs>

  <g class="snode core">
    <rect x="250" y="20" width="180" height="56" rx="3"></rect>
    <text class="nm" x="340" y="44" text-anchor="middle">{{主角}}</text>
    <text x="340" y="62" text-anchor="middle">{{知道/不知道什么}}</text>
  </g>

  <path class="sedge dir" d="M340 76 V108 M130 108 H550 M130 108 V136 M340 108 V136 M550 108 V136"></path>
  <text class="sedgelabel" x="150" y="124">{{谁把消息给了谁}}</text>

  <g class="snode"><rect x="30" y="136" width="180" height="56" rx="3"></rect><text class="nm" x="120" y="158" text-anchor="middle">{{人物B}}</text><text x="120" y="176" text-anchor="middle">{{掌握的信息}}</text></g>
  <g class="snode key"><rect x="250" y="136" width="180" height="56" rx="3"></rect><text class="nm" x="340" y="158" text-anchor="middle">{{人物C · 关键}}</text><text x="340" y="176" text-anchor="middle">{{只有他知道的真相}}</text></g>
  <g class="snode"><rect x="470" y="136" width="180" height="56" rx="3"></rect><text class="nm" x="560" y="158" text-anchor="middle">{{人物D}}</text><text x="560" y="176" text-anchor="middle">{{被隐瞒的信息}}</text></g>

  <!-- 互不知情 → 弱线 -->
  <path class="sedge weak" d="M210 192 C210 230 470 230 470 192"></path>
  <text class="sedgelabel" x="340" y="232">{{B 与 D 互不知情}}</text>

  <!-- 视角层：谁在讲故事 -->
  <path class="sedge" d="M340 192 V240"></path>
  <g class="sev"><rect x="250" y="240" width="180" height="54" rx="2"></rect><text class="nm" x="340" y="262" text-anchor="middle">叙事视角</text><text x="340" y="280" text-anchor="middle">{{第几人称 / 限制在哪}}</text></g>

  <text class="smeta" x="340" y="330" text-anchor="middle">{{视角控制是这本书的技法，不是八卦}}</text>
</svg>
```

---

## 范式 3 · 时间线（历史 / 传记）

**核心**：横向，只放「改变走向」的节点，每节点 `.smeta` 标「依据哪份材料 + 记录者立场」。

```svg
<svg viewBox="0 0 680 220" role="img" aria-label="{{一句话描述}}">
  <line x1="30" y1="110" x2="650" y2="110" class="sedge"></line>

  <g class="snode key">
    <rect x="30" y="30" width="150" height="60" rx="3"></rect>
    <text class="nm" x="105" y="52" text-anchor="middle">{{节点一 · 决定性}}</text>
    <text x="105" y="70" text-anchor="middle">{{发生了什么}}</text>
  </g>
  <g class="snode">
    <rect x="265" y="30" width="150" height="60" rx="3"></rect>
    <text class="nm" x="340" y="52" text-anchor="middle">{{节点二}}</text>
    <text x="340" y="70" text-anchor="middle">{{发生了什么}}</text>
  </g>
  <g class="snode">
    <rect x="500" y="30" width="150" height="60" rx="3"></rect>
    <text class="nm" x="575" y="52" text-anchor="middle">{{节点三}}</text>
    <text x="575" y="70" text-anchor="middle">{{发生了什么}}</text>
  </g>

  <text class="smeta" x="105" y="150">{{依据：哪份材料 / 记录者立场}}</text>
  <text class="smeta" x="340" y="150">{{依据：哪份材料 / 记录者立场}}</text>
  <text class="smeta" x="575" y="150">{{依据：哪份材料 / 记录者立场}}</text>

  <text class="smeta" x="340" y="200">{{为什么是这三个节点，而不是别的}}</text>
</svg>
```

---

## 范式 4 · 操作流程图（工具书）

**核心**：纵向 5–7 步，每步一个判断分支。节点用**动作动词**。

```svg
<svg viewBox="0 0 680 560" role="img" aria-label="{{一句话描述}}">
  <defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--primary)" opacity="0.6"/></marker></defs>

  <g class="snode core"><rect x="240" y="10" width="200" height="50" rx="3"></rect><text class="nm" x="340" y="40" text-anchor="middle">{{第 1 步 · 动作动词}}</text></g>
  <path class="sedge dir" d="M340 60 V80"></path>

  <g class="snode"><rect x="240" y="82" width="200" height="50" rx="3"></rect><text class="nm" x="340" y="106" text-anchor="middle">{{第 2 步 · 动作动词}}</text><text x="340" y="122" text-anchor="middle">{{判断标准}}</text></g>
  <path class="sedge dir" d="M340 132 V152"></path>
  <text class="sedgelabel" x="360" y="146">{{通过 →}}</text>

  <!-- 判断分叉 -->
  <path class="sedge" d="M340 152 V176"></path>
  <g class="snode key"><rect x="60" y="178" width="250" height="50" rx="3"></rect><text class="nm" x="185" y="202" text-anchor="middle">{{第 3 步 · 是 → 动作}}</text></g>
  <g class="snode"><rect x="370" y="178" width="250" height="50" rx="3"></rect><text class="nm" x="495" y="202" text-anchor="middle">{{第 3 步 · 否 → 动作}}</text></g>
  <text class="sedgelabel" x="200" y="170">{{是}}</text>
  <text class="sedgelabel" x="470" y="170">{{否}}</text>

  <path class="sedge dir" d="M185 228 V250 M495 228 V250"></path>
  <g class="snode"><rect x="60" y="252" width="560" height="50" rx="3"></rect><text class="nm" x="340" y="276" text-anchor="middle">{{第 4 步 · 动作动词}}</text><text x="340" y="292" text-anchor="middle">{{常见错误：写在这里}}</text></g>

  <text class="smeta" x="340" y="340">{{每一格都是「动作」不是「原则」；检查清单另列在流程图下方}}</text>
</svg>
```

配套**检查清单**（流程图下方，用 `.matrix` 或纯列表，可打勾）：

```html
<ul class="checklist">
  <li>☐ {{第 1 步的可打勾检查项}}</li>
  <li>☐ {{第 2 步的可打勾检查项}}</li>
</ul>
```

---

## 范式 5 · 概念谱系（哲学 / 思想）

**核心**：三列对照 —— 旧含义 / 本书含义 / 解决了什么 + 新困难。

```svg
<svg viewBox="0 0 680 300" role="img" aria-label="{{一句话描述}}">
  <defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="var(--primary)" opacity="0.6"/></marker></defs>

  <!-- 三列表头 -->
  <text class="smeta" x="110" y="24" text-anchor="middle">旧含义</text>
  <text class="smeta" x="340" y="24" text-anchor="middle">本书含义</text>
  <text class="smeta" x="570" y="24" text-anchor="middle">解决了什么 + 新困难</text>

  <g class="snode"><rect x="20" y="40" width="180" height="70" rx="3"></rect><text class="nm" x="110" y="64" text-anchor="middle">{{概念 · 常识里的意思}}</text><text x="110" y="82" text-anchor="middle">{{一句话}}</text></g>
  <path class="sedge dir" d="M200 75 H250"></path>
  <text class="sedgelabel" x="225" y="70">{{重新定义}}</text>
  <g class="snode key"><rect x="250" y="40" width="180" height="70" rx="3"></rect><text class="nm" x="340" y="64" text-anchor="middle">{{概念 · 本书的意思}}</text><text x="340" y="82" text-anchor="middle">{{一句话}}</text></g>
  <path class="sedge dir" d="M430 75 H480"></path>
  <text class="sedgelabel" x="455" y="70">{{由此}}</text>
  <g class="sev"><rect x="480" y="40" width="180" height="70" rx="2"></rect><text class="nm" x="570" y="64" text-anchor="middle">{{解决了什么}}</text><text x="570" y="82" text-anchor="middle">{{新困难是什么}}</text></g>

  <!-- 第二个概念（可复制多行） -->
  <g class="snode"><rect x="20" y="150" width="180" height="70" rx="3"></rect><text class="nm" x="110" y="174" text-anchor="middle">{{概念二 · 旧}}</text><text x="110" y="192" text-anchor="middle">{{一句话}}</text></g>
  <path class="sedge dir" d="M200 185 H250"></path>
  <g class="snode"><rect x="250" y="150" width="180" height="70" rx="3"></rect><text class="nm" x="340" y="174" text-anchor="middle">{{概念二 · 新}}</text><text x="340" y="192" text-anchor="middle">{{一句话}}</text></g>
  <path class="sedge dir" d="M430 185 H480"></path>
  <g class="sev"><rect x="480" y="150" width="180" height="70" rx="2"></rect><text class="nm" x="570" y="174" text-anchor="middle">{{解决了什么}}</text><text x="570" y="192" text-anchor="middle">{{新困难}}</text></g>

  <text class="smeta" x="340" y="270">{{这本书的核心动作，是把 N 个常用词重新定义了一遍}}</text>
</svg>
```

---

## 范式 6 · 案例库（商业）

**核心**：每案例五格 —— 公司 / 处境 / 做了什么 / 结果 / 可迁移。用 `.matrix` 表格比 SVG 更合适，但若要图形化用纵向卡片。

**推荐用表格**（直接复用 `.matrix`）：

```html
<div class="matrix-wrap">
  <table class="matrix">
    <thead><tr><th>公司</th><th>处境</th><th>做了什么</th><th>结果</th><th>可迁移</th></tr></thead>
    <tbody>
      <tr><td>{{A}}</td><td>{{困境}}</td><td>{{动作}}</td><td>{{结果}}</td><td>{{能偷的招}}</td></tr>
      <tr><td>{{B}}</td><td>{{困境}}</td><td>{{动作}}</td><td>{{结果}}</td><td>{{能偷的招}}</td></tr>
    </tbody>
  </table>
</div>
```

若坚持图形化（案例 ≤3 个时）：

```svg
<svg viewBox="0 0 680 300" role="img" aria-label="{{一句话描述}}">
  <g class="snode core"><rect x="250" y="10" width="180" height="50" rx="3"></rect><text class="nm" x="340" y="40" text-anchor="middle">{{共同结论}}</text></g>
  <path class="sedge" d="M340 60 V84 M130 84 H550 M130 84 V108 M340 84 V108 M550 84 V108"></path>
  <g class="snode"><rect x="30" y="108" width="180" height="70" rx="3"></rect><text class="nm" x="120" y="130" text-anchor="middle">{{案例 A · 公司}}</text><text x="120" y="148" text-anchor="middle">{{做了什么 → 结果}}</text><text x="120" y="164" text-anchor="middle">{{可迁移：{{}}}}</text></g>
  <g class="snode key"><rect x="250" y="108" width="180" height="70" rx="3"></rect><text class="nm" x="340" y="130" text-anchor="middle">{{案例 B · 公司}}</text><text x="340" y="148" text-anchor="middle">{{做了什么 → 结果}}</text><text x="340" y="164" text-anchor="middle">{{可迁移：{{}}}}</text></g>
  <g class="snode"><rect x="470" y="108" width="180" height="70" rx="3"></rect><text class="nm" x="560" y="130" text-anchor="middle">{{案例 C · 公司}}</text><text x="560" y="148" text-anchor="middle">{{做了什么 → 结果}}</text><text x="560" y="164" text-anchor="middle">{{可迁移：{{}}}}</text></g>
  <text class="smeta" x="340" y="240">{{每个案例的「处境」决定结论的适用边界}}</text>
</svg>
```

---

## 范式 7 · 重型四层图谱（硬科普 / 指导类专属）

**什么时候用**：书属于硬科普（科学/技术/认知原理）或指导方法论（商业/工具/实操）。文学、随笔、传记**不用**这套。

**与范式 1–6 的区别**：范式 1–6 是"让读者一眼看清全书怎么搭"的骨架图；范式 7 是**可当工具查的重型图谱**，要画到四层，能当 SOP / 决策底稿用。

### 布局先服从书的逻辑，再谈整齐

**最容易犯的错：把所有书都画成 3 列 × 4 层的对称方阵。** 那是把内容往格子里塞，不是画结构。

先判断这本书的**形状**，再选布局：

| 书的形状 | 布局 | 判据 |
|---|---|---|
| **链式**（A 导致 B，B 导致 C） | 纵向或横向的单链，支路长度可以不齐 | 因果单向、无回流 |
| **树式**（一个总命题分出若干独立支柱） | 非对称树：各支柱子节点数量**允许不等** | 支柱之间互不作用 |
| **闭环**（A → B → C → 回到 A） | **环形布局**，回流那一笔必须画出来并标「回路」 | 机制自我强化（《稀缺》就是典型） |
| **网络**（多对多、交叉影响） | 中心枢纽 + 放射，允许跨层斜连 | 存在双向作用 |

**四条硬性允许，破除僵化**：

1. **允许回流**：从末层画一条回到首层的箭头，标「回路：X 被放大」。没有回流线的闭环书 = 图是错的。
2. **允许支路不等**：一个支柱可以有 1 个子节点，另一个有 3 个。**不许为了对齐补空格子。**
3. **允许跨层连线**：不是所有线都必须相邻层，跨层影响直接画斜线或弧线。
4. **允许非对称**：节点宽度按文字长短定，不必等宽；位置按语义亲疏定，不必等距。

**唯一不让步的**：节点必须带文字、连线必须带语义、证据落虚线框、底部 `.smeta` 交代判断口径。

### 层级标准（至少四层，不许退化）

```
L1 总命题 / 核心问题
 ├─ L2 一级支柱 A ─┬─ L3 子机制 / 步骤 ─┬─ L4 实证 / 边界 / 误区
 │                 │                     └─ L4 ...
 │                 └─ L3 ...
 ├─ L2 一级支柱 B ─┬─ L3 ...（含 If-Then 分支）
 │                 └─ L3 ...（支路数量可与 A 不同）
 └─ L2 一级支柱 C ...
        ↺ 若书是闭环，从这里画回 L1（标「回路」）
```

**体裁差异化 L4 内容**：

| 类型 | L4 必标 |
|---|---|
| 硬科普 | 实验名 / 数据 / **前提假设** / **常见误读** |
| 指导/工具 | 输出标准 / **高频踩坑** / 例外条件（若不满足则…） |

### 四种布局的可复制骨架

**A. 闭环型（机制自我强化的书，如《稀缺》）**

```html
<svg viewBox="0 0 900 640">
  <!-- 首层在顶，末层在底，右侧绕行，左侧回流 -->
  <g class="snode core" data-node="l1"><rect x="330" y="24" width="240" height="56"/><text class="nm" ...>总命题</text></g>
  <g class="snode key"  data-node="l2a">…</g>   <!-- 右上 -->
  <g class="snode"      data-node="l2b">…</g>   <!-- 中枢 -->
  <g class="snode"      data-node="l2c">…</g>   <!-- 右中 -->
  <g class="snode key"  data-node="l3a">…</g>   <!-- 底部：闭环的转折点 -->
  <g class="sleaf"      data-node="l3b">…</g>   <!-- 左侧支路 -->
  <path class="sedge dir" data-edge="e31" d="M330 434 H305 V52 H328"/>  <!-- 回流 -->
  <text class="sedgelabel" transform="rotate(-90 296 240)">回路：稀缺被放大</text>
  <!-- 证据行放在最下方，用虚线短连线指上 -->
</svg>
```

**B. 树式（非对称）**：总命题在顶，各支柱水平排开，**宽度和子节点数按内容定**，不补齐。
**C. 链式**：单链纵排或横排，支路从链上斜出，长度不齐。
**D. 网络**：中心枢纽放中间，双向箭头，允许跨层弧线。

> 范式 7 的完整可复制代码（闭环型，带交互）见下方；树式/链式/网络只需按上表调整 `d` 路径与节点坐标，节点与连线类名不变。

### 配套 CSS 与交互（加进模板的组件层）

```css
/* 重型图谱容器 */
.deep-map{position:relative}
.map-tools{display:flex;gap:6px;justify-content:flex-end;margin-bottom:var(--s2);flex-wrap:wrap}
.map-tools button{font-family:var(--mono);font-size:11px;color:var(--ink-2);background:var(--surface);
  border:1px solid var(--line);border-radius:3px;padding:4px 10px;cursor:pointer;min-height:32px}
.map-tools button:hover{color:var(--primary);border-color:var(--primary)}
/* 画布：可缩放平移，overflow 兜底 */
.map-canvas{overflow:auto;border:1px solid var(--line);background:var(--surface);
  touch-action:pan-x pan-y;max-height:560px}
.map-canvas.is-full{position:fixed;inset:0;z-index:80;max-height:none;background:var(--bg);padding:var(--s6)}
.map-canvas svg{display:block;margin:0 auto;transition:transform var(--dur-2);
  transform-origin:0 0;min-width:640px}
/* 节点点击高亮：相关路径亮，其余淡 */
.deep-map[data-focus] .snode:not(.is-lit),
.deep-map[data-focus] .sleaf:not(.is-lit),
.deep-map[data-focus] .sev:not(.is-lit){opacity:.35}
.deep-map[data-focus] .snode.is-lit,
.deep-map[data-focus] .sleaf.is-lit,
.deep-map[data-focus] .sev.is-lit{opacity:1}
.deep-map[data-focus] .sedge{opacity:.15}
.deep-map[data-focus] .sedge.is-lit{opacity:1;stroke-opacity:.75}
/* 大纲视图 */
.map-outline pre{font-family:var(--mono);font-size:12px;line-height:1.9;white-space:pre-wrap;
  background:var(--surface);border:1px solid var(--line);padding:var(--s4);margin:0;overflow-x:auto}
```

**交互逻辑（原生 JS，挂在模板主脚本里）**：

- `zoom-in / zoom-out`：改 `.map-canvas svg` 的 `transform: scale(k)`，k 范围 0.8–2.4，步进 0.2。
- `reset`：k 归 1，`scrollLeft/scrollTop` 归 0。
- `full`：给 `.map-canvas` 切 `is-full` 类；再次点击退出。按 Esc 也退出。
- `outline`：切 `#mapOutline` 的 `hidden`，同时切 `aria-expanded`。
- **节点点击高亮**：给 `.deep-map` 设 `data-focus`，再给该节点与相邻（上下游）节点/连线加 `is-lit`。再点一次或点空白取消。

**交互四关**（与 design-system 一致）：键盘可达（Tab + Enter）、`aria-expanded` 同步、尊重 `prefers-reduced-motion`（缩放不做过渡）、触控命中区 ≥44px（按钮用 `min-height` 撑）。

**退化保护**：JS 不跑时，SVG 与大纲都必须完整可读——大纲默认不是 `hidden` 以外的唯一入口，而是可切换的补充视图；画布 `overflow:auto` 保证不裁切。

---

## caption 写法

**默认不写** `.specimen` 下方的 `<p class="cap">`。图要自解释：

- 节点带文字标签（不是光秃秃的框）
- 连线带语义（`.sedgelabel` 小字）
- 底部 `.smeta` 交代哪些是编者判断

只有图里某个符号确实需要一句话说明时才写，且 **≤30 字**。例：

> 虚线框为实验证据，实线为推导关系。

**不写**「这张图按谁掌握信息排……标关键的是谁……三线归并是编者判断」这类长解说——那是给制作者看的，读者看懂了图自然懂，看不懂说明图画得不够清楚，回去改图而不是补注释。
