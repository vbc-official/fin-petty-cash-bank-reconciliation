import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
