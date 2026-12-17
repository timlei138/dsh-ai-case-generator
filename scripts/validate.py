#!/usr/bin/env python3
"""校验测试用例 Excel 的确定性规则（表头、编号、步骤/预期对应、名称长度）。

用法:
  python validate.py <workbook.xlsx>              # 需求生成流程：模板结构，单表即可
  python validate.py <workbook.xlsx> --two-sheets # 转换流程：只允许 AI自动执行 / 人工验证_待确认 两个工作表

输出 JSON: {"valid": bool, "errors": [...], "warnings": [...], "count": int}
"""
import json
import sys

from openpyxl import load_workbook

HEADERS = [
    "适用SKU PRC/ROW",
    "适用分支LTE/WIFI",
    "模块",
    "用例编号",
    "测试类型",
    "用例名称",
    "用例等级",
    "预置条件",
    "测试步骤",
    "预期结果",
    "执行方式（自动化还是人工）",
]
COL_ID, COL_NAME = "用例编号", "用例名称"
COL_STEPS, COL_EXPECT = "测试步骤", "预期结果"
COL_MODE = "执行方式（自动化还是人工）"
TWO_SHEETS = ["AI自动执行", "人工验证_待确认"]
DEFAULT_MAX_STEPS = 10
MANUAL_MARKERS = ("待确认", "人工")


def numbers(text):
    """按行解析 1. / 1、/ 1.1 形式的编号，返回整数列表。"""
    out = []
    for line in str(text or "").splitlines():
        head = line.strip().split(".", 1)[0].split("、", 1)[0]
        if head.isdigit():
            out.append(int(head))
    return out


def check_sheet(ws, errors, warnings, seen):
    header = [str(c.value or "").strip() for c in ws[1]]
    if header != HEADERS:
        errors.append(f"工作表「{ws.title}」表头或列顺序不一致")
        return 0
    count = 0
    for row in ws.iter_rows(min_row=2, values_only=True):
        rec = dict(zip(HEADERS, row))
        cid = str(rec.get(COL_ID) or "").strip()
        name = str(rec.get(COL_NAME) or "").strip()
        steps_text = str(rec.get(COL_STEPS) or "")
        expect_text = str(rec.get(COL_EXPECT) or "")
        if not cid and not name and not steps_text and not expect_text:
            continue
        count += 1
        line = ws.title
        if not cid:
            errors.append(f"{line}: 缺少用例编号")
        elif cid in seen:
            errors.append(f"{line}: 用例编号重复 {cid}")
        else:
            seen.add(cid)
        if not 6 <= len(name) <= 19:
            errors.append(f"{line}/{cid or '?'}: 用例名称需 6–19 个汉字，当前 {len(name)}")
        s, e = numbers(steps_text), numbers(expect_text)
        if not s or s != list(range(1, len(s) + 1)):
            errors.append(f"{line}/{cid or '?'}: 测试步骤编号不连续或格式不合规")
        if s != e:
            errors.append(f"{line}/{cid or '?'}: 步骤与预期未一一对应（步骤编号 {s}，预期编号 {e}）")
        if len(s) > DEFAULT_MAX_STEPS:
            warnings.append(
                f"{line}/{cid or '?'}: 步骤数 {len(s)} 超过默认上限 {DEFAULT_MAX_STEPS}，"
                "需确认属于 R05 允许的连续业务流程或 R10 页面完整性用例"
            )
        mode = str(rec.get(COL_MODE) or "")
        if ws.title == "AI自动执行":
            if any(m in mode for m in MANUAL_MARKERS) or "待确认" in steps_text:
                errors.append(f"{line}/{cid or '?'}: AI自动执行页含人工/待确认标记")
        elif ws.title == "人工验证_待确认":
            if not any(m in mode for m in MANUAL_MARKERS) and "人工" not in str(rec.get("测试类型") or ""):
                warnings.append(f"{line}/{cid or '?'}: 人工验证页未写明人工原因/分类")
    return count


def validate(path, two_sheets):
    wb = load_workbook(path, data_only=False)
    errors, warnings, seen = [], [], set()
    if two_sheets:
        if wb.sheetnames != TWO_SHEETS:
            errors.append(f"工作表必须且仅为 {TWO_SHEETS}，当前 {wb.sheetnames}")
    count = 0
    for ws in wb.worksheets:
        count += check_sheet(ws, errors, warnings, seen)
    return {"valid": not errors, "errors": errors, "warnings": warnings, "count": count}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print("用法: python validate.py <workbook.xlsx> [--two-sheets]")
        raise SystemExit(2)
    result = validate(args[0], "--two-sheets" in sys.argv)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
