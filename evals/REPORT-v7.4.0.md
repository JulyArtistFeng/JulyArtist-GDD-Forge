# v7.4.0 概念图与设计的一致性

## 同题复核

一个分拣台有六个挂钩。绿围巾邮差带两个包裹来，挂一个在第三钩。铃响后发货按钮变灰。参考画里有五个挂钩、三名邮差和可点击的发货键。委托只指定暖色轮廓光、人物占比和右侧指令栏。

| 检查 | 直接沿用整幅参考画的风险 | v7.3.0 既有指导 | v7.4.0 的验收 |
| --- | --- | --- | --- |
| 出图前 | 将画中人数当成任务要求 | 要求读设计，查人数、容量和图片职责 | 先推演到铃响前后，写明每项依据、禁止出现的内容与一个相邻反例，再反查最终提示 |
| 选稿 | 光影准确就沿用错误按钮 | 检查方向、数量、可读性与实机对照 | 独立记录看见的事件、角色、格位、按钮与多余内容，逐项比对并分开判断美术质量 |
| 转交 | 反复沿用过时的样稿 | 已有图片、构建摘要和角色规则 | 可将设计摘录摘要与复核图像、选中的全帧目标绑定，保留旧版交换文件 |

这是流程与固定反例的对照。没有独立模型盲测、真人试玩或图像识别实验。不能据此推断美术质量、提速或节省的费用。

## 本地复现

```sh
python scripts/concept_check.py examples/concepts/desk.json --brief ready
python scripts/concept_check.py examples/concepts/desk.json --brief locked
python -m unittest scripts.tests.test_concept_check -v
```

前两个命令给出两个场景及设计摘录的摘要。挂钩容量、邮差外形和发货状态会直接核对 [示例配置](../examples/concepts/desk-rules.json)，修改配置后旧摘录会失效。打开实际图片再写观察记录。以下只示范铃响后的记录，实际需包含 ready 和 locked 两条。占位符需替换成真实文件摘要。

```json
{
  "format": "concept-observations/1",
  "source_sha256": "DESIGN_EXTRACT_HASH",
  "scenes": [{
    "id": "locked", "png": "locked.png", "sha256": "FRAME_HASH",
    "finding": "暖光勾出一条绿围巾，右栏发货键已变灰。第三钩有一包，手里还有一包。",
    "visual_verdict": "matched",
    "observed": {
      "occupied": [3], "hooks": 6, "badge": "1/6", "extras": [],
      "couriers": [{"id":"carrier.1", "scarf":"green", "held":1}],
      "send": "disabled", "bell": "still"
    }
  }]
}
```

测试程序使用临时生成的单色 PNG 容器和手写字段。验证维度包括位置错一格、满容量替代真实占用、造型错误、按钮仍可用、额外道具、反例遗漏、设计过期、图像替换与跨文件关联。观察记录的正确性和设计摘录的完整性仍需对照原始文档与画面。脚本不能从像素自动得出这些事实。
