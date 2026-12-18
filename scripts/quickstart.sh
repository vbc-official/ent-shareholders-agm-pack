#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="018"
SKILL_SLUG="ent-shareholders-agm-pack"
REPO_URL="https://github.com/vbc-official/ent-shareholders-agm-pack.git"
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
  printf '  - %s: %s\n' "Loại hình Đại hội & Thời gian" "ĐHĐCĐ thường niên hay bất thường; ngày dự kiến tổ chức và địa điểm (hoặc hình thức trực tuyến/kết hợp)."
  printf '  - %s: %s\n' "Sổ đăng ký cổ đông" "Danh sách cổ đông, số lượng cổ phần có quyền biểu quyết của từng cổ đông tại ngày chốt danh sách."
  printf '  - %s: %s\n' "Chương trình & Tài liệu trình duyệt" "Các tờ trình (Báo cáo tài chính, phân phối lợi nhuận, thù lao HĐQT/BKS, tăng vốn, sửa Điều lệ...)."
  printf '  - %s: %s\n' "Quy định riêng trong Điều lệ" "Thời hạn gửi thông báo mời họp (mặc định 21 ngày trước ngày khai mạc) và tỷ lệ thông qua."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Lịch trình đếm ngược (Timeline) chuẩn bị ĐHĐCĐ từ T-35 đến T+15."
  printf '%s\n' "2. [ ] Bộ mẫu: Thông báo mời họp, Giấy ủy quyền dự họp, Quy chế làm việc và Thể lệ bầu cử."
  printf '%s\n' "3. [ ] Mẫu Biên bản họp ĐHĐCĐ, Biên bản kiểm phiếu và Nghị quyết ĐHĐCĐ."
  printf '%s\n' "4. [ ] Checklist kiểm tra điều kiện tiến hành họp (Quorum) và tỷ lệ thông qua từng tờ trình."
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
