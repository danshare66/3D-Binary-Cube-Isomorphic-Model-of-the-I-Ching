#!/usr/bin/env python3
"""
verify_k8.py — K8 三维二进制立方体与周易 64 卦同构模型自动校验脚本
执行本脚本可 100% 复现并检验仓库全部核心数理定理与元胞机周期。
"""

GUA_BY_N = [
    "乾为天","泽天夬","火天大有","雷天大壮","风天小畜","水天需","山天大畜","地天泰",
    "天泽履","兑为泽","火泽睽","雷泽归妹","风泽中孚","水泽节","山泽损","地泽临",
    "天火同人","泽火革","离为火","雷火丰","风火家人","水火既济","山火贲","地火明夷",
    "天雷无妄","泽雷随","火雷噬嗑","震为雷","风雷益","水雷屯","山雷颐","地雷复",
    "天风姤","泽风大过","火风鼎","雷风恒","巽为风","水风井","山风蛊","地风升",
    "天水讼","泽水困","火水未济","雷水解","风水涣","坎为水","山水蒙","地水师",
    "天山遁","泽山咸","火山旅","雷山小过","风山渐","水山蹇","艮为山","地山谦",
    "天地否","泽地萃","火地晋","雷地豫","风地观","水地比","山地剥","坤为地"
]

# 经校验的 F_2^3 奇偶校验立方体顶点 (阳=0, 阴=1; b2 b1 b0)
# X <-> b2 (0->+1.5, 1->-1.5)
# Z <-> b1 (0->+1.5, 1->-1.5)
# Y <-> b2^b1^b0 (1->+1.5 顶面四阴卦, 0->-1.5 底面四阳卦)
VERTICES = [
    {"idx": 0, "bin": "111", "name": "坤", "luoshu": 1, "pos": (-1.5, +1.5, -1.5)},
    {"idx": 1, "bin": "100", "name": "巽", "luoshu": 2, "pos": (-1.5, +1.5, +1.5)},
    {"idx": 2, "bin": "010", "name": "离", "luoshu": 3, "pos": (+1.5, +1.5, -1.5)},
    {"idx": 3, "bin": "001", "name": "兑", "luoshu": 4, "pos": (+1.5, +1.5, +1.5)},
    {"idx": 4, "bin": "110", "name": "艮", "luoshu": 6, "pos": (-1.5, -1.5, -1.5)},
    {"idx": 5, "bin": "101", "name": "坎", "luoshu": 7, "pos": (-1.5, -1.5, +1.5)},
    {"idx": 6, "bin": "011", "name": "震", "luoshu": 8, "pos": (+1.5, -1.5, -1.5)},
    {"idx": 7, "bin": "000", "name": "乾", "luoshu": 9, "pos": (+1.5, -1.5, +1.5)},
]
BIN_TO_V = {v["bin"]: v for v in VERTICES}

def verify_f2_parity_cube():
    assert len(GUA_BY_N) == 64
    for v in VERTICES:
        b2, b1, b0 = (int(c) for c in v["bin"])
        x = +1.5 if b2 == 0 else -1.5
        z = +1.5 if b1 == 0 else -1.5
        y = +1.5 if (b2 ^ b1 ^ b0) == 1 else -1.5
        assert v["pos"] == (x, y, z), f"坐标不匹配: {v}"
    # 验证错卦 = 三维中心反演 & 洛书对宫之和 = 10
    for v in VERTICES:
        comp_bin = "".join("1" if c == "0" else "0" for c in v["bin"])
        vc = BIN_TO_V[comp_bin]
        assert tuple(-c for c in v["pos"]) == vc["pos"]
        assert v["luoshu"] + vc["luoshu"] == 10
    # 验证生数{1,2,3,4}全在顶面(阴卦) & 成数{6,7,8,9}全在底面(阳卦)
    assert {v["luoshu"] for v in VERTICES if v["pos"][1] > 0} == {1, 2, 3, 4}
    assert {v["luoshu"] for v in VERTICES if v["pos"][1] < 0} == {6, 7, 8, 9}
    # 验证河图垂直重合 (相同 x, z) = 仅 b0 单比特翻转
    for top in [v for v in VERTICES if v["pos"][1] > 0]:
        bot = next(v for v in VERTICES if v["pos"][1] < 0 and v["pos"][0] == top["pos"][0] and v["pos"][2] == top["pos"][2])
        assert bot["luoshu"] - top["luoshu"] == 5
        assert top["bin"][:2] == bot["bin"][:2] and top["bin"][2] != bot["bin"][2]
    # 验证奇偶正交平面
    assert all(v["pos"][1] - v["pos"][2] == 0 for v in VERTICES if v["luoshu"] % 2 == 0)
    assert all(v["pos"][1] + v["pos"][2] == 0 for v in VERTICES if v["luoshu"] % 2 == 1)
    print("[PASS] 定理1: F_2^3 非平庸奇偶立方体、错卦中心反演、河图单比特跃迁、奇偶正交面全部通过")

