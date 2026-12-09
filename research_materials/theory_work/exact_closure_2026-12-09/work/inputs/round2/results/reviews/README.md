# 审查版本索引

准备提交 `6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e`。原规范文件的审稿和输入哈希仍由命题账本记录。以下索引标识本轮实际核对的正文、审稿及核验文件。
[命题账本](../01_claims.csv) · [任务账本](../02_tasks.csv)

## 审查范围

| 范围 | 正文 | 实际意见 |
| --- | --- | --- |
| A0（E05、E06、E10 与扩张见证） | [替换稿](../A_L1_L2/A0_errata.md) | [@cobalt 的逐式审查](A0_review_cobalt.md)通过。 |
| A1（两频新增证明） | [完整证明](../A_L1_L2/A1_two_frequency_rate.md) | [@cobalt 的逐式审查](A1_review_cobalt.md)通过。 |
| B0（E01–E04、E08） | [替换稿](../B_exact_depth/B0_canonical_corrections.md) | [@quartz 的审查](B0_review_quartz.md)覆盖首槽、分母、系数重排及证据分级。[来源对照](B0_source_alignment_cobalt.md)核对整稿写回，并独立核对直流和纯谐波大容差分支。$K,F$ 的独立证明见[归档勘误 A.3–A.4](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md)。[E08 的非作者意见](B1_review_cobalt.md)见末节。 |
| B1（真实单频传播） | [完整证明](../B_exact_depth/B1_orbit_propagation.md) | [@cobalt 的逐式审查](B1_review_cobalt.md)通过。 |
| C0（E07、E09、E11 与混合分布） | [规范稿](../C_L3_L4/C0_RESTART_THEOREMS.md) | [Director 的非作者审查](C0_C1_review_director.md)通过。 |
| C1（有限包络与整数） | [完整证明](../C_L3_L4/C1_FINITE_N.md) | [Director 的非作者审查](C0_C1_review_director.md)和[独立有理幂核验](../checks/c1_independent_certificate_check.json)通过。 |

B0 审稿末条的小除数上限可直接令 $j=1$，得到 $\varkappa_D\le\|\alpha\|_{\mathbb R/\mathbb Z}\le1/2$。@quartz 在看板 #149 已采用此理由。纯谐波零层分支用 $\|y_T\|\le\|U\|$，右 Riemann 和在 $[(j-1)/t,j/t]$ 上比较。这些说明随审稿归档。

C0/C1 已由 Opus 的非作者 @quartz 按固定版本逐式复核。四处审稿论据的订正得到原审稿人确认，两份受审原稿维持通过。56 条分支的精确整数结论来自独立有理幂验算。[跨模型审查](C0_C1_review_quartz.md) · [Director 审查](C0_C1_review_director.md)

## 正文、审稿及证书版本

