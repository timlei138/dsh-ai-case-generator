#!/usr/bin/env python3
import sys
from openpyxl import load_workbook

EXPECTED = ["AI自动执行", "人工验证_待确认"]

def validate(path):
    wb = load_workbook(path, data_only=False)
    errors = []
    if wb.sheetnames != EXPECTED:
        errors.append(f"工作表必须且仅能为: {EXPECTED}")
    if len(wb.worksheets) == 2:
        headers = []
        for ws in wb.worksheets:
            headers.append([c.value for c in ws[1]])
        if headers[0] != headers[1]:
            errors.append("两个工作表的表头不一致")
    return errors

if __name__ == "__main__":
    issues = validate(sys.argv[1])
    if issues:
        print("\n".join(issues))
        raise SystemExit(1)
    print("PASS")
