# 用語・記号集

[目次](README.md)

| 日本語（英語） | 意味・参照章 |
|---|---|
| セル・オートマトン (cellular automaton) | 格子状セルの局所更新からなる力学系。第1章 |
| ターマイト (turmite) | 格子を読み書きして移動する内部状態付きオートマトン。第3章 |
| ラングトンの蟻 (Langton's ant) | 標準模型では白右・黒左折し、色を反転して移動する。第1章 |
| 状態 (state) | 盤面と位置・方位（多体では全粒子）を含む時刻の情報。 |
| 運動語 (motion word) | 蟻の意図した読取色列。形式語と合法語を区別する。第5章 |
| 初読色制約 (first-read constraint) | 運動語でセルを最初に読むとき必要な色。 |
| 前駆 (predecessor) | 同じセルを読んだ直前の時刻。第6章 |
| 可逆性 (reversibility) | 完全状態の更新が一意に逆向きに解けること。第1・8章 |
| 帰還 (return) | 指定した位置又は状態への再訪。何を同一とするか要指定。 |
| 過渡 (transient) | 定めた周期的運動が開始するまでの更新数。 |
| 原始周期 (primitive period) | 非自明な繰り返しをもたない最短周期。 |
| ハイウェイ (highway) | 語と軌道が一定周期の非零並進の下で反復する現象。第2章 |
| 非有界性 (unboundedness) | 軌道全体を有限半径の領域に収められない性質。 |
| 有限支持 (finite support) | 背景から変化した色のセルが有限。 |
| 回転系 (rotation system) | グラフの各頂点で入出辺の循環順序を指定。第4章 |
| Schläfli 記号 (Schläfli symbol) | 正則タイリング $\{p,q\}$ の面辺数と頂点価数。 |
| 組合せ曲率 (combinatorial curvature) | セル構成から定まる離散曲率。 |
| 双曲幾何 (hyperbolic geometry) | 負の定曲率を持つ幾何。 |
| Coxeter 群 (Coxeter group) | 反射などの生成元と積の位数の関係で定義する群。 |
| 安定化群 (stabilizer) | 対象を固定する群元の集合。 |
| Presburger 算術 (Presburger arithmetic) | 整数加算等の決定可能な論理。第5章 |
| 計算万能性 (computational universality) | 適切な入力・符号化で任意の計算を模倣できる能力。第3章 |
| 同期更新 (synchronous update) | 各粒子が同じ時刻のスナップショットを読み同時更新。 |
| 非同期・逐次更新 (asynchronous/sequential update) | 更新の順序・時刻が異なる規則。 |
| パリティ (parity) | 偶奇。色反転は GF(2) での加算。 |
| ローレンツ格子気体 (Lorentz lattice gas) | 格子上の粒子を局所散乱体で散乱させる模型。第8章 |
| チャネル占有 (channel occupancy) | 位置と方向で指定されるチャネルに粒子がいるか。 |
| 半充填 (half filling) | 独立チャネル占有確率が $1/2$。 |
| 不変測度 (invariant measure) | 力学更新後にも同じ確率分布。 |
| Walsh 文字 (Walsh character) | 二進変数の符号積 $(-1)^{\sum n_i}$。第8–9章 |
| 速度自己相関 (velocity autocorrelation) | 異なる時刻の速度内積の平均。 |
| 平均二乗変位 (mean squared displacement) | 変位の二乗ノルムの期待値。 |
| GF(2), $\mathbb F_2$ | 0,1 の有限体。加減算は XOR。 |
| 階数 (rank) | 行列の一次独立な行（列）の数。 |
| 計算機援用証明 (computer-assisted proof) | 数学的帰着と厳密な計算検査を結合した証明。 |
| 正規形 (normal form) | 代数的対象の等価性を判定できる標準表現。 |
| プレプリント (preprint) | 公開された原稿。公開状態だけでは査読・独立検証済みを意味しない。 |

## 記号の注意

- $p,q$：第4・6–7章の $\{p,q\}$ では辺数と価数。第8–9章の $p$ は占有確率。
- $n$：第6章では次元、第8–9章では占有変数。
- $P$：周期、$Q$：色語の周期、$T$：過渡。ただし原典ごとに定義を確認する。
- $b$：色場またはビット条件の右辺。文脈を区別する。
- $D_w$：運動語の奇数回反転セル集合。第8章の $D$ は拡散係数。
- $R_k$：原点セルへの第 $k$ 正時刻帰還。記号 $R$ を右折にも用いる。
- $\triangle$：対称差、$\partial A$：集合を出入りする辺、$|\cdot|$：文脈により濃度・Hamming 重み・絶対値。
