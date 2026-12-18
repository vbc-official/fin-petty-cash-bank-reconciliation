#!/usr/bin/env python3
"""Python runner and input validator for fin-petty-cash-bank-reconciliation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "241",
  "slug": "fin-petty-cash-bank-reconciliation",
  "title": "Kiểm soát quỹ tiền mặt và đối chiếu sổ phụ ngân hàng định kỳ",
  "description": "Thiết lập quy trình kiểm kê quỹ tiền mặt (Petty Cash) và đối chiếu sổ phụ ngân hàng (Bank Reconciliation) định kỳ nhằm phát hiện sớm sai sót hạch toán, gian lận rút ruột quỹ, giao dịch treo và đảm bảo số dư tiền trung thực.",
  "category": "Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Sổ quỹ tiền mặt & Sổ chi tiết TK 111",
      "detail": "Toàn bộ phiếu thu, phiếu chi phát sinh trong kỳ và số dư cuối kỳ trên phần mềm kế toán."
    },
    {
      "field": "Sổ phụ / Sao kê ngân hàng (Bank Statement)",
      "detail": "Sao kê chi tiết từng giao dịch ghi Nợ/Có của tất cả các tài khoản ngân hàng công ty mở."
    },
    {
      "field": "Sổ chi tiết TK 112 & Tiền đang chuyển",
      "detail": "Nhật ký hạch toán tiền gửi ngân hàng và các lệnh chuyển tiền cuối kỳ trên phần mềm."
    },
    {
      "field": "Biên bản kiểm kê quỹ thực tế",
      "detail": "Bảng kê số lượng từng mệnh giá tiền mặt thực tế trong két sắt tại thời điểm chốt kiểm kê."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thực hiện kiểm kê quỹ tiền mặt thực tế (Định kỳ & Đột xuất)",
      "actions": [
        "Tổ chức kiểm kê tiền mặt tại két sắt vào cuối tháng và kiểm kê đột xuất không báo trước ít nhất 1 lần/quý với sự chứng kiến của Thủ quỹ và Kế toán kiểm soát.",
        "Đếm thực tế theo từng mệnh giá, lập Biên bản kiểm kê quỹ (mẫu 08a-TT) có chữ ký đầy đủ và đối chiếu ngay với Sổ quỹ."
      ]
    },
    {
      "stepTitle": "Thiết lập hạn mức tồn quỹ (Imprest System) và quy tắc thu chi tiền mặt",
      "actions": [
        "Quy định hạn mức tiền mặt tối đa được giữ tại két (ví dụ 20-50 triệu đồng); phần vượt hạn mức phải nộp vào ngân hàng trong ngày hoặc sáng hôm sau.",
        "Cấm tuyệt đối việc dùng giấy viết tay tạm ứng không qua phê duyệt (IOU) nằm trong két sắt để thay cho tiền mặt."
      ]
    },
    {
      "stepTitle": "Đối chiếu sổ phụ ngân hàng (Bank Reconciliation) từng tài khoản",
      "actions": [
        "Tải sao kê ngân hàng cuối tháng (dạng Excel/MT940) và đối chiếu từng dòng giao dịch với sổ chi tiết TK 112.",
        "Liệt kê đầy đủ các khoản chênh lệch tạm thời: Tiền đang chuyển cuối tháng (Deposits in transit), Séc/Lệnh chi chưa trừ tiền, Phí ngân hàng/Lãi tiền gửi chưa hạch toán."
      ]
    },
    {
      "stepTitle": "Xử lý chênh lệch, giao dịch treo và điều chỉnh sổ sách",
      "actions": [
        "Hạch toán bổ sung các khoản phí chuyển khoản, phí duy trì tài khoản, lãi tiền gửi không kỳ hạn và chênh lệch tỷ giá (nếu có tài khoản ngoại tệ).",
        "Khoanh vùng ngay các giao dịch lạ trên sao kê (rút tiền không rõ mục đích, chuyển khoản nhầm) hoặc chênh lệch thừa/thiếu quỹ để xác minh trách nhiệm."
      ]
    },
    {
      "stepTitle": "Phân tách quyền hạn và ký duyệt báo cáo đối chiếu",
      "actions": [
        "Đảm bảo người lập Bảng đối chiếu ngân hàng KHÔNG phải là người giữ token chuyển khoản hay thủ quỹ.",
        "Trình Kế toán trưởng/CFO ký duyệt Bảng đối chiếu ngân hàng hàng tháng kèm sao kê gốc lưu hồ sơ."
      ]
    }
  ],
  "rules": [
    "Số dư Ngân hàng điều chỉnh = Số dư cuối kỳ trên Sao kê + Tiền nộp đang chuyển chưa ghi Có - Lệnh chi đã lập chưa ghi Nợ.",
    "Số dư Sổ sách điều chỉnh = Số dư TK 112 trên sổ + Lãi ngân hàng/Thu hộ chưa ghi sổ - Phí ngân hàng/Lỗi ghi sổ.",
    "Bắt buộc: Số dư Ngân hàng điều chỉnh == Số dư Sổ sách điều chỉnh (Chênh lệch = 0)."
  ],
  "pitfalls": [
    "Để thủ quỹ kiêm luôn kế toán tiền mặt và người đối chiếu sổ phụ, tạo điều kiện cho hành vi chiếm dụng tiền (lapping/kiting) kéo dài nhiều năm.",
    "Không đối chiếu hàng tháng mà đợi cuối năm mới làm, dẫn đến hàng trăm giao dịch treo không nhớ nổi nội dung.",
    "Cộng cả các giấy nhận nợ viết tay hoặc hóa đơn chưa thanh toán vào số dư tiền mặt thực tế khi kiểm kê két."
  ],
  "checklist": [
    "Biên bản kiểm kê quỹ tiền mặt định kỳ/đột xuất (kèm bảng kê mệnh giá tiền).",
    "Bảng đối chiếu Sổ phụ ngân hàng (Bank Reconciliation Statement) cho từng tài khoản với chênh lệch = 0.",
    "Bảng theo dõi các khoản giao dịch treo quá 5 ngày làm việc cần xử lý.",
    "Quy định hạn mức tồn quỹ tối đa và quy trình nộp tiền mặt về ngân hàng đối với điểm bán."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