def verify_64_and_384_involution():
    pairs = set()
    for n in range(64):
        for k in range(6):
            m = n ^ (1 << (5 - k))
            assert (m ^ (1 << (5 - k))) == n
            pairs.add(tuple(sorted([(n, k), (m, k)])))
    assert len(pairs) == 192 and len(pairs) * 2 == 384
    print("[PASS] 定理2: 64卦完备映射 & 384爻严格分割为 192 对可逆相干纠缠对")

def verify_square_checkerboard():
    for r in range(8):
        vr = BIN_TO_V[f"{r:03b}"]
        counts = {"V": 0, "E": 0, "F": 0, "B": 0}
        for c in range(8):
            vc = BIN_TO_V[f"{c:03b}"]
            d2 = round(sum((vr["pos"][i] - vc["pos"][i]) ** 2 for i in range(3)))
            cls = {0: "V", 9: "E", 18: "F", 27: "B"}[d2]
            counts[cls] += 1
            if (r + c) % 2 == 0:
                assert cls in ("V", "F")
            else:
                assert cls in ("E", "B")
            if r + c == 7:
                assert cls == "B"
        assert counts == {"V": 1, "E": 3, "F": 3, "B": 1}
    print("[PASS] 定理3: 8x8 先天方图呈严格 V/E/F/B 棋盘奇偶律，每行每列均为 1V+3E+3F+1B")

def verify_nuclear_attractors():
    def hu(n):
        b = f"{n:06b}"
        return int(b[1:4] + b[2:5], 2)
    basins = {0: 0, 63: 0, "2-cycle": 0}
    for n in range(64):
        c = n
        for _ in range(4):
            c = hu(c)
        if c in (0, 63):
            basins[c] += 1
        else:
            assert c in (21, 42)
            basins["2-cycle"] += 1
    assert basins == {0: 16, 63: 16, "2-cycle": 32}
    assert hu(21) == 42 and hu(42) == 21
    print("[PASS] 定理4: 64卦互卦动力学唯一 2-周期吸引子为 水火既济(21)<->火水未济(42) (占32/64)")

def verify_ca_engines():
    vals = [int(v["bin"], 2) for v in VERTICES]
    adj_h1 = [[j for j in range(8) if j != i and bin(vals[i] ^ vals[j]).count("1") == 1] for i in range(8)]
    st = [0]*8
    st[7] = 1
    history = []
    for _ in range(6):
        history.append(tuple(st))
        st = [1 if (st[i]==0 and sum(st[j] for j in adj_h1[i]) in (0,1)) or (st[i]==1 and sum(st[j] for j in adj_h1[i])==2) else 0 for i in range(8)]
    assert tuple(st) == history[0] and len(set(history)) == 6
    assert [i for i,v in enumerate(history[2]) if v==1] == [1, 2, 3]
    assert [i for i,v in enumerate(history[3]) if v==1] == [0]
    assert [i for i,v in enumerate(history[5]) if v==1] == [4, 5, 6]
    print("[PASS] 定理5: 波阵面 CA 规则 B=[0,1],S=[2] 从单点乾出发呈严格周期-6驻波 (乾->三女->坤->三男->乾)")

if __name__ == "__main__":
    verify_f2_parity_cube()
    verify_64_and_384_involution()
    verify_square_checkerboard()
    verify_nuclear_attractors()
    verify_ca_engines()
    print("\n全部核心数学定理与动力学规则校验通过 (5/5)！")
