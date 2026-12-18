#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="241"
SKILL_SLUG="fin-petty-cash-bank-reconciliation"
REPO_URL="https://github.com/vbc-official/fin-petty-cash-bank-reconciliation.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Sổ quỹ tiền mặt & Sổ chi tiết TK 111" "Toàn bộ phiếu thu, phiếu chi phát sinh trong kỳ và số dư cuối kỳ trên phần mềm kế toán."
  printf '  - %s: %s\n' "Sổ phụ / Sao kê ngân hàng (Bank Statement)" "Sao kê chi tiết từng giao dịch ghi Nợ/Có của tất cả các tài khoản ngân hàng công ty mở."
  printf '  - %s: %s\n' "Sổ chi tiết TK 112 & Tiền đang chuyển" "Nhật ký hạch toán tiền gửi ngân hàng và các lệnh chuyển tiền cuối kỳ trên phần mềm."
  printf '  - %s: %s\n' "Biên bản kiểm kê quỹ thực tế" "Bảng kê số lượng từng mệnh giá tiền mặt thực tế trong két sắt tại thời điểm chốt kiểm kê."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Biên bản kiểm kê quỹ tiền mặt định kỳ/đột xuất (kèm bảng kê mệnh giá tiền)."
  printf '%s\n' "2. [ ] Bảng đối chiếu Sổ phụ ngân hàng (Bank Reconciliation Statement) cho từng tài khoản với chênh lệch = 0."
  printf '%s\n' "3. [ ] Bảng theo dõi các khoản giao dịch treo quá 5 ngày làm việc cần xử lý."
  printf '%s\n' "4. [ ] Quy định hạn mức tồn quỹ tối đa và quy trình nộp tiền mặt về ngân hàng đối với điểm bán."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
