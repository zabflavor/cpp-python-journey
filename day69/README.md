# gpa-tool · GPA 计算工具

一个把成绩表换算成 GPA 的小工具。同一套算法用四种写法实现，用来对照学习：C++ 版、Python 原生版、numpy 广播版、numpy 矩阵版。附带输入异常处理（11/27 新增）。

## 一、功能

- 读取成绩表 `scores.txt`（每行：课程名 分数 学分），按 4.0 制换算规则把分数转成绩点
- 按学分加权计算 GPA：GPA = Σ(绩点 × 学分) / Σ学分
- 输出每门课的明细和最终 GPA 到结果文件
- 输入数据不合法时给出中文提示，不让程序崩溃（字段数不对 / 不是数字 / 分数越界 / 总学分为 0 / 文件找不到）

## 二、安装

环境：Python 3.15.2

只有一个第三方依赖：

```
numpy==2.5.4
```

安装：

```
pip install -r requirements.txt
```

原生 Python 版（`GPA.py`）不需要 numpy，直接跑即可；numpy 版需要上面这个依赖。

## 三、用法

把 `scores.txt` 和脚本放在同一目录，然后运行：

```
python3.15 GPA.py          # 原生 Python 版，含异常处理 → gpa_result.txt
python3.15 gpa_numpy.py    # numpy 广播版 → numpy_result.txt
python3.15 gpa_matrix.py   # numpy 矩阵版 → numpy_matrix.txt
```

异常测试（可选）：五个 `case*.txt` 是五种坏数据，逐个喂给 `calc_gpa()`：

```
python3.15 -c "import GPA; print(GPA.calc_gpa('case1.txt'))"
```

## 四、示例

输入 `scores.txt`：

```
Math 92 3.0
English 86 2.0
CPP 85 4.0
Python 90 3.0
DataStructure 78 4.0
PE 59 0
```

输出（numpy 版 `numpy_result.txt`）：

```
课程             分数   绩点   学分
Math           92  4.0  3.0
English        86  3.7  2.0
CPP            85  3.7  4.0
Python         90  4.0  3.0
DataStructure   78  3.0  4.0
PE             59  0.0  0.0
GPA = 3.6375
```

异常处理示例（五组坏数据，结果见 `robustness_result.txt`）：

```
case1.txt  Math abc 3.0  → 输入错误：第1行不是数字
case2.txt  Math 92 x     → 输入错误：第1行不是数字
case3.txt  Math 150 3.0  → 输入错误：第1行分数越界
case4.txt  Math 92       → 输入错误：第1行字段数不对
case5.txt  PE 59 0       → 输入错误：总学分为0，无法计算GPA
```

注意：当前 `scores.txt` 是边界版，PE 59 分不及格、绩点为 0，但学分 0 不进分母，所以 GPA 是 3.6375。若把 PE 学分改成 1.0，GPA 变为 3.42353。

## 五、GPA 换算规则（4.0 制）

| 分数区间 | 绩点 |
|---|---|
| 90 – 100 | 4.0 |
| 85 – 89  | 3.7 |
| 82 – 84  | 3.3 |
| 78 – 81  | 3.0 |
| 75 – 77  | 2.7 |
| 72 – 74  | 2.3 |
| 68 – 71  | 2.0 |
| 64 – 67  | 1.5 |
| 60 – 63  | 1.0 |
| < 60     | 0   |

## 六、文件清单

- `GPA.py` —— 原生 Python 版，`calc_gpa()` 含异常处理，输出 `gpa_result.txt`
- `gpa_numpy.py` —— 广播版：掩膜赋值换绩点，整块相乘求和，输出 `numpy_result.txt`
- `gpa_matrix.py` —— 矩阵版：`reshape` 摆矩阵，`p @ c` 矩阵乘，输出 `numpy_matrix.txt`
- `scores.txt` —— 输入数据，6 门课
- `case1.txt` ~ `case5.txt` —— 五种坏数据，测异常处理
- `robustness_result.txt` —— 5 组健壮性测试结果
- `gpa_result.txt` / `numpy_result.txt` / `numpy_matrix.txt` —— 三个版本的输出，GPA 都是 3.6375

## 七、项目背景

这是 17 周编程学习计划 W10 的实战项目。同一个 GPA 算法用四种语言/范式写了四遍，目的是亲手比较：

- C++ 版：文件流、`>>` 拆+转、if-else 阶梯
- Python 原生版：`with open`、`split()` 只拆不转、合并循环
- numpy 广播版：掩膜赋值整块算，一行顶一个循环
- numpy 矩阵版：`reshape` + `@`，把"相乘再求和"包进矩阵乘的定义里

四种写法对同一份数据都算出 3.6375，是跨语言、跨范式的互验。

## 八、运行截图

![运行结果](run_screenshot.png)

上图包含：三个版本运行结果（GPA 都是 3.6375）、广播版和矩阵版的明细表、五组异常处理测试结果。
