# v5.12.0 · 环境、视听反馈与素材取舍

## 资料核对 · 2026-12-14

这是方法评审。没有复制外部代码、美术或音频，没有安装插件、批量领取、代签条款、提交私人项目或运行第三方工程。工具名只作可替换候选。引用固定到审阅时的提交，实际采用前重新核实版本、依赖、素材条款和设备成本。

| 资料 | 结论与落点 | 限制 |
|---|---|---|
| [PixelFX](https://github.com/winkidney/pixelfx-godot/blob/88eeaaf3033987843265eb81f6061510c0dd664d/README.md) · [编排](https://github.com/winkidney/pixelfx-godot/blob/88eeaaf3033987843265eb81f6061510c0dd664d/godot/skills/pixelfx-godot/SKILL.md) · [音效](https://github.com/winkidney/pixelfx-godot/blob/88eeaaf3033987843265eb81f6061510c0dd664d/godot/skills/pixelfx-godot/references/sound.md) · [粒子制作](https://github.com/winkidney/pixelfx-godot/blob/88eeaaf3033987843265eb81f6061510c0dd664d/godot-particle/docs/AUTHORING.md) | DISTILL。将动作、接触、目标反馈和恢复一起看。作者列出 244 项，其中 179 项配音、65 项有意静音。重复时让出重要声音。比较实时绘制、烘焙、粒子和混用，区分首次开销与稳定帧耗。 | [MIT](https://github.com/winkidney/pixelfx-godot/blob/88eeaaf3033987843265eb81f6061510c0dd664d/LICENSE) 与 [例外](https://github.com/winkidney/pixelfx-godot/blob/88eeaaf3033987843265eb81f6061510c0dd664d/NOTICE.md) 分读，展示字体不在项目 MIT 范围内。作者桌面测试不能保证本项目手机结果，数量与性能均未独立实测。 |
| [像素水体](https://github.com/winkidney/pixel-art-water-vfx-demo/blob/ed07ad1e7790f2e3aa8f3b13c212928d58d64321/README.md) · [技术说明](https://github.com/winkidney/pixel-art-water-vfx-demo/blob/ed07ad1e7790f2e3aa8f3b13c212928d58d64321/docs/water-vfx-design.md) · [复盘](https://github.com/winkidney/pixel-art-water-vfx-demo/blob/ed07ad1e7790f2e3aa8f3b13c212928d58d64321/docs/water-vfx-retrospective.md) | DISTILL。清理底图中将重复出现的动态层，拆分水域、接触、前景和反射锚点。固定机位比较静态、动态、日夜和低配，保留重置与命名预设。 | [代码许可](https://github.com/winkidney/pixel-art-water-vfx-demo/blob/ed07ad1e7790f2e3aa8f3b13c212928d58d64321/LICENSE) 和 [素材来源](https://github.com/winkidney/pixel-art-water-vfx-demo/blob/ed07ad1e7790f2e3aa8f3b13c212928d58d64321/docs/assets/README.md) 分开。视觉深度经过场景校准，不能推导通行。未核对外部打包文件与此公开版本是否相同。 |
| [SpriteCook 树叶行波](https://www.spritecook.ai/blog/pixel-art-trees-wind-animation) · [岸线距离场](https://www.spritecook.ai/blog/2d-water-shoreline-distance-field) | DISTILL。根部稳定、松散部分分组，按世界位置错峰，阵风之间允许停歇。用同一岸线数据控制多个表现层。 | 来自公开教程，不复制脚本或照搬参数。水岸距离不等于实际水深。 |
| [Pixal3D](https://github.com/TencentARC/Pixal3D/blob/f7cf38429b0bd264f1995f0f8743a88b1c728b94/README.md) · [许可](https://github.com/TencentARC/Pixal3D/blob/f7cf38429b0bd264f1995f0f8743a88b1c728b94/LICENSE) · [第三方声明](https://github.com/TencentARC/Pixal3D/blob/f7cf38429b0bd264f1995f0f8743a88b1c728b94/NOTICE) | STUDY_ONLY。单图或多图生成模型可用于原型候选。固定视角项目先比较直接改轮廓与模型转绘，只试一个有代表性的物件。 | 像素对齐指输入图像与三维生成之间的对应关系。不能推断输出符合像素画风或已具备游戏拓扑、碰撞与性能。另核对输入、依赖、权重和输出。 |
| [Quixel 公告](https://quixel.com/news/update-megascans-are-going-free-again) · [Fab 标准许可摘要](https://www.fab.com/eula) | STUDY_ONLY。保留按场景缺口选择、登记来源和许可、统一材质语言的方法。 | 免费范围与购买条款须按具体条目核对。未收到可验证的批量插件版本，不背书自动操作。 |

B 站与社交媒体视频、网盘未作逐帧或逐音轨审查。没有标题或一手资料对应的链接未用于结论。水体和树叶部分另查到公开实现或文字教程。所有示例均为本仓库的文字方案与合成数据。

## 两组短任务

先固定[问题](feedback-prompts.json)，再分别直接回答、读取 v5.11.0、读取本版入口及按需参考。三个独立会话，每个会话两题，每题要求不超过 240 个汉字。[原答](feedback-answers.json)按来源保留。新版作答时入口与参考已就位，命令行检查器另测。以下是维护者知道答案来源后的定性分析。

- **移动邮筒**。三组都把纸屑移开。旧版对早到、晚到和命中结果交代得更清楚。新版区分出手与到达，指出提示要早于最迟出手机会，并检查静音、减动态与低画质同时开启。仍需测实际延迟和逆风轨迹。
- **栅栏**。三组都拒绝在半天内批量换模。新版给出保留现有资产和改用单件样品的条件，旧版的灰度测试值得保留。此题没有证据证明必须使用生成工具。
- 样本很小，未盲评。没有玩家、设备或实际工时数据。不能据此宣称通用质量、速度或成本优势。

## 工具验证

[渡船样例](../examples/probes/ferry-cues.json)使用虚构的模拟刻度。检查两项必要信息在五种配置中的连续可用性，时间范围左闭右开。去掉静态闭环标记，单独关掉声音、动态或反光仍通过，三项都关时在第 8 刻首次缺失。若只剩一刻绳响，仍不能覆盖后续窗口。覆盖测试还包含相邻区间、单刻缺口、错误能力名以及固定种子的 100 次逐刻枚举对照。

运行 `python -m unittest scripts.tests.test_cue_check -v` 和 `python evals/replay_feedback.py`。脚本核对声明与存档材料，不分析实际帧、混音或体验。v5.11.0 和更早的评测按各自的输入恢复，不能借作本版评分。
