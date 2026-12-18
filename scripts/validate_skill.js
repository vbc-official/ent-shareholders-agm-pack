#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
