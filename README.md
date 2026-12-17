# 用例生成模式（dsh-ai-case-generator）

一个 DeepSeek Harness（DSH）**agent preset 包**：加载后在 DSH 里多出一个「用例生成」模式，面向 PAD 软件 OS 系统测试架构师，把 PRD / UX / 功能模块 / SKU / 分支 / 研发建议 / 思维导图等需求材料，转化为：

- 用户体验测试用例 Excel（`requirement-to-test-excel`）
- AI 自动化可执行用例 Excel（`manual-to-ai-test-excel`，原用例二次转换）

## 包里有什么

```
cordis.patch.yml                     preset 定义：人格（persona prefix）、工具、技能目录
assets/
  AI_Test_Agent_用例生成模板及要求_V1.2.docx   用例生成要求 R01–R10（必读）
  ASQA 测试用例设计规范V1.0.pdf                测试设计规范
  用例模板.xlsx                               Excel 模板
skills/
  requirement-to-test-excel/        需求 → 测试用例 Excel
  manual-to-ai-test-excel/          现有用例 → AI 自动化可执行用例 Excel
scripts/
  validate.py                       统一的 Excel 校验脚本（表头、编号、步骤/预期对应）
```

## 安装

要求：已安装 DSH（含 Web 版 `dsh web`），Python 3.10+ 且装了 `openpyxl`（校验脚本用）。

**① 拿到这个包**：

```powershell
git clone https://github.com/timlei138/dsh-ai-case-generator.git <你的目录>\dsh-ai-case-generator
```

**② 挂进 profile**（以 `web` 为例，换成你自己的 profile 名）：

```powershell
dsh plugin --profile web add "link:<你的目录>\dsh-ai-case-generator"
```

**③ 把包名登记进 profile 的 bundles 列表**（不能省，只加依赖不登记，DSH 不会加载它）：

打开 `%USERPROFILE%\.dsh\profiles\web\package.json`，在 `dsh.profile.bundles` 数组里加上 `@local/dsh-testcase-generation-preset`：

```json
{
  "dsh": {
    "profile": {
      "bundles": [
        "...",
        "@local/dsh-testcase-generation-preset"
      ]
    }
  }
}
```

**④ 重启 DSH**，在模式/预设列表里就能看到「用例生成」。

## 改人格

人格（角色、规则优先级、知识来源、任务路由、交付）是**静态文本**，写在 `cordis.patch.yml` 的 `persona.config.prefix` 里。
微调时直接改这段文本，**重启 DSH 生效**。

具体的用例生成规则（R01–R10）在 `assets/` 的规范文档里，技能执行步骤在各自的 `SKILL.md` 里；常用口径统一以 docx 为准，避免多处抄写。

## 使用

在 DSH 里选「用例生成」模式：

- 生成新用例：「按这个 PRD 生成用户体验测试用例」→ 自动走 `requirement-to-test-excel`
- 转换已有用例：「把这些人工用例转成 AI 自动化可执行用例」→ 自动走 `manual-to-ai-test-excel`

素材（规范 docx/pdf、模板 xlsx）随包放在 `assets/`，技能里用相对路径 `../../assets/` 引用，安装到哪都能用。
校验脚本 `scripts/validate.py` 也在包根，技能用 `../../scripts/validate.py` 调用。
