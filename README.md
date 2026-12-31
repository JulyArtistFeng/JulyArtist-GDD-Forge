# JulyArtist-GDD-Forge

**从一句游戏创意，到玩家手里真正发生的那一刻。**

JulyArtist-GDD-Forge 是贯穿创意、设计、开发与试玩的 AI 游戏设计助手。把点子变成可玩的规则、剧情台本、视听方案和可验收的开发任务，帮助 AI 编程助手追查玩法回归、保护旧存档、控制制作规模。引擎中立，按需使用。v6.2.1 把首次试玩的视听品质写进开发交接。此前新增[从商店承诺倒推开发计划、试玩边界与场景性能预算](references/67-release-and-rendering.md)。v6 系列引入分阶段开发交付和依赖检查。

[开始使用](SKILL.md) · [本版变化](CHANGELOG.md) · [模式测试](evals/README.md#design-mode-smoke-cases) · [历史评测](evals/REPORT-v6.8.0.md) · [English guide](#english-guide) · [MIT](LICENSE)

## v7.7.0 · 核验玩家何时会改变选择

走冰面近路还是绕行公路？先固定两条路线的收益和暴露时间，只改变玩家出发前能看到的风力。用 [双行动核验](references/62-original-play.md#check-a-claimed-reversal) 分别算出两条路线在两种风力下的结果，区分真正的选择反转、平手和收益差缩小。仅适用于两个合法行动和已知线性成本。[复测记录与适用范围](evals/REPORT-v7.7.0.md)

## v7.6.0 · 单关教学与规则验证

只设计一个固定规则的教学关时，先确定教学动作，倒推终局，再回放一条合法解。单箱转向练习可用 `python scripts/tutorial_layout.py --build R U 2 2` 生成地图和解法。[单关指南](references/75-tutorial.md)包含检查已有地图的方法。完整试玩版仍需覆盖第一阶段。

开放创意增加场景替换检查，观察玩家决策是否随设定改变。制作规划区分已批准范围、建议、延后项和未知产能。短篇交付保留已批准范围与未知条件，只改文案时可直接返回替换文字。详见[候选版三题回归及局限](evals/REPORT-v7.6.0-rc.3.md)。该测试未做独立盲评。

## v7.5.0 · 试玩版就是完整第一阶段

[划分开发阶段](references/57-scope-and-ai-deliverability-management.md)时，可以适当减轻第一阶段的工作量，让玩家更早看到初期成果。例如先做一条能接单、运货、结算、再玩的航线，把其他航线排到后续阶段。估算时计入美术、声音、存档和测试，保留完整玩法与质量要求。

第一阶段列入设计的内容，试玩版全部保留。开场、单关和主线路线可以先做内部测试。即使主线能通关，只要阶段内的支线、可选玩法或读档回访还有缺项，就继续标为内部开发构建。排期紧时调整开发顺序，不能另做缩水版，也不能把未完成项悄悄挪到下一阶段。

[交接与验收指南](references/68-first-player-preview.md)要求从同一份阶段清单逐项核对实机结果。旧试玩记录需补交第一阶段清单和同一构建的验收证据。[示例](examples/preview/preview.json)故意留有缺项。完整阶段验收与商店公开发布分别判断。

## v7.4.0 · 概念图先对齐 GDD

先按剧情、进度与操作推演一个确实能发生的画面，再出图。参考图选了光影、镜头和界面布局，就只沿用这三项。参战者、形态、格位、提示与可用指令逐项查设计和存档。出图后独立读图，画面再漂亮，违反规则的部分也得重做。被淘汰的画稿可保留适用的视觉元素。

- [操作步骤与英文说明](references/74-concept-fidelity.md)覆盖单张、批量、跨阶段与变更后复查。
- [两个相邻状态的例子](examples/concepts/desk.json)与[验收边界](evals/REPORT-v7.4.0.md)演示可选的本地核对工具。旧版视觉交接格式兼容。
- 升级请同步更新入口与 references 目录。使用工具时也要更新 scripts 目录。

## v7.3.0 · 完整策划、规则增补与局部修改

- “写一页完整 GDD”或“重写现有游戏的完整策划”先做完整设计，保留代表性选择、整局推演、视听反馈与制作验收。短篇压缩表述，自由模式保留创作空间。
- “调整船票上限”对照新旧结果，追踪关卡、结局、提示和旧档。默认只交付受影响部分。
- “改按钮文案”直接局部检查。上一轮的发布流程不会自动延续。显式要求和项目规定优先。

[同题对照、设计样例与测试局限](evals/REPORT-v7.3.0.md)。升级请同步更新入口与 references 目录。

## v7.2.0 · 日常小改默认局部验证

上一轮刚发布，这轮说“拾取提示上移 8px”，只检查相关布局、遮挡和相邻状态。再说“显示时间缩短 0.2 秒”，复用有效上下文，检查新时长与重复触发。无需重新出图、录屏或打包。

共享规则、旧档兼容或回归失败时沿依赖扩大检查。项目强制检查照常执行。需要完整验收时可直接说“按发布流程验收”。升级时请同步更新 SKILL.md 和 references 目录。

## v7.1.0 · 规则与数值复核

写完整设计时，用一个满足条件和一个差点满足条件的例子核对关键规则。给出一段可复算的核心数值过程，说明特色玩法怎样改变玩家的选择。专项资料先查需要的章节。简短创意仍可只答一句。

[查看测试范围与局限](evals/REPORT-v7.1.0.md)

## v7.0.0 · 自适应设计模式

直接说明想要的工作方式。默认使用 Auto，无需先选模式。它按交付目标和出错后果判断。比如“画三个存档点剪影”用自由创作，“设计存档点的使用规则”用均衡，“一句话说清如何防止坏档”用严谨。意图不明确时先用均衡，遇到高风险部分再加强检查。四种模式共享同一套参考资料，都遵守已确认的设定、交付范围和输出格式。

| 模式 | 什么时候用 | 例子 |
|---|---|---|
| Auto 智能调节 | 按段落切换深度 | 给渡船游戏想个奇幻点子，再写断线扣票的验收标准。 |
| Free 自由创作 | 探索创意，省去可选清单 | 自由创作模式，只用一句话写出无战斗的渡船玩法。 |
| Balanced 均衡 | 说明决策、玩法实例和取舍 | 均衡模式，演示一轮靠岸选择。 |
| Strict 严谨 | 检查边界、依赖、恢复与验收 | 严谨模式，检查重复扣票和存档恢复。 |

可以混用，例如“全篇均衡，剧情自由创作，存档部分用严谨模式”。局部要求只影响指定部分。同一范围以内最近一次明确要求为准。默认仅本次生效，说“接下来都用严谨模式”可在当前对话上下文中延续，说“恢复 Auto”即可切回。严谨模式也能只答一句，未实测的内容仍需注明。

## v6.8.0 · 概念图与实机一致性

能直接采用的概念稿，就按选定部分落地。将同一主体的造型、姿态、站位、环境和界面分别绑定到依据图，逐项记录采用与舍弃的细节。拆出可复用的题匾、图标和控件，保留实际文本与操作。每个状态都要核对实机，修正差异后复测。项目特例只在对应项目生效。[对照流程与记录](references/73-visual-targets.md#carry-a-design-through-every-appearance)可与 GameDev Forge 共用。

## v6.7.0 · 读完设计，先出画面

先从整份设计找出玩家会经过的场景与操作，用[画面流程](references/73-visual-targets.md)生成并检视地图、操作界面、核心交互与结果等实图。用完整容量和长文本检查布局，量人物、图标和文字的可见大小，再把图片与尺寸交给开发。开发后按相同状态复测。配套的 [GameDev Forge](https://github.com/JulyArtistFeng/JulyArtist-GameDev-Forge) 可直接读取同一份记录。

## v6.6.3 · 移动镜头复查

用[镜头检查](scripts/pan_check.py)分别追踪地形、独立陈设、固定提示和鼠标热区。检查转向、停步和小窗口下的漂移，复核角色缩放、透明边缘和遮挡前的身高。[执行方法与限制](references/72-scene-and-actor-review.md#follow-a-moving-camera)

## v6.6.2 · 复查动态是否合理

[场景复查](references/72-scene-and-actor-review.md)增加水流方向、待机肢体稳定性和昼夜光源检查。用[流向检查](scripts/flow_check.py)对比连续帧与倒放结果。像素变化量只用于定位，最终需要复看动作。

## v6.6.1 · 环境动态复查

固定镜头，对照溪流与石阶、树梢与树干，检查该动的区域是否冻结、静物是否跟着晃动。新增 [motion_check.py](scripts/motion_check.py) 和[分区设置示例](references/72-scene-and-actor-review.md)。世界陈设按用途取舍，保留视线和行走空间。分区差异仅帮助定位，最终仍需在移动、折返和减弱动态时回看实机画面。

## v6.6.0 · 场景与角色复评

[场景、角色与镜头](references/72-scene-and-actor-review.md) 从参考录像中提取可复查的动作。检查场景留白、可交互陈设、走位、朝向、倒地、恢复和个体外观。附带 [projection_check.py](scripts/projection_check.py)，用于比对可视地面与脚点在多种视口下的位置差。脚本只校验给定数据。

## v6.5.0 · 试玩闭环

[基础功能与跨系统验收](references/71-playable-loop.md) 从玩家能完成的目标推导最小系统，追踪参考代码中的操作、状态与视听反馈。新增 scripts/route_check.py，可独立检查整份回放日志。

## v6.4.0 · 连续体验复评

[连续体验检查](references/70-sequence-review.md) 对照操作顺序和界面分区，逐段复查待机、出手、命中、恢复和重复声音。旧版首次试玩记录需补充 sequence，详见示例。

## v6.3.0 · 自主试玩与返工

[实机复评](references/69-playable-review.md) 从审美、成熟方案、资源选择、世界合理性、自主试玩和主动返工六个方面检查可玩版本。先偏离攻略操作，再修复并复测原操作和相邻操作。旧版首次试玩记录需补充 alternate_route、观察方法、证据与 repairs，详见[字段说明](references/68-first-player-preview.md)。

## v6.2.1 · 第一次请人试玩之前

首个可玩场景直接用正式版美术、音乐和制作管线。先定首屏与第一段声音，再围绕它做最小交互。用第二个场景验证同一资源无需重做就能继续用。专为试玩搭建、计划推倒重来的包装不能通过。灰盒用于内部验证。从 v7.5.0 起，小场景只用于内部验证，试玩交付覆盖完整第一阶段。用户明确想先看粗模时，按约定提供专项评审。

[首次试玩交付规则](references/68-first-player-preview.md) 会进入 GDD、AI 开工指令和阶段验收。开发者先亲自检查同一版本的实机画面、连续操作与游戏内声音。缺件时继续打磨或说明阻塞，不以“后面会换正式素材”代替完成。

运行 `python scripts/preview_check.py examples/preview/preview.json` 应返回 BLOCK。工具检查记录完整性，审美与听感仍需实际观看和聆听。

## 可以拿它做什么

如果你写过“让这一场更感人”，却不知道程序、美术、编剧和作曲各自该改什么，JulyArtist-GDD-Forge 可以把这句话变成一个能操作、能讨论、能拿去试玩的场景。它也能读已有的设计、代码和反馈，帮助你找出游戏偏离原意的地方。

| 你现在遇到的问题 | 可以交给它的工作 | 你能拿到什么 |
|---|---|---|
| 只有一句点子 | 找到核心乐趣，判断经典玩法是否值得改 | 可走一遍的规则、例局、失败与重试、保留原版的条件 |
| 世界观很大，玩家不知道做什么 | 从玩家动作和动机重排节奏，梳理主支线与资源 | 游戏设计文档（GDD）、循环、成长曲线、关卡与经济假设 |
| 剧情像任务说明书 | 区分人物声音、没说出口的目的和当时能知道的事实，判断何时需要视觉小说（VN）式演出 | 逐场台本、选项与代价、跳过处理、后续回声、双语校对要点 |
| 美术、音乐和玩法各讲各的 | 围绕一次输入安排构图、动作、音效、音乐进退和静音替代 | 一个关键场面的演出方案和可验证的反馈时序 |
| 准备交给 AI 写代码 | 明确状态由谁维护、数据如何变化、边界情况和失败后怎样恢复 | 小范围开发任务、数据约定、验收案例、回退方案 |
| 更新后手感变差或任务卡死 | 对照旧版本、玩家输入、日志与存档，区分规则错误、提示误读和激励问题 | 最短复现、首个可见差异、修复范围、回归测试 |
| 功能越堆越多 | 比较保留、复用、调整、扩展和延后，核对预算与依赖 | 需保护的内容、值得放弃的工作、重新开工的具体条件 |

## 一件小事，怎样贯穿设计和开发

渡船靠岸，最后一位乘客没有来。玩家可以亲手收起跳板。

**写设计时**，先决定玩家有没有权利继续等。若等待是自愿的，就让收板随时可用。给等待颁成就会改变动机，离船寻人会改变故事承诺。木板碰响和跳板抬起已经能交代离开。

**写代码时**，先约定真正提交离开的时点。收板输入只提交一次，音效结束不负责修改航程。分别试立刻离开、久等后离开、连按、静音，以及收板前后重新载入。给出这些条件后，开发助手可以直接写针对性的测试。

**看试玩时**，五个人停留可能是在道别，也可能是以为还要等剧情。先问“你当时觉得还能做什么？”若玩家只是没发现收板操作，改提示。若他们知道可以走，仍愿意等，保留这一刻。

**也有应该花大钱的地方。** 合唱游戏若只能点亮两扇窗，玩家听不见自己对音乐的影响，值得把制作预算放在能分开控制的声部上。让玩家提前邀请邻居托住尾音，或晚一点让独唱唱清最后一个字。第二次玩时，观察他能否有意指挥出不同的收尾。

## 已经在开发了，怎么用

把现有规则、最短复现和能提供的实际材料交给助手。可以只给一个函数、两段日志或一个存档样例。以下请求可以直接改成你的项目内容。

> 使用 JulyArtist-GDD-Forge。先读当前关卡和存档规则。把一次性奖励改成可重复挑战，保持首次奖励唯一。已授权改代码。先写能复现重复领奖的测试，再改最小范围，验证旧档、失败重试和重复加载。不要重写整份 GDD。

> 使用 JulyArtist-GDD-Forge。玩家说按键没反应。请对齐输入、判定、画面、声音与下一次可操作时点。只诊断，列出证据和还不能确定的部分。

> 使用 JulyArtist-GDD-Forge。做一个经典贪吃蛇的小原型，保持一根手指能玩。若原规则已经够好就保留。若有值得尝试的巧思，用一次具体走位说明收益和代价。

这套方法尤其适合维护跨剧情、数据、表现和存档的改动。只修拼写、改变量名、处理明确的编译错误时，直接完成通常更合适。默认提供设计和审查，明确要求实现时才进入代码工作。它依靠当前助手可用的编辑器、引擎和测试环境，不会后台自动运行。

## 快速开始

1. [下载仓库](https://github.com/JulyArtistFeng/JulyArtist-GDD-Forge/archive/refs/heads/main.zip) 或用 Git 克隆。保留 SKILL.md、references 和 scripts 的相对位置。
2. 支持 Skill 的助手可按其约定将目录命名为 `JulyArtist-GDD-Forge` 放入技能目录。其他助手可直接打开仓库，要求先读 [SKILL.md](SKILL.md)，再按需读相关章节。
3. 给出目标、不可改的内容、现在所处的阶段和想收到的成果。已定的引擎和平台继续沿用，没定就先保持开放。可只要一段对白、一个玩法或一次开发审查。
4. 只读设计无需安装 Python 或其他 Skill。运行下方工具时使用 Python 3.12 或更新版本。外部推荐均可替换，采用前重新核对许可、维护情况、兼容性与切换成本。

## v6.1.0 · 怎样判断可以开工

“已完成”在 v6 必须说清对哪个阶段成立。**能开始写第一个系统、全量数据可接入、已经在目标设备上跑通**，分别需要不同证据。进入正式交付时，AI 要给出唯一入口、事实归属、稳定 ID、依赖、可失败的验收、恢复路径与未覆盖范围。普通创意或短文案依旧可以直接回答。

例如音乐游戏能通过一个和弦开门。重复弹奏和读档都不应多开一次门。规则测试通过后，程序可以先做逻辑，最终混音仍要等实际试听。下面的第一个命令只检查规则目标，第二个检查完整交付并按设计返回 1。

```sh
python scripts/handoff_check.py examples/handoff/handoff.json --target rules
python scripts/handoff_check.py examples/handoff/handoff.json
```

**从 5.x 升级** 保留项目已有 ID、引擎、资产和测试。按[交付与迁移说明](references/66-production-handoff.md)在副本上整理权威来源。旧版检查仍可用，原来一句“全部通过”不能直接转成 v6 的跨阶段结论。机器清单可选，无需重写已有工程。

## v5.12.0 环境与视听

**风吹过树林时，树叶可以动。玩家正靠一片叶子的颤动找路时，整片林子一起动就会淹没线索。**

[环境与视听反馈](references/65-environment-and-feedback.md) 把环境变化、玩家动作和判定结果放在一起考虑。水体、树叶、粒子、音效、扫描素材和图片转模型都是可选手段。需要哪个就用哪个。

- 让树干稳住、叶团错峰，让水纹出现在真正接触水面的位置。环境变化可以提供信息，也可以只为好看。
- 一次收信可以只响一声。连投时先听清下一次开盖，再决定保留多少余音。比较烘焙、实时与粒子方案时，分别看首次加载、连续播放和密集场面。
- [小工具](scripts/cue_check.py) 检查静音、减少动态与低画质同时开启时，关键提示是否仍覆盖需要它的时段。输入是自己声明的时间表，结果不能代替实机观察。
- [资料核对与对照评测](evals/REPORT-v5.12.0.md) 记录通用选择标准、权利边界、适用条件和局限，不将研究对象列为当前依赖。没有新增外部依赖。

```sh
python scripts/cue_check.py examples/probes/ferry-cues.json
```

示例中，渡船对准码头时，两半标记合成一个完整的环。拿掉静态环，单独关闭声音、动态或反光都没有问题，三项同时关闭时，玩家从第 8 个模拟刻度起失去靠岸提示。用 `python evals/replay_feedback.py` 可重放这个反例。

## v5.11.0 创作取舍与开发回归

- [创作取舍](references/64-creative-judgment.md) 把玩法、编剧、视听和制作成本放进同一个具体选择。给出足以推翻建议的观察，也允许结论是保留现状。
- [开发中的回归诊断](scripts/trace_check.py) 按顺序对照两个版本，找到首次记录到的差异。缺失步骤和顺序不同会单独报告。
- [三组真实回答对照](evals/REPORT-v5.11.0.md) 保留直接作答、v5.10.0 和新版的优点与不足。上版的[原创玩法](references/62-original-play.md)、[小模型推演](references/63-play-evidence.md)、[人物声音和本地化](references/50-dialogue-voice-and-localization-qa.md) 均保留。

## 一个能运行的开发例子

双人机关要求双方按住才开门。客机松手后门还开着。下面的示例在同一个初始状态、相同操作顺序下，比较正确记录与故意构造的故障记录。

```sh
python scripts/trace_check.py examples/probes/bridge.json examples/probes/bridge-stale.json
```

预期输出为 `DIFF`，退出码 1。第一个差异出现在 `B-release#1` 的 `B.receivedOpen`。权威端已经关门，客机收到的值仍为开。先检查这段传递，再看动画和碰撞。它无法单凭这两份文件认定具体网络原因。

自备 JSON 时，两边用相同的 `scenario` 标明初态，在 `steps` 中给每次输入唯一的 `event`，将 `observe` 写成按因果顺序排列的名称和值对。值只用字符串、布尔值或有限数。只选需要精确核对的字段，先对齐单位、时钟和浮点精度。匹配返回 0，差异返回 1，输入不合法或记录不齐返回 2。工具不会自动给引擎插入日志。

## English guide

**v7.5.0** allows a lighter first stage during planning so players can see results sooner. It requires the complete first stage for a demo. Check every approved Stage 1 item against the same build, including optional paths. Keep partial builds internal. Public distribution needs separate review.

**v7.4.0** checks a reachable game state before the first concept prompt, then compares the resulting frame against the design and the selected visual roles separately. [Workflow and optional local tooling](references/74-concept-fidelity.md).

Version 7.1 checks exact triggers against near misses, traces one numerical loop in a full design and looks up specialist sections by need.

### Optional design modes

**Auto** infers intent and risk from the requested outcome. Ambiguous requests start at Balanced. Length limits affect presentation independently. Auto defaults to exploration for ideas, playable examples for mechanics and rigorous checks for commitments and handoff. Request **Free** for expressive concepts, **Balanced** for a worked decision and tradeoff, or **Strict** for dependencies, failure paths, recovery and acceptance. All preserve canon, scope, format and evidence limits.

Try “Use Balanced throughout, Free for dialogue and Strict for save migration.” Local overrides end with their section. The latest explicit choice at the same scope wins. Choices apply to one request unless you specify an ongoing preference in context. Say “return to Auto” to reset.

JulyArtist-GDD-Forge helps AI assistants turn a game idea into playable rules, scenes, audiovisual direction and implementation tasks. Use it throughout development to review a change against the intended player experience, compare recorded behavior and test recovery after interruption. It respects approved technology and scope. Request code changes explicitly. Start with [the entry point](SKILL.md) and load only the references relevant to your task.

Version 6.2.1 requires production asset reuse. Version 6.2 distinguishes internal builds from a crafted first player experience. Version 6.1 adds release planning, calendar checks and profiling guidance for signature scenes. Version 6 changes the production handoff. Separate readiness to implement a slice, full integration and verified play on actual devices. See [migration](references/66-production-handoff.md) and the [scoped example](examples/handoff/handoff.json). Existing validators remain available.

Version 5.12 added [environmental motion, audiovisual feedback and asset decisions](references/65-environment-and-feedback.md). Test overlapping accessibility and quality settings with a small [cue availability checker](scripts/cue_check.py). No engine or external library is required.

Version 5.11 added [creative judgment](references/64-creative-judgment.md) and ordered trace comparison. Keep a moment that works, repair a specific gap, or spend more where scale is essential. For a small, well-specified programming task, direct implementation may be enough. The [previous coding trial](evals/REPORT-v5.10.0.md) found 412 successful transition checks in each arm. It established no general speed advantage.

<details>
<summary>Developer tools, verification and evidence</summary>

See [applicability contracts](references/58-applicability-and-platform-contracts.md) before migrating manifests. Existing game files are not auto-migrated. All original examples remain unchanged as legacy compatibility fixtures.

For existing-file cleanup, follow [document hygiene](references/59-document-hygiene-and-current-baseline.md). Declare canonical/entry/summary/generated roles and known obsolete literal terms, then run:

```bash
python scripts/document_hygiene.py scan --root <document-root> --manifest <manifest.json> --report <fresh-report.json>
python scripts/document_hygiene.py plan --root <document-root> --manifest <manifest.json> --report <fresh-report.json> --ids <reviewed-id> --output <fresh-plan.json>
python scripts/document_hygiene.py apply --root <document-root> --manifest <manifest.json> --plan <fresh-plan.json> --output-dir <fresh-candidate-dir>
```

Paths are relative to the selected root, output parents must exist, and outputs must be fresh. Inspect findings and `limits.near_complete`, even on exit0. Automatic plans remove only reviewed exact ordinary-prose duplicates within one section; protected rules/examples, near copies, conflicts and history require contextual edits. Complete authorized source updates after validating candidates and rebuild generated books. [Three retained forward tasks](evals/document-hygiene/README.md) demonstrate removal, reconciliation and preservation.

## Validation

Python 3.12+ is supported. Auditors and the eval runner use the standard library. Install the development dependency to validate the published JSON Schemas:

Use UTF-8 Python I/O when running the evidence scorer on Windows (`$env:PYTHONUTF8="1"` in PowerShell). CI sets this explicitly so Chinese quotations can be written to its logs without a locale-dependent encoding failure.

```bash
python -m pip install -r requirements-dev.txt
python scripts/repo_audit.py
python scripts/play_probe.py --input examples/probes/key.json
python scripts/play_probe.py --input examples/probes/orchard.json
python -m compileall -q scripts
python -m unittest discover -s scripts/tests -v
python scripts/presentation_audit.py --input examples/presentation/lingyou-presentation.sample.json
python scripts/content_coverage_audit.py --input examples/coverage/coverage.sample.json
python scripts/narrative_audit.py --input examples/narrative/narrative-qa.sample.json
python scripts/adaptive_music_audit.py --input examples/audio/adaptive-music.sample.json
python scripts/project_profile_audit.py --kind technology --input examples/technology/technology-profile.sample.json
python scripts/project_profile_audit.py --kind scope --input examples/scope/scope-baseline.sample.json
```

Without the development dependency, schema unit tests explicitly skip. CI installs it and must run them; a local skipped run is not a schema-validation pass.

## Evaluation

Read the [procedure](evals/README.md) and [v6.2 scope](evals/REPORT-v6.2.1.md). To verify retained evidence and run the original programming exercise use the following commands.

```sh
python evals/replay_handoff.py
python evals/replay_feedback.py
python evals/replay_judgment.py
python evals/replay_direction.py
python evals/replay_invention.py
python evals/dev-trial/replay.py
python evals/trace_invention.py
```

Historical reviews use the sources that produced them. These commands never generate new reviews. Source changes require a fresh snapshot and applicable evaluation.

## Layout

For v7.1.0, a main-branch push whose commit message contains `[release v7.1.0]` publishes the GitHub Release only after the full quality matrix succeeds. The publication job alone receives ephemeral `contents: write`; it releases the exact checked head and refuses to overwrite a different existing tag.

| Path | Purpose |
|---|---|
| `SKILL.md` | Compact entry and conditional routing |
| `references/43–73` | Specialized design, narrative, research, workflow, applicability, document hygiene, feature selection, artistic direction, invention, play trials, creative judgment, environmental feedback, production handoff and playable review |
| `references/schemas`, `references/templates` | Data contracts and optional authoring starters |
| `scripts`, `scripts/tests` | Auditors, eval runner, distribution checks and regressions |
| `examples` | Legacy manifests and small playable models |
| `evals` | Prompts, rubric, original generated artifacts and evidence-backed reviews |
| `.github/workflows/quality.yml` | Cross-platform Python and eval regression CI |

## Research and rights

External dependencies and services are optional. Evaluate them only when a project has a demonstrated capability gap. Verify the exact version, first-party documentation, license scope, compatibility, security, privacy and integration cost before approval. Keep original implementation and existing project capabilities as the default; disclose unknowns when verification is unavailable.

Separate pattern learning from source/asset/story reuse. Decompilation or missing/unclear licenses confer no default copying or commercial distribution permission.

## Evidence limits

A structural audit proves selected fields, references and invariants. A model-judged output eval adds design/editorial evidence, subject to reviewer error and model-family bias. Neither proves fun, balance, native fluency, runtime correctness or target-device performance. Those require the appropriate independent editorial review, playtesting and engine/device verification.

License: [MIT](LICENSE).

</details>
