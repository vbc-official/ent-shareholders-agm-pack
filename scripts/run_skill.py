#!/usr/bin/env python3
"""Python runner and input validator for ent-shareholders-agm-pack."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "018",
  "slug": "ent-shareholders-agm-pack",
  "title": "Tổ chức Đại hội đồng cổ đông thường niên và bất thường",
  "description": "Hướng dẫn lập kế hoạch, chốt danh sách cổ đông, gửi thư mời họp, kiểm tra tư cách cổ đông và soạn thảo bộ văn kiện tổ chức Đại hội đồng cổ đông (ĐHĐCĐ) thường niên hoặc bất thường đúng Luật Doanh nghiệp.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Loại hình Đại hội & Thời gian",
      "detail": "ĐHĐCĐ thường niên hay bất thường; ngày dự kiến tổ chức và địa điểm (hoặc hình thức trực tuyến/kết hợp)."
    },
    {
      "field": "Sổ đăng ký cổ đông",
      "detail": "Danh sách cổ đông, số lượng cổ phần có quyền biểu quyết của từng cổ đông tại ngày chốt danh sách."
    },
    {
      "field": "Chương trình & Tài liệu trình duyệt",
      "detail": "Các tờ trình (Báo cáo tài chính, phân phối lợi nhuận, thù lao HĐQT/BKS, tăng vốn, sửa Điều lệ...)."
    },
    {
      "field": "Quy định riêng trong Điều lệ",
      "detail": "Thời hạn gửi thông báo mời họp (mặc định 21 ngày trước ngày khai mạc) và tỷ lệ thông qua."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Lập danh sách cổ đông có quyền dự họp và chuẩn bị tài liệu",
      "actions": [
        "HĐQT ban hành Nghị quyết triệu tập ĐHĐCĐ và chốt Danh sách cổ đông có quyền dự họp không sớm hơn 10 ngày trước ngày gửi thông báo mời họp.",
        "Hoàn thiện các Báo cáo và Tờ trình của HĐQT, Ban Giám đốc, Ban kiểm soát."
      ]
    },
    {
      "stepTitle": "Gửi Thông báo mời họp đúng thời hạn 21 ngày",
      "actions": [
        "Gửi Thông báo mời họp kèm chương trình, phiếu biểu quyết, mẫu ủy quyền và tài liệu (hoặc đường dẫn tải tài liệu) đến tất cả cổ đông chậm nhất 21 ngày trước ngày khai mạc (trừ khi Điều lệ quy định thời hạn dài hơn).",
        "Tiếp nhận kiến nghị bổ sung nội dung chương trình của cổ đông/nhóm cổ đông sở hữu từ 5% tổng số cổ phần phổ thông trở lên (nếu có) trước ngày khai mạc ít nhất 03 ngày làm việc."
      ]
    },
    {
      "stepTitle": "Kiểm tra tư cách cổ đông và điều kiện tiến hành họp",
      "actions": [
        "Thành lập Ban kiểm tra tư cách cổ đông để xác nhận số cổ phần có quyền biểu quyết tham dự trực tiếp hoặc ủy quyền.",
        "Xác nhận điều kiện tiến hành họp: Lần 1 cần > 50% tổng số phiếu biểu quyết (nếu không đủ, triệu tập lần 2 trong 30 ngày cần >= 33%, lần 3 trong 20 ngày không phụ thuộc tỷ lệ)."
      ]
    },
    {
      "stepTitle": "Điều hành Đại hội, biểu quyết và kiểm phiếu",
      "actions": [
        "Thông qua Quy chế làm việc, Chương trình đại hội và bầu Chủ tọa (nếu Chủ tịch HĐQT vắng mặt), Ban thư ký, Ban kiểm phiếu.",
        "Tiến hành thảo luận, biểu quyết từng vấn đề (lưu ý bầu dồn phiếu nếu bầu thành viên HĐQT/BKS theo Điều 148 LDN) và công bố kết quả kiểm phiếu ngay tại đại hội."
      ]
    },
    {
      "stepTitle": "Hoàn thiện Biên bản họp và Nghị quyết ĐHĐCĐ",
      "actions": [
        "Lập Biên bản họp và Nghị quyết ĐHĐCĐ; có chữ ký của Chủ tọa và Thư ký (hoặc các cổ đông dự họp nếu Chủ tọa và Thư ký từ chối ký).",
        "Gửi Nghị quyết ĐHĐCĐ đến tất cả cổ đông trong vòng 15 ngày kể từ ngày kết thúc cuộc họp (hoặc đăng tải lên website công ty)."
      ]
    }
  ],
  "rules": [
    "Thời hạn họp ĐHĐCĐ thường niên: Trong vòng 04 tháng kể từ ngày kết thúc năm tài chính (có thể gia hạn nhưng không quá 06 tháng nếu được Cơ quan ĐKKD chấp thuận hoặc theo quy định).",
    "Mốc thời gian chuẩn: Chốt danh sách <= 10 ngày trước ngày gửi mời họp; Gửi mời họp >= 21 ngày trước ngày khai mạc; Gửi Nghị quyết <= 15 ngày sau khi kết thúc.",
    "Tỷ lệ thông qua tại cuộc họp (Điều 148 LDN): > 50% tổng số phiếu biểu quyết của tất cả cổ đông dự họp tán thành đối với nghị quyết thông thường; >= 65% đối với các vấn đề trọng yếu (loại cổ phần, thay đổi ngành nghề, tổ chức lại/giải thể, giao dịch tài sản >= 35% tổng tài sản...)."
  ],
  "pitfalls": [
    "Gửi thông báo mời họp muộn hơn mốc 21 ngày trước ngày khai mạc, tạo căn cứ để cổ đông bất mãn khởi kiện yêu cầu hủy bỏ Nghị quyết ĐHĐCĐ.",
    "Áp dụng sai phương thức bầu cử (bầu thông thường thay vì bầu dồn phiếu bắt buộc khi bầu thành viên HĐQT/BKS nếu Điều lệ không quy định khác).",
    "Quên gửi Nghị quyết ĐHĐCĐ cho tất cả cổ đông (kể cả cổ đông vắng mặt) trong vòng 15 ngày sau đại hội."
  ],
  "checklist": [
    "Lịch trình đếm ngược (Timeline) chuẩn bị ĐHĐCĐ từ T-35 đến T+15.",
    "Bộ mẫu: Thông báo mời họp, Giấy ủy quyền dự họp, Quy chế làm việc và Thể lệ bầu cử.",
    "Mẫu Biên bản họp ĐHĐCĐ, Biên bản kiểm phiếu và Nghị quyết ĐHĐCĐ.",
    "Checklist kiểm tra điều kiện tiến hành họp (Quorum) và tỷ lệ thông qua từng tờ trình."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
