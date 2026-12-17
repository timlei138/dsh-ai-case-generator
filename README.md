# 用例生成模式（dsh-ai-case-generator）

一个 DeepSeek Harness（DSH）**agent preset 包**：加载后在 DSH 里多出一个「用例生成」模式，面向 PAD 软件 OS 系统测试架构师，把 PRD / UX / 功能模块 / SKU / 分支 / 研发建议 / 思维导图等需求材料，转化为：

- 用户体验测试用例 Excel + PRD 功能点 Markdown 思维导图 + 覆盖映射（`requirement-to-test-excel`）
- AI 自动化可执行用例 Excel（`manual-to-ai-test-excel`，原用例二次转换）

## 包里有什么

```
cordis.patch.yml                     preset 定义：人格（persona prefix）、工具、技能目录
assets/
  AI_Test_Agent_用例生成模板及要求_V1.2.docx   AI 自动化用例生成要求（R01–R10）
  ASQA 测试用例设计规范V1.0.pdf                测试设计规范
  用例模板.xlsx                               Excel 模板
skills/
  requirement-to-test-excel/        需求 → 测试用例 Excel + 功能点思维导图
  manual-to-ai-test-excel/          现有用例 → AI 自动化可执行用例 Excel
```

## 安装

要求：已安装 DSH（含 Web 版 `dsh web`），Python 3.10+ 用于技能里的校验脚本。

**① 拿到这个包**（clone 到任意目录，或直接作为 GitHub 依赖安装）：

```powershell
git clone https://github.com/timlei138/dsh-ai-case-generator.git <你的目录>\dsh-ai-case-generator
```

**② 挂进 profile**（以 `web` 为例，换成你自己的 profile 名）：

```powershell
dsh plugin --profile web add "link:<你的目录>\dsh-ai-case-generator"
```

也可以在 DSH 网页端的「插件管理」里安装。

**③ 把包名登记进 profile 的 bundles 列表**（不能省，只加依赖不登记，DSH 不会加载它）：

打开 `%USERPROFILE%\.dsh\profiles\web\package.json`，在 `dsh.profile.bundles` 数组里加上：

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

人格（角色、准则、知识来源、Skills 路由）是**静态文本**，写在 `cordis.patch.yml` 的 `persona.config.prefix` 里。
微调时直接改这段文本，**重启 DSH 生效**（不动态加载）。

## 使用

在 DSH 里选「用例生成」模式，然后根据目标调用对应技能：

- 生成新用例：「按这个 PRD 生成用户体验测试用例和功能点思维导图」→ 自动走 `requirement-to-test-excel`
- 转换已有用例：「把这些人工用例转成 AI 自动化可执行用例」→ 自动走 `manual-to-ai-test-excel`

素材（规范 docx/pdf、模板 xlsx）随包放在 `assets/`，技能里用相对路径 `../../assets/` 引用，安装到哪都能用。
