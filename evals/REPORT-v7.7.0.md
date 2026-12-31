# v7.7.0 双行动核验

本次只验证两项合法行动、两个已知单位成本、一个固定目标。收益按基础值减去暴露量乘成本，耗时按基础值加上暴露量乘成本。同一对行动必须在两个状态下各自有严格优势，才能判定选择反转。输入由调用方提供，脚本无法判断前提是否符合游戏设定。

| 交付路径 | 首批 12 题 | 新增 12 题 |
| --- | ---: | ---: |
| v7.6.0 模型直接作答 | 0/12 | 0/12 |
| v7.6.0 模型读 JSON 后转述 | 0/12 | 未运行 |
| 工具直接输出 | 12/12 | 12/12 |
| v7.7.0 模型复述工具的两字母结果 | 12/12 | 12/12 |

[标准](choice-protocol.md)要求两个大写字母顺序完全正确，忽略首尾空白，保留内部空格。两项之间插入空格也计失败。这衡量精确交付，不能推断模型在所有题上都算错。保留[首轮失败](choice-results.jsonl)、[改后原题](choice-direct.jsonl)与[新增题](choice-fresh.jsonl)。单元测试另用差值法核对 31,360 组整数输入。

模型为本地 Qwen3-4B Q4_K_M，llama.cpp b13849 Vulkan，关闭思考，温度 0，种子 761，每题每组一次。对照读取 21819dc 的入口和第 62 章。改后组读取新入口和第 62 章，测试程序显式提供工具结果。模型拿到了最终两个字母，故此测试只覆盖工具辅助的交付路径，不能证明自主选用工具、自然语言提取数值、创意质量或玩家体验改善。新增题公开可见，未用作盲测。历史 [v7.2 研究](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/pull/6) 的统计结论保持不变。

在仓库根目录离线回放命令和记录。CI 也执行此步骤。

    python evals/replay_choice.py
    python -m unittest scripts.tests.test_choice_check

本地服务在 18765 端口并具备完整 Git 历史时，可指定新路径复测。

    python evals/choice_pair.py first.jsonl
    python evals/choice_pair.py direct.jsonl --direct
    python evals/choice_pair.py fresh.jsonl --direct --fresh
