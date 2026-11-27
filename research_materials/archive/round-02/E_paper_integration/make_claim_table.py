#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate claim_evidence_table.md from claims.py (same source as status_ledger.csv)."""

import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from claims import CLAIMS  # noqa: E402

GROUP_TITLES = {
    "A1": ("A1 — 固定点、可行泛函与梯度结构", "Task A / A1；对应 D1"),
    "A2": ("A2 — Theorem 3 的 $\\tau=0$ 端点", "Task A / A2；对应 D1"),
    "A3": ("A3 — 持续激励（PE-1…PE-6）", "Task A / A3 与 Task D；对应 D1、D5"),
    "A4": ("A4 — Eq. (7) 的对角排除", "Task A / A4；对应 D1"),
    "B": ("B — Corollary 2 的精确构造与层数语义", "Task B；对应 D2"),
    "C": ("C — 两套预算、缺口与假设修补", "Task C；对应 D3"),
    "D": ("D — 分离定理与 Fig. 1（原 Fig. 12）", "Round 01 Task B；对应 R01-B，D4 未复核"),
    "X": ("X — 跨任务与首创性", "—"),
}

STATUS_ZH = {
    "proved": "proved",
    "proved_with_H3": "proved_with_H3",
    "conditional": "conditional",
    "refuted": "refuted",
    "refuted_as_stated": "refuted_as_stated",
    "unverified": "unverified",
    "definition": "定义",
}

DECISION_ZH = {
    "main": "正文",
    "appendix": "附录",
    "footnote": "脚注/Remark",
    "excluded": "不写入",
    "open": "暂留",
}

D4_FIXES = [
    ("S1", "高", "`L̄` 在 D2（row-softmax）与 D3（归一化轨迹 S）中指不同对象；`Δ` 双重含义；`D1–D6` 与交付物编号冲突；`C-P6`/`C-T3` 与 R01 同名",
     "轨迹 S 权重改记 `L^{(S)}`，`L̄` 只留给 row-softmax；角度增量 `Δ_ang`、预算缺口 `Δ_bud`；PE 定义改 PE-1…PE-6；R02 标签加 `R02-` 或整条废弃（见 notation_map.md）",
     "notation_map.md §1–§3；本表 D6-16 备注；paper_candidates.tex §4 定义"),
    ("S2", "高", "A1-P2 的 Φ=½‖Av−B_Aŷ‖² 对任意可逆 A 成立，是**同义反复**，不得当作贡献；R1/R3 的 `refuted` 定级过强",
     "Φ 降级为 Remark（D6-03，decision=footnote），正文只写二分句；R1/R3 改标 `refuted_as_stated`（D6-08/D6-09）；实质结论改为 D6-04（无固定内积下的梯度流）",
     "D6-03、D6-04、D6-08、D6-09；tex §2；§8 表第 1–3 行"),
    ("S3", "中", "B-P16 对原稿句标 `proved`；“欠三个显式假设”表述不准",
     "B-P16 → `conditional`（D6-38）；定理重写为 D6-37，X1–X3 进入假设；措辞改为“三条件以形容词/上标隐含”",
     "D6-37、D6-38；tex Theorem 6.1 与 Remark 6.5"),
    ("S4", "中", "D3 把“陈述缺假设”写成“定理为假”",
     "C-P3 拆为 `refuted_as_stated` / `proved_with_H3`（D6-51 与 D6-47）；正文只写“补上 y_t=W_gφ_t 后成立”",
     "D6-47、D6-51；tex Remark 5.6"),
    ("S5", "中", "A3 声称六个 PE 定义但只有 PE-1…PE-4 被分离；PE-5 在两端都没有定理；PE-5 的范数未固定",
     "PE-5 固定为谱范数；由 Task D 的 T1 补上 PE-3 ⇒ PE-5（任意 m），反向 PE-5 ⇒ PE-3 标 `unverified`（D6-28）",
     "D6-16、D6-25、D6-28；tex §4"),
    ("S6", "中", "D2 `H1` 在 T=160 误差 2.5e7 仍记 PASS",
     "本包不引用 `H1` 的大 T 数值；凡有限层精确性只用 sympy/Fraction 的精确检查（E09）与 D4 RC-11",
     "check_claims.py E09；D6-36、D6-40 的 Checks 列"),
    ("S7", "低", "A4-P5 “空洞地成立”措辞错误",
     "改为“退化为 0=‖r_T‖，在 r_T≠0 时为假”（D6-35）",
     "D6-35"),
    ("S8", "低", "A1-P6 量词应为 v≠v*",
     "D6-05 量词已收紧",
     "D6-05"),
    ("S9", "低", "D3 `results.json` 把 C-P1 整条记 `conditional`",
     "D6-50 拆成三部分（等式 proved / 周期轨道 proved / 一般轨道 conditional）",
     "D6-50"),
    ("S10", "低", "D2 `results.json` 无命题级状态表",
     "本包 `status_ledger.csv` 为全部 60 条提供机器可读状态，D2 的 B-P1…B-P18 全部映射到 D6-37…D6-46",
     "status_ledger.csv"),
    ("X-01…X-06", "高/中/低", "跨任务记号与 τ=0 措辞不一致",
     "X-01→notation_map §2；X-02→§3；X-03→§2；X-04→§4；X-05→§5；X-06→D6-45 与 tex Remark 3.3",
     "notation_map.md；D6-14、D6-45"),
]


