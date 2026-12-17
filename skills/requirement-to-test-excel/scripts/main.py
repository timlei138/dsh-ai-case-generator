#!/usr/bin/env python3
import json, sys
HEADERS=["适用SKU PRC/ROW","适用分支LTE/WIFI","模块","用例编号","测试类型","用例名称","用例等级","预置条件","测试步骤","预期结果","执行方式（自动化还是人工）"]
def nums(text):
    out=[]
    for line in str(text or "").splitlines():
        p=line.strip().split(".",1)[0].split("、",1)[0]
        if p.isdigit(): out.append(int(p))
    return out
def validate(data):
    errors=[]; seen=set(); rows=data.get("rows",[])
    if data.get("headers")!=HEADERS: errors.append("模板表头或顺序不一致")
    for i,row in enumerate(rows,2):
        cid=str(row.get("用例编号","")).strip(); name=str(row.get("用例名称","")).strip()
        s,e=nums(row.get("测试步骤")),nums(row.get("预期结果"))
        if not cid: errors.append(f"第{i}行缺少用例编号")
        elif cid in seen: errors.append(f"第{i}行用例编号重复:{cid}")
        seen.add(cid)
        if not 6<=len(name)<=19: errors.append(f"第{i}行用例名称长度不合规")
        if not 2<=len(s)<=7 or s!=list(range(1,len(s)+1)): errors.append(f"第{i}行步骤数量或编号不合规")
        if s!=e: errors.append(f"第{i}行步骤与预期未一一对应")
    return {"valid":not errors,"errors":errors,"count":len(rows)}
obj=json.load(open(sys.argv[1],encoding="utf-8")) if len(sys.argv)>1 else json.load(sys.stdin)
print(json.dumps(validate(obj),ensure_ascii=False,indent=2))