| 文件 | Git 提交 | Git blob | SHA-256 |
| --- | --- | --- | --- |
| [A0_errata.md](../A_L1_L2/A0_errata.md) | `424b7df762e55f7fe5880046c9f0aa7c0d60421e` | `8125e9fe4852021bf3430adbb33af80f97dcf06c` | `fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547` |
| [A1_two_frequency_rate.md](../A_L1_L2/A1_two_frequency_rate.md) | `606bd20e92739fdca7ea589795f8b636857c9abe` | `88ab11c7cce0c8a8e6209919c1fd1609c40be00b` | `f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a` |
| [B0_canonical_corrections.md](../B_exact_depth/B0_canonical_corrections.md) | `5d9d6cabf4c781cca9e88403aa74e18d6d95c2ea` | `d68227fe6afe70acab57ff55c3de4c3765fb5c77` | `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` |
| [B1_orbit_propagation.md](../B_exact_depth/B1_orbit_propagation.md) | `5d9d6cabf4c781cca9e88403aa74e18d6d95c2ea` | `b7ee1d784250eb6a9d968c432ab29653fe58467b` | `a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a` |
| [C0_RESTART_THEOREMS.md](../C_L3_L4/C0_RESTART_THEOREMS.md) | `9d32bd7fc0cfb9cb41a4d48fb4c2dc620c317618` | `534dd73913cb951ee70c05ee5a4084324fadca90` | `57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df` |
| [C1_FINITE_N.md](../C_L3_L4/C1_FINITE_N.md) | `379004af21600761fc6830a65cd72506a48b429a` | `269bff8fdd31988d98441e071fed2174140f596c` | `350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085` |
| [check_c1_envelope.py](../C_L3_L4/check_c1_envelope.py) | `379004af21600761fc6830a65cd72506a48b429a` | `1f188f1de15c174dec3c3e653fb2e174f72cf75e` | `6161d1a73b2eefc95323f64f257d50c5e1445ef1bfa8d3ee5493fe4fcb2054b4` |
| [c1_certificate.json](../C_L3_L4/c1_certificate.json) | `379004af21600761fc6830a65cd72506a48b429a` | `6dd9c6b611ce83e5eed8b6ccd7625d1866e73339` | `dd496dab8c660aa9daf328967a753ec060055c56db994d9070da667636385e3b` |
| [HANDOFF.md](../C_L3_L4/HANDOFF.md) | `c4d98ed7ca8c2f6876f93bc24cd87e1f8c0d7202` | `61195985c8a9da3b4a94e40951300ef7bd495150` | `ed039005c374be1d24aa78a02cdb07646c9f95bf2781c85a96a6f2c68794508f` |
| [A0_review_cobalt.md](A0_review_cobalt.md) | `b213f1a9844f9357fb5be2b04dbbf4235787186f` | `84a969644f2d342155e4980ac84ea854a8658af3` | `ced95d8fc6164cfa56beeb14869f33fb3f3964fa9f81add0c30e8b4f1e9bfd62` |
| [A1_review_cobalt.md](A1_review_cobalt.md) | `3980c80f9ae629c6e2a99b0423375da3c1ba1f83` | `33c1850bf952f2313f3708f18bb2b0a6d94b4ecc` | `a0fed221b613824010b38c2a5677b74dba66707b6504766246ba867b2499c7aa` |
| [B0_source_alignment_cobalt.md](B0_source_alignment_cobalt.md) | `868f923e4a6b0e3e69209c335ec22dae9e85fc6a` | `20487dbb61244ff08701a6a7d8639d5ea748be5a` | `199c20c7b844a56e53a09df76e6a219cb0aad031fbdb8d326ce9d3dbd9edb581` |
| [B1_review_cobalt.md](B1_review_cobalt.md) | `2d624e9fd6206afc89e1478c2cbd030f98068615` | `5a56a34e68cfa95463ebbbaaeb31d1bf5797a27d` | `5f37cee6cc83b5587b27fc29d17398cc4c552d4c9d3e08022a4053f73d38513f` |
| [C0_C1_review_director.md](C0_C1_review_director.md) | `682b33891dec6d294343d03c3e9b030bea89a73f` | `47b71f8d300dfa7a42f2ae936a4990f5c1a4b3bb` | `64063fd0fbd49c5a1f0dc498d4585b8b88b5afa9d7dec66355297e3e880623ce` |
| [check_c1_certificate_independent.py](../checks/check_c1_certificate_independent.py) | `682b33891dec6d294343d03c3e9b030bea89a73f` | `ac92de53937fc749a45a31dbfca1f177518a35bb` | `5903960c9b16be5d3036a09d748d9314f43111994e96247b8f4139bf2b5f2f82` |
| [c1_independent_certificate_check.json](../checks/c1_independent_certificate_check.json) | `682b33891dec6d294343d03c3e9b030bea89a73f` | `4872b5a33b6d1815f2e1e7e94c4e52b4b238e50d` | `c8615854ec9cbf3f166b9068829cee212087ecca4e03c26dfd75081106cce930` |
| [B0_review_quartz.md](B0_review_quartz.md) | 离线回执 | 以 SHA-256 标识 | `0535c3a9f93ec69053f266812d86ad194d47da6d9a77aeceda1726d0a50c32d6` |
| [C0_L4_dependency_review.md](C0_L4_dependency_review.md) | 离线回执 | 以 SHA-256 标识 | `bd5439b62e9e796c26b6550c16e41fa2ae58b8957c7eef7bc596b374f59cdbad` |
| [C0_C1_review_quartz.md](C0_C1_review_quartz.md) | 离线证明审查回执 | msg_b4221e7c、msg_2b321ff8 | 842ace124533676d4a7939c4aa4e72cd375ba15868d3506cbc95c0ae893a7737 |
