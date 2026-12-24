# Day 1 学习总结（2026-12-24）

**目标**：14 天 AI 应用开发学习计划 Day 1 —— 环境理顺 + 找回 Python 手感，为 AI 应用 / Agent 开发实习打底。
**辅导方式**：教练模式（只给指令、验收标准、卡点提示，不代写、不直接给完整答案）。

## 一、环境结论

- 学习目录：`C:\Users\Zeng\ai-learning`（Git Bash 里 `~/ai-learning`）
- 终端：VS Code 原先只有 PowerShell，已引导安装 Git for Windows 并切换到 Git Bash（提示符为 `UCRT64` 版 MSYS2）
- 虚拟环境：`.venv` = Python 3.13.14，激活后 `pip` 指向 `.venv\Lib\site-packages\pip`
- **重要环境坑**：本机 pip 全局配置把默认源写死成清华源且当前连不通（`from versions: none`）。解决办法：装包显式加 `-i https://pypi.org/simple`，已装好 `requests 2.34.2`

## 二、5 步任务全部完成

| 步骤 | 结果 |
|---|---|
| Step 1 验证 venv | `Python 3.13.14` + `pip` 路径含 `.venv`，`(.venv)` 提示符出现 |
| Step 2 装 requests | `requests 2.34.2`，`import` 验证通过 |
| Step 3 `task1_json.py` | 自写并跑通，输出 `过滤完成：5 条 -> 3 条`；生成 `active.json`（张三、王五、孙七，中文正常、缩进 2 格） |
| Step 4 `task2_api.py` | 200 验证通过（`octocat`，粉丝数 25872）；404 用不存在用户名验证，如预期在 `data['login']` 处报 `KeyError`，体会到「先判断状态码再取业务字段」 |
| Step 5 Git + GitHub | `.gitignore`（`.venv/`、`__pycache__/`、`*.pyc`）生效；commit `23ef41d`，5 个文件入库、无 `.venv`；push 到 `https://github.com/ZengSirong/ai-learning.git` 的 `main` 并设好上游追踪 |

## 三、重点概念（讨论较多，已理清）

- `with open(...) as f`：上下文管理器，负责离开缩进块时自动 `close()`（正常结束、异常、`return` 都关），**不等于只读一次，也不保证块内一定跑完**；`"r"/"w"` 才决定读写；与 `def` 是配合关系而非替代
- `json` 四函数：`load(f)` 读文件、`loads(s)` 读字符串、`dump(obj, f)` 写文件、`dumps(obj)` 转字符串；`ensure_ascii=False` 保中文不转义，`indent=2` 缩进
- 列表推导式 `[item for item in data if 条件]`：读序为 for → if → 左边输出
- 看 JSON 结构：`[]`→list、`{}`→dict；陌生数据先 `print(type(...))` / `keys()` 探索，再对照需求定验收标准
- HTTP 200 / 404、`timeout=10`、`resp.json()` vs `json.loads(resp.text)`
- Git 本地仓库 vs GitHub 远程仓库：`init` → `add` → `commit` → `remote add` → `push`；先本地后云端时 GitHub 必须建空仓库避免历史分叉；`git branch -M main` 改名、`-u` 设上游追踪

## 四、自测与验收

8 题答对 6 题，**Day 1 通过**。两处待巩固：
1. `ensure_ascii=False` 最初误说成「不用 ASCII 编码」，已纠正为「不把中文转成 `\uXXXX` 转义」（编码由 `open` 的 `encoding="utf-8"` 负责）
2. `resp.json()` 与 `json.loads(resp.text)` 未答出，已补充：效果基本相同，前者一步解析响应体、自动处理编码，实战更常用

## 五、交接给下一天

- 下一步：**Day 2** —— Git 进阶（分支 / 合并 / 冲突 / 回滚）+ Python 数据结构专项（dict / list / set 高频操作），任务卡 `plan/day02.md`
- 继续沿用教练模式：只给指令、验收标准、卡点提示，用户贴代码/报错后确认再放行下一步
- 记住本机 pip 全局源问题，后续装包直接带 `-i https://pypi.org/simple`
