<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-shareholders-agm-pack.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-shareholders-agm-pack'
)

$ErrorActionPreference = 'Stop'
$SkillId = '018'
$SkillSlug = 'ent-shareholders-agm-pack'
$RepoUrl = 'https://github.com/vbc-official/ent-shareholders-agm-pack.git'

$RequiredInputs = @(
    @{ Field = 'Loại hình Đại hội & Thời gian'; Detail = 'ĐHĐCĐ thường niên hay bất thường; ngày dự kiến tổ chức và địa điểm (hoặc hình thức trực tuyến/kết hợp).' },
    @{ Field = 'Sổ đăng ký cổ đông'; Detail = 'Danh sách cổ đông, số lượng cổ phần có quyền biểu quyết của từng cổ đông tại ngày chốt danh sách.' },
    @{ Field = 'Chương trình & Tài liệu trình duyệt'; Detail = 'Các tờ trình (Báo cáo tài chính, phân phối lợi nhuận, thù lao HĐQT/BKS, tăng vốn, sửa Điều lệ...).' },
    @{ Field = 'Quy định riêng trong Điều lệ'; Detail = 'Thời hạn gửi thông báo mời họp (mặc định 21 ngày trước ngày khai mạc) và tỷ lệ thông qua.' }
)
$Checklist = @(
    'Lịch trình đếm ngược (Timeline) chuẩn bị ĐHĐCĐ từ T-35 đến T+15.',
    'Bộ mẫu: Thông báo mời họp, Giấy ủy quyền dự họp, Quy chế làm việc và Thể lệ bầu cử.',
    'Mẫu Biên bản họp ĐHĐCĐ, Biên bản kiểm phiếu và Nghị quyết ĐHĐCĐ.',
    'Checklist kiểm tra điều kiện tiến hành họp (Quorum) và tỷ lệ thông qua từng tờ trình.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Tổ chức Đại hội đồng cổ đông thường niên và bất thường'
            Category = 'Pháp lý Doanh nghiệp & Đăng ký Kinh doanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