def md_escape(s):
    # ASCII || is a norm bracket: render it as the Unicode double bar so that no table
    # separator is involved.  Remaining single pipes are escaped for the table.
    return s.replace("||", "\u2016").replace("|", "\\|")


def status_cell(r):
    s = STATUS_ZH.get(r["status"], r["status"])
    if r["status"] == "proved" and r["decision"] == "main":
        return f"**{s}**"
    return s


def main():
    n = len(CLAIMS)
    cnt = Counter(r["status"] for r in CLAIMS)
    dec = Counter(r["decision"] for r in CLAIMS)
    out = []
    A = out.append

    A("# D6 · Claim–Evidence 对照表")
    A("")
    A("> 交付物 D6（Task E：论文候选命题、证明、图注与 Claim–Evidence 对照表）。")
    A("> 本文件由 `make_claim_table.py` 从 `claims.py` 生成，与 `status_ledger.csv`、`claims.json` 同源，")
    A("> 因此三者的状态不可能互相漂移。命题的**完整陈述与证明**在 `paper_candidates.tex`；")
    A("> 本表只给压缩陈述与定位。")
    A("")
    A("## 0 状态词与三条读法")
    A("")
    A("状态词只有五个（SPEC L9），另加一个非状态词 `定义`：")
    A("")
    A("| 状态 | 含义 | 本包中的处置 |")
    A("|---|---|---|")
    A("| `proved` | 陈述含全部假设，证明完整 | 可进正文或附录 |")
    A("| `proved_with_H3` | 补上缺失假设（exact realizability）后为真 | 只以修补版出现，原句记 `refuted_as_stated` |")
    A("| `conditional` | 仅在原句未携带的假设下成立 | 必须重述为定理，不得原样引用 |")
    A("| `refuted_as_stated` | 原句为假；已给修正版 | 不写入；修正版另立编号 |")
    A("| `refuted` | 命题为假（通常是 R01 的某句） | 不写入；作为“已修正”记录 |")
    A("| `unverified` | 本轮既无证明也无反例 | 只进 `open_questions.md` |")
    A("")
    A("三条读法：")
    A("")
    A("1. **状态不继承。** D4 明确说“平台把 D1/D2/D3 标为 verified 只说明交付与日志一致，不说明定理正确”。")
    A("   本表每条的 `status` 都是按 D4 的逐条复核（`REVIEW_MATRIX.csv`）重定的；D4 标 `需修正` 的 14 条全部改过。")
    A("2. **`decision` 与 `status` 是两件事。** 一条命题可以是真的（`proved`）却决定不写（`excluded`），")
    A("   例如 Φ_CKD 的同义反复（D6-03 写入脚注，D6-06 整条不写）。")
    A("3. **证据必须落到文件与节。** `proof_location` 列给交付物 + 文件 + 节；`verification_script` 列给脚本 + 检查 ID。")
    A("   脚本只提供代数见证，全称命题由证明承担（D4 §5）。")
    A("")
    A("## 1 D4 复核意见的落实清单")
    A("")
    A("D4 的 10 个问题簇（S1–S10）与 6 条跨任务项（X-01…X-06）在本包中的落点如下。")
    A("**凡 D4 与 D1/D2/D3 冲突处，一律以 D4 为准**，并在下表的“处置”列写明改成了什么。")
    A("")
    A("| D4 编号 | 级别 | 问题 | 本包处置 | 落点 |")
    A("|---|---|---|---|---|")
    for sid, sev, prob, fix, where in D4_FIXES:
        A(f"| {sid} | {sev} | {md_escape(prob)} | {md_escape(fix)} | {md_escape(where)} |")
    A("")
    A("## 2 主表")
    A("")
    A("列说明：**状态**见 §0；**位置**是论文位置（正文 / 附录 / 脚注 / 不写入 / 暂留）；")
    A("**D4** 是 D4 的逐条判定（`confirm` 确认、`needs-fix-fixed` 需修正且已改、`corrected` 已更正、")
    A("`not-reviewed` 未复核、`n/a` 不适用）。")
    A("")

    for g in ("A1", "A2", "A3", "A4", "B", "C", "D", "X"):
        rows = [r for r in CLAIMS if r["group"] == g]
        if not rows:
            continue
        title, sub = GROUP_TITLES[g]
        A(f"### 2.{'A1 A2 A3 A4 B C D X'.split().index(g)+1} {title}")
        A("")
        A(f"*{sub}*")
        A("")
        A("| 编号 | 命题（压缩） | 假设 | 状态 | 证据（文件 · 定理/节） | 验证脚本 / 检查 | 位置 | D4 |")
        A("|---|---|---|---|---|---|---|---|")
        for r in rows:
            lab = f"`{r['label']}`" if r["label"] else "—"
            A("| {id} | {st} <br><sub>{lab}</sub> | {asm} | {status} | {ev} | {ver} | {dec} | {d4} |".format(
                id=r["id"], st=md_escape(r["statement"]), lab=lab, asm=md_escape(r["assume"]),
                status=status_cell(r), ev=md_escape(r["evidence"]), ver=md_escape(r["verify"]),
                dec=DECISION_ZH.get(r["decision"], r["decision"]), d4=r["d4"]))
        A("")

    A("## 3 统计")
    A("")
    A(f"共 **{n}** 条。按状态：")
    A("")
    A("| 状态 | 条数 |")
    A("|---|---|")
    for k, v in sorted(cnt.items(), key=lambda kv: -kv[1]):
        A(f"| `{k}` | {v} |")
    A("")
    A("按论文位置：")
    A("")
    A("| 位置 | 条数 |")
    A("|---|---|")
    for k in ("main", "appendix", "footnote", "excluded", "open"):
        A(f"| {DECISION_ZH[k]} | {dec.get(k, 0)} |")
    A("")
    A("**进正文的 `proved` 命题共 %d 条**：%s。" % (
        sum(1 for r in CLAIMS if r["status"] == "proved" and r["decision"] == "main"),
        "、".join(r["id"] for r in CLAIMS if r["status"] == "proved" and r["decision"] == "main")))
    A("")
    A("## 4 不可写入正文的清单（摘要）")
    A("")
    A("完整清单与替换句见 `paper_candidates.tex` 第 8 节表 2。这里只列“为什么不能写”的一句话版本：")
    A("")
    A("| 不能写 | 一句话理由 | 对应条目 |")
    A("|---|---|---|")
    NOPE = [
        ("CKD 最小化 Φ_CKD / 有最小二乘目标", "对任意可逆 A 都成立，且在极小点恒为 0，与核、特征、预算无关", "D6-03"),
        ("只有对称 A 才有凸目标", "AᵀA≻0 与对称性无关（R01 的实质错误）", "D6-07"),
        ("CKD 绝不最优化 / 固定点不最小化任何损失", "只在字面全称量词下为假；实质问题是梯度结构", "D6-08、D6-09"),
        ("A₁∝A₂ ⟺ Q∈{±I}（不加 τ≠0）", "τ=0 时 A₁≡0，谓词失去内容", "D6-12、D6-13"),
        ("协方差 PE ⇒ 恢复 / 经典 PE 不足", "前者假；后者对滑窗 PE 为假（滑窗 PE 充分）", "D6-24、D6-25"),
        ("PE 是恢复的必要条件", "分块轨道已否证", "D6-29"),
        ("每窗满秩就够了", "log t 轨道每窗满秩但不恢复", "D6-30"),
        ("预算给速率 / 统一速率 / 几何加速收敛", "对每个 β>0 有 t^{−β/2} 的实例", "D6-52"),
        ("Theorem 3 蕴含算子恢复", "缺口可正而 r_t→0", "D6-50"),
        ("两套预算差一个 s² 因子（可直接互换）", "两条不同序列，L=(L^{(S)})^{s²}", "D6-49"),
        ("原稿 Eq.(7) 漏项 / 原稿 thm:budget 是错定理", "错在 R01-C 的矩阵化与假设表，不在原稿", "D6-01、D6-51"),
        ("单一固定深度 Transformer 实现 Corollary 2", "B-P15 已否证；结论是网络族", "D6-40"),
        ("row-softmax 也在 T 层精确终止", "(I−L̄) 不幂零，2×2 误差 −c³u/(1+c)²", "D6-39"),
        ("τ=0 可由连续性含动力学一起延拓", "轨道按奇偶解耦", "D6-14"),
        ("9/7 与 0.4871 是同一现象", "不同轨道、不同归一化、伴随矩阵不相似", "D6-58"),
        ("本文首创 / 首次", "本轮未做系统文献比对", "D6-60"),
    ]
    for a, b, c in NOPE:
        A(f"| {md_escape(a)} | {md_escape(b)} | {c} |")
    A("")
    A("## 5 复现")
    A("")
    A("```bash")
    A("cd results/E_paper_integration")
    A("python3 -I check_claims.py             # 20 项独立检查（精确有理/符号 + 反例）")
    A("python3 -I make_figure.py              # Fig. 1 数据与 PDF（精确有理算术）")
    A("python3 build_paper_candidates.py      # 重建 ledger + 图 + 检查 + 两次 pdflatex")
    A("pdflatex paper_candidates.tex && pdflatex paper_candidates.tex")
    A("```")
    A("")
    A("上游脚本（只读输入，未改动）：`check_corrections.py`（D1，50/50）、`check_heads.py`（D2，45/45）、")
    A("`check_scale.py`（D3，50/50）、`review_checks.py`（D4，19/19）、`check_windows.py`（D5）。")
    A("")
    A("## 6 已知缺口")
    A("")
    A("`unverified` / `conditional` 条目共 %d 条，全部进入 `open_questions.md`：" %
      (cnt.get("unverified", 0) + cnt.get("conditional", 0)))
    A("")
    for r in CLAIMS:
        if r["status"] in ("unverified", "conditional"):
            A(f"- **{r['id']}** {r['title']} — {r['statement']}")
    A("")
    A("另有一条 R01 内部不一致（D6-59：T5 的中间常数 B₁ 差一个 √2）不影响任何写入的句子，")
    A("见 `open_questions.md` Q-8。")
    A("")

    path = os.path.join(HERE, "claim_evidence_table.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))
    print(f"wrote {path} ({len(out)} lines, {n} claims)")


if __name__ == "__main__":
    main()
