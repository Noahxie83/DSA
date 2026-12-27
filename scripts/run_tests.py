#!/usr/bin/env python3
"""Automated build and regression test suite for all 8 C++17 DSA labs."""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

LABS = [
    ("knapsack", ROOT / "labs/01-knapsack/knapsack.cpp"),
    ("n_queens", ROOT / "labs/04-n-queens/n_queens.cpp"),
    ("josephus", ROOT / "labs/05-josephus/josephus.cpp"),
    ("course_scheduler", ROOT / "labs/06-course-scheduler/course_scheduler.cpp"),
    ("bst_avl", ROOT / "labs/07-bst-avl/bst_avl.cpp"),
    ("sparse_poly", ROOT / "labs/10-sparse-poly/sparse_poly.cpp"),
    ("huffman_codec", ROOT / "labs/11-huffman-codec/huffman_codec.cpp"),
    ("maze_dfs", ROOT / "labs/13-maze-dfs/maze_dfs.cpp"),
]


def bin_path(build_dir: Path, name: str) -> Path:
    suffix = ".exe" if os.name == "nt" else ""
    return build_dir / f"{name}{suffix}"


def build_all(build_dir: Path, cxx: str, werror: bool) -> None:
    build_dir.mkdir(parents=True, exist_ok=True)
    flags = ["-std=c++17", "-O2", "-Wall", "-Wextra"]
    if werror:
        flags.append("-Werror")
    print(f"==> Compiling 8 C++17 targets with {cxx} {' '.join(flags)}")
    for name, src in LABS:
        out = bin_path(build_dir, name)
        cmd = [cxx, *flags, str(src), "-o", str(out)]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            print(f"[FAIL] Compile {name}:\n{res.stderr}", file=sys.stderr)
            sys.exit(1)
        if res.stderr.strip():
            print(f"[WARN] {name}:\n{res.stderr.strip()}")
        else:
            print(f"  [OK] {name}")


def run_cmd(cmd, cwd: Path, expect_ok: bool = True):
    res = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if expect_ok and res.returncode != 0:
        raise AssertionError(
            f"Command failed (rc={res.returncode}): {cmd}\nstdout:\n{res.stdout}\nstderr:\n{res.stderr}"
        )
    if not expect_ok and res.returncode == 0:
        raise AssertionError(f"Expected non-zero exit code for {cmd}, got 0\nstdout:\n{res.stdout}")
    return res


