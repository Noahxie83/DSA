# DSA Visualizer & C++17 Implementations

[![CI](https://github.com/Noahxie83/DSA/actions/workflows/ci.yml/badge.svg)](https://github.com/Noahxie83/DSA/actions/workflows/ci.yml)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-2563eb?logo=githubpages&logoColor=white)](https://noahxie83.github.io/DSA/)
[![C++17](https://img.shields.io/badge/C%2B%2B-17-00599C?logo=cplusplus&logoColor=white)](./CMakeLists.txt)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)

> **项目说明**：本项目基于本科《数据结构与算法》课程专题实验进行**扩展学习与工程整理**。在完成课程核心算法训练的基础上，进一步重构为规范的 C++17 源码、补充边界与大数据压力测试、构建一键编译与 CI 回归验证，并配套了一套零依赖的**单页交互式算法可视化演示系统**。

---

## 在线交互可视化演示（Live Demo）

👉 **[打开在线算法可视化演示（GitHub Pages）](https://noahxie83.github.io/DSA/)**

- **零依赖纯前端实现**（[`docs/index.html`](./docs/index.html)）：覆盖全部 8 个专题算法，支持自定义样例输入、单步播放/暂停/回退、倍速调节与快捷键（`Space` / `←` / `→` / `R`）。
- **源码级同步高亮**：页面中的算法执行轨迹与本仓库对应的 C++17 源码核心逻辑一一对齐（例如哈夫曼编码生成的 `.huf` 字节流与 C++ 版本逐字节一致）。

---

## 8 个专题实验与核心实现

所有核心数据结构（顺序栈、无头循环单链表、动态/静态二叉链表、AVL 树、带头结点有序链表、静态三叉哈夫曼树）均采用手写底层 ADT 实现，兼顾原理理解与工程健壮性。

| 编号 | 专题名称 | 核心数据结构 | 核心算法与扩展优化 | 复杂度（时间 / 空间） | 源码入口 |
| :---: | --- | --- | --- | --- | --- |
| **01** | **背包问题** | 手写顺序栈 `SeqStack`、后缀和数组、滚动 DP + 扁平化决策表 | 恰好装满回溯枚举（后缀和强剪枝）+ 扩展带价值 0-1 背包 DP（超表自动降级整数交叉相乘性价比贪心） | 回溯最坏 $O(2^n n)$ / $O(n)$；DP $O(mT)$ / $O(mT)$ | [`knapsack.cpp`](./labs/01-knapsack/knapsack.cpp) |
| **04** | **N 皇后问题** | 列/主副对角线布尔数组 `colUsed` / `diag1` / `diag2` | 按行 DFS 回溯 + $O(1)$ 冲突判定，支持 $N \in [1, 12]$ 全解输出（$N=8 \to 92$，$N=12 \to 14{,}200$） | 最坏 $O(N!)$（强剪枝） / $O(N)$ | [`n_queens.cpp`](./labs/04-n-queens/n_queens.cpp) |
| **05** | **约瑟夫环仿真** | 不带头结点循环单链表（尾结点作首轮前驱） | 取模步数压缩 `(m - 1) % left` + 单循环统一释放，彻底消除 $m$ 极大值与单结点边界隐患 | 模拟最坏 $O(n^2)$ / $O(n)$ | [`josephus.cpp`](./labs/05-josephus/josephus.cpp) |
| **06** | **教学计划编制** | DAG 静态邻接结构、最长后继链深度、后缀学分 GCD 表 | 逆向拓扑排序判环 + 二分答案 + 鸽巢界与 GCD 量化剪枝回溯，同时求解「学分均匀」与「尽量提前」双策略 | 逆拓扑 $O(V^2 + E)$ + 约束回溯 / $O(V^2)$ | [`course_scheduler.cpp`](./labs/06-course-scheduler/course_scheduler.cpp) |
| **07** | **BST 与 AVL 实现** | 动态二叉链表、一维数组静态链表、带高度字段 AVL 树 | 统一中序后继删除 + $O(n)$ 深度和算 ASL + AVL 四类旋转（LL/RR/LR/RL）实测退化对比 | BST $O(h)$，AVL $O(\log n)$ / $O(n)$ | [`bst_avl.cpp`](./labs/07-bst-avl/bst_avl.cpp) |
| **10** | **一元稀疏多项式** | 带头结点降序单链表（头结点 `coef` 维护项数） | 降序插入自动合并/抵消零项 + 双指针 $O(m+n)$ 归并加减 + 二进制快速幂求值 + 代数式美化输出 | 加减 $O(m+n)$，求值 $O(n \log E)$ / $O(m+n)$ | [`sparse_poly.cpp`](./labs/10-sparse-poly/sparse_poly.cpp) |
| **11** | **哈夫曼编解码器** | 静态哈夫曼树 `tree[512]`、自定义 `HUF1` 二进制容器头 | 确定性双最小建树 + MSB-first 位级流压缩/独立解压 + 损坏流拦截 + 任意二进制/空文件无损校验 | 建树 $O(\lvert\Sigma\rvert^2)$，编解码 $O(N)$ / $O(\lvert\Sigma\rvert)$ | [`huffman_codec.cpp`](./labs/11-huffman-codec/huffman_codec.cpp) |
| **13** | **迷宫非递归 DFS** | 手写顺序栈 `PathStack`（存坐标与待试方向）+ 访问矩阵 | 四向试探回溯 + 死路永久保留标记（压至线性复杂度）+ UTF-8 ASCII 路径图渲染 | $O(R \cdot C)$ / $O(R \cdot C)$ | [`maze_dfs.cpp`](./labs/13-maze-dfs/maze_dfs.cpp) |

---

## 关键实测数据

### 1. BST vs AVL 退化输入对比（实验 07）

| 测试场景 | 输入规模与特征 | 删除目标 | 普通 BST ASL | AVL 树 ASL | 效果对比 |
| --- | --- | :---: | :---: | :---: | --- |
| 正常样例 | 10 个数 `5 3 2 1 4 6 7 8 9 10` | `5` | `3.300` | `3.000` | 局部递增右链被平衡 |
| 边界样例 | 单结点 `5` | `5` | `1.000` | `1.000` | 删后正确输出 `(空)` |
| **有序退化大数据** | **1 到 1500 严格递增序列** | `750` | **`750.500`** | **`9.643`** | 平均查找长度降低约 **77.8 倍** |

### 2. 哈夫曼无损编解码实测（实验 11，`HUF1` 容器头）

| 测试文件 | 文件特征 | 原始大小 | 字节种类 | 压缩后大小 | 压缩率 | 逐字节校验 |
| --- | --- | ---: | ---: | ---: | ---: | :---: |
| `input.txt` | 正常英文文本 | 1,686 B | 29 | 1,100 B | **65.24%** | 通过 |
| `input_boundary.txt` | 单字符边界（12 个 `A`） | 12 B | 1 | 25 B | 208.33%（含 23 B 头） | 通过 |
| `input_large.txt` | 600 行日志大文本 | 35,677 B | 35 | 20,503 B | **57.47%** | 通过 |
| `sample.bin` | 全 256 字节二进制文件 | 16,384 B | 256 | 12,615 B | **77.00%** | 通过 |
| `empty.bin` | 0 字节空文件 | 0 B | 0 | 14 B（纯头） | — | 通过 |

---

## 目录结构

```text
DSA/
├── docs/
│   ├── index.html              # GitHub Pages 在线交互式算法可视化演示
│   └── .nojekyll
├── labs/
│   ├── 01-knapsack/            # knapsack.cpp + tests/
│   ├── 04-n-queens/            # n_queens.cpp + tests/
│   ├── 05-josephus/            # josephus.cpp + tests/
│   ├── 06-course-scheduler/    # course_scheduler.cpp + tests/
│   ├── 07-bst-avl/             # bst_avl.cpp + tests/
│   ├── 10-sparse-poly/         # sparse_poly.cpp + tests/
│   ├── 11-huffman-codec/       # huffman_codec.cpp + tests/
│   └── 13-maze-dfs/            # maze_dfs.cpp + tests/
├── scripts/
│   └── run_tests.py            # 一键编译并运行全部 8 个实验的回归测试
├── .github/workflows/ci.yml    # GitHub Actions 自动编译与测试
├── CMakeLists.txt
├── Makefile
└── LICENSE
```

---

## 快速构建与运行测试

### 方式一：一键编译并运行全量回归测试（推荐）

需要 `g++`（支持 C++17）和 `python3`：

```bash
python3 scripts/run_tests.py
```

脚本会以 `-std=c++17 -O2 -Wall -Wextra` 编译全部 8 个可执行文件至 `build/`，并自动校验正常、边界、判环、大数据及哈夫曼二进制无损回环测试。

### 方式二：使用 CMake 或 Make

```bash
# CMake（Linux / macOS / Windows 通用）
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build

# 或使用 Makefile
make all
make test
```

### 单独运行示例

```bash
# N 皇后求解（输入文件 -> 输出文件）
./build/n_queens labs/04-n-queens/tests/input.txt output.txt

# 哈夫曼独立压缩与解压
./build/huffman_codec -c labs/11-huffman-codec/tests/sample.bin sample.huf report.txt
./build/huffman_codec -d sample.huf sample_restored.bin

# 教学计划编制（自动输出策略 1 均匀 & 策略 2 提前）
./build/course_scheduler labs/06-course-scheduler/tests/input.txt schedule_out.txt
```

---

## 本地浏览可视化页面

除直接访问 [GitHub Pages 在线演示](https://noahxie83.github.io/DSA/) 外，也可以直接用任意现代浏览器离线打开 [`docs/index.html`](./docs/index.html)，无需启动本地服务器或安装额外依赖。

---

## License

本项目代码与可视化页面采用 [MIT License](./LICENSE) 开源。
