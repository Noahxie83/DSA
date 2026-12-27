CXX      ?= g++
CXXFLAGS ?= -std=c++17 -O2 -Wall -Wextra
BUILD    ?= build

ifeq ($(OS),Windows_NT)
  EXE := .exe
else
  EXE :=
endif

TARGETS := \
	$(BUILD)/knapsack$(EXE) \
	$(BUILD)/n_queens$(EXE) \
	$(BUILD)/josephus$(EXE) \
	$(BUILD)/course_scheduler$(EXE) \
	$(BUILD)/bst_avl$(EXE) \
	$(BUILD)/sparse_poly$(EXE) \
	$(BUILD)/huffman_codec$(EXE) \
	$(BUILD)/maze_dfs$(EXE)

.PHONY: all test clean

all: $(TARGETS)

$(BUILD):
	python -c "import pathlib; pathlib.Path('$(BUILD)').mkdir(parents=True, exist_ok=True)"

$(BUILD)/knapsack$(EXE): labs/01-knapsack/knapsack.cpp | $(BUILD)
	$(CXX) $(CXXFLAGS) $< -o $@

$(BUILD)/n_queens$(EXE): labs/04-n-queens/n_queens.cpp | $(BUILD)
	$(CXX) $(CXXFLAGS) $< -o $@

$(BUILD)/josephus$(EXE): labs/05-josephus/josephus.cpp | $(BUILD)
	$(CXX) $(CXXFLAGS) $< -o $@

$(BUILD)/course_scheduler$(EXE): labs/06-course-scheduler/course_scheduler.cpp | $(BUILD)
	$(CXX) $(CXXFLAGS) $< -o $@

$(BUILD)/bst_avl$(EXE): labs/07-bst-avl/bst_avl.cpp | $(BUILD)
	$(CXX) $(CXXFLAGS) $< -o $@

$(BUILD)/sparse_poly$(EXE): labs/10-sparse-poly/sparse_poly.cpp | $(BUILD)
	$(CXX) $(CXXFLAGS) $< -o $@

$(BUILD)/huffman_codec$(EXE): labs/11-huffman-codec/huffman_codec.cpp | $(BUILD)
	$(CXX) $(CXXFLAGS) $< -o $@

$(BUILD)/maze_dfs$(EXE): labs/13-maze-dfs/maze_dfs.cpp | $(BUILD)
	$(CXX) $(CXXFLAGS) $< -o $@

test: all
	python scripts/run_tests.py --build-dir $(BUILD) --no-build

clean:
	python -c "import shutil; shutil.rmtree('$(BUILD)', ignore_errors=True)"