def read_utf8(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def test_knapsack(build_dir: Path, tmp: Path) -> None:
    exe = bin_path(build_dir, "knapsack")
    tests = ROOT / "labs/01-knapsack/tests"

    out1 = tmp / "k1.txt"
    run_cmd([str(exe), str(tests / "input.txt"), str(out1)], tmp)
    t1 = read_utf8(out1)
    assert "累计找到 4 种装满方案" in t1, t1
    for sol in ["[1, 4, 3, 2]", "[1, 4, 5]", "[8, 2]", "[3, 5, 2]"]:
        assert sol in t1, f"Missing solution {sol} in:\n{t1}"
    assert "最大总价值:" in t1, t1

    out_n = tmp / "k_n.txt"
    run_cmd([str(exe), str(tests / "input_normal.txt"), str(out_n)], tmp)
    assert "累计找到 3 种装满方案" in read_utf8(out_n)

    out_b = tmp / "k_b.txt"
    run_cmd([str(exe), str(tests / "input_boundary.txt"), str(out_b)], tmp)
    tb = read_utf8(out_b)
    assert "[]" in tb and "累计找到 1 种装满方案" in tb, tb

    out_l = tmp / "k_l.txt"
    run_cmd([str(exe), str(tests / "input_large.txt"), str(out_l)], tmp)
    tl = read_utf8(out_l)
    assert "累计找到 3 种装满方案" in tl and "最大总价值: 139" in tl, tl


def test_n_queens(build_dir: Path, tmp: Path) -> None:
    exe = bin_path(build_dir, "n_queens")
    tests = ROOT / "labs/04-n-queens/tests"

    out8 = tmp / "q8.txt"
    run_cmd([str(exe), str(tests / "input.txt"), str(out8)], tmp)
    t8 = read_utf8(out8)
    assert "合法方案总数: 92" in t8, t8
    assert len(re.findall(r"^解 #\d+:", t8, re.M)) == 92, "Expected all 92 solutions printed by default"

    out1 = tmp / "q1.txt"
    run_cmd([str(exe), str(tests / "input_boundary.txt"), str(out1)], tmp)
    t1 = read_utf8(out1)
    assert "合法方案总数: 1" in t1 and "解 #1: [1]" in t1, t1

    out12 = tmp / "q12.txt"
    run_cmd([str(exe), str(tests / "input_large.txt"), str(out12)], tmp)
    t12 = read_utf8(out12)
    assert "合法方案总数: 14200" in t12, t12
    assert len(re.findall(r"^解 #\d+:", t12, re.M)) == 14200

    # N=2 (no solutions) and invalid N=13
    in2 = tmp / "q2_in.txt"
    in2.write_text("2\n", encoding="utf-8")
    out2 = tmp / "q2_out.txt"
    run_cmd([str(exe), str(in2), str(out2)], tmp)
    assert "合法方案总数: 0" in read_utf8(out2)

    in13 = tmp / "q13_in.txt"
    in13.write_text("13\n", encoding="utf-8")
    run_cmd([str(exe), str(in13), str(tmp / "q13_out.txt")], tmp, expect_ok=False)


def test_josephus(build_dir: Path, tmp: Path) -> None:
    exe = bin_path(build_dir, "josephus")
    tests = ROOT / "labs/05-josephus/tests"

    out1 = tmp / "j1.txt"
    run_cmd([str(exe), str(tests / "input.txt"), str(out1)], tmp)
    t1 = read_utf8(out1)
    assert "6 -> 1 -> 4 -> 7 -> 2 -> 3 -> 5" in t1, t1

    out_b = tmp / "j_b.txt"
    run_cmd([str(exe), str(tests / "input_boundary.txt"), str(out_b)], tmp)
    tb = read_utf8(out_b)
    assert "1" in tb, tb

    out_l = tmp / "j_l.txt"
    run_cmd([str(exe), str(tests / "input_large.txt"), str(out_l)], tmp)
    tl = read_utf8(out_l)
    assert "5000" in tl, tl


def test_course_scheduler(build_dir: Path, tmp: Path) -> None:
    exe = bin_path(build_dir, "course_scheduler")
    tests = ROOT / "labs/06-course-scheduler/tests"

    out1 = tmp / "c1.txt"
    run_cmd([str(exe), str(tests / "input.txt"), str(out1)], tmp)
    t1 = read_utf8(out1)
    assert "策略 1" in t1 and "策略 2" in t1, t1
    assert "1.00" in t1, t1

    out_b = tmp / "c_b.txt"
    run_cmd([str(exe), str(tests / "input_boundary.txt"), str(out_b)], tmp)
    assert "C01" in read_utf8(out_b)

    out_cyc = tmp / "c_cyc.txt"
    res_cyc = subprocess.run([str(exe), str(tests / "input_cycle.txt"), str(out_cyc)], cwd=tmp, capture_output=True, text=True, encoding="utf-8", errors="replace")
    t_cyc = (read_utf8(out_cyc) if out_cyc.exists() else "") + res_cyc.stdout
    assert "环" in t_cyc, t_cyc

    out_l = tmp / "c_l.txt"
    run_cmd([str(exe), str(tests / "input_large.txt"), str(out_l)], tmp)
    assert "C99" in read_utf8(out_l)


def test_bst_avl(build_dir: Path, tmp: Path) -> None:
    exe = bin_path(build_dir, "bst_avl")
    tests = ROOT / "labs/07-bst-avl/tests"

    out1 = tmp / "b1.txt"
    run_cmd([str(exe), str(tests / "input.txt"), str(out1)], tmp)
    t1 = read_utf8(out1)
    assert "3.300" in t1 and "3.000" in t1, t1

    out_b = tmp / "b_b.txt"
    run_cmd([str(exe), str(tests / "input_boundary.txt"), str(out_b)], tmp)
    tb = read_utf8(out_b)
    assert "(空)" in tb and "1.000" in tb, tb

    out_l = tmp / "b_l.txt"
    run_cmd([str(exe), str(tests / "input_large.txt"), str(out_l)], tmp)
    tl = read_utf8(out_l)
    assert "750.500" in tl and "9.643" in tl, tl


def test_sparse_poly(build_dir: Path, tmp: Path) -> None:
    exe = bin_path(build_dir, "sparse_poly")
    tests = ROOT / "labs/10-sparse-poly/tests"

    out1 = tmp / "p1.txt"
    run_cmd([str(exe), str(tests / "input.txt"), str(out1)], tmp)
    t1 = read_utf8(out1)
    assert "[多项式 a+b]" in t1 and "2x^2 + 4x + 10" in t1 and "结果: 26" in t1, t1
    assert "[多项式 a-b]" in t1 and "4x^5 + 2x^2 - 4x" in t1 and "结果: 128" in t1, t1

    out_b = tmp / "p_b.txt"
    run_cmd([str(exe), str(tests / "input_boundary.txt"), str(out_b)], tmp)
    tb = read_utf8(out_b)
    assert "序列表示: 0" in tb and "代数形式: 0" in tb, tb

    out_l = tmp / "p_l.txt"
    run_cmd([str(exe), str(tests / "input_large.txt"), str(out_l)], tmp)
    assert "100" in read_utf8(out_l)


def test_huffman_codec(build_dir: Path, tmp: Path) -> None:
    exe = bin_path(build_dir, "huffman_codec")
    tests = ROOT / "labs/11-huffman-codec/tests"

    # Roundtrip test on text, single-char boundary, large text, binary, and 0-byte empty file
    empty_file = tmp / "empty.bin"
    empty_file.write_bytes(b"")

    cases = [
        ("input.txt", tests / "input.txt"),
        ("input_boundary.txt", tests / "input_boundary.txt"),
        ("input_large.txt", tests / "input_large.txt"),
        ("sample.bin", tests / "sample.bin"),
        ("empty.bin", empty_file),
    ]

    for label, src in cases:
        huf = tmp / f"{label}.huf"
        dec = tmp / f"{label}.dec"
        rep = tmp / f"{label}.report.txt"
        run_cmd([str(exe), "-c", str(src), str(huf), str(rep)], tmp)
        assert huf.read_bytes()[:4] == b"HUF1", f"Invalid HUF1 magic for {label}"
        run_cmd([str(exe), "-d", str(huf), str(dec)], tmp)
        assert dec.read_bytes() == src.read_bytes(), f"Roundtrip mismatch for {label}"

    # Verify default single-argument loop mode on a local copy
    local_in = tmp / "loop_input.txt"
    shutil.copy2(tests / "input.txt", local_in)
    run_cmd([str(exe), str(local_in)], tmp)


def test_maze_dfs(build_dir: Path, tmp: Path) -> None:
    exe = bin_path(build_dir, "maze_dfs")
    tests = ROOT / "labs/13-maze-dfs/tests"

    out1 = tmp / "m1.txt"
    run_cmd([str(exe), str(tests / "input.txt"), str(out1)], tmp)
    t1 = read_utf8(out1)
    assert "(1,1)" in t1 and "(6,8)" in t1 and "S" in t1 and "E" in t1, t1

    out_b = tmp / "m_b.txt"
    run_cmd([str(exe), str(tests / "input_boundary.txt"), str(out_b)], tmp)
    tb = read_utf8(out_b)
    assert "(6,8)" in tb, tb


def main() -> None:
    parser = argparse.ArgumentParser(description="Build and test all 8 C++17 DSA labs")
    parser.add_argument("--build-dir", default="build", help="Output directory for binaries")
    parser.add_argument("--cxx", default="g++", help="C++ compiler command")
    parser.add_argument("--no-build", action="store_true", help="Skip compilation step")
    parser.add_argument("--werror", action="store_true", help="Treat compiler warnings as errors")
    args = parser.parse_args()

    build_dir = (ROOT / args.build_dir).resolve()
    t0 = time.perf_counter()

    if not args.no_build:
        build_all(build_dir, args.cxx, args.werror)

    suite = [
        ("01-knapsack", test_knapsack),
        ("04-n-queens", test_n_queens),
        ("05-josephus", test_josephus),
        ("06-course-scheduler", test_course_scheduler),
        ("07-bst-avl", test_bst_avl),
        ("10-sparse-poly", test_sparse_poly),
        ("11-huffman-codec", test_huffman_codec),
        ("13-maze-dfs", test_maze_dfs),
    ]

    print("==> Running automated regression tests")
    with tempfile.TemporaryDirectory(prefix="dsa_test_") as td:
        tmp = Path(td)
        for label, fn in suite:
            st = time.perf_counter()
            fn(build_dir, tmp)
            dt = (time.perf_counter() - st) * 1000
            print(f"  [PASS] {label:<20s} ({dt:.1f} ms)")

    total_ms = (time.perf_counter() - t0) * 1000
    print(f"==> All 8 lab test suites passed in {total_ms:.1f} ms.")


if __name__ == "__main__":
    main()
