# 索引维护脚本：扫描项目目录并重新生成 00_索引_INDEX.md
# 用法：pwsh -File update_index.ps1 [-Root "<项目根目录>"]
# 目录用途说明保存在 folders.json（UTF-8），新增目录时编辑该文件即可，无需改脚本。
param(
  [string]$Root = "G:\我的云端硬盘\科研\integration-rank-stability"
)

$ErrorActionPreference = "Stop"
if (-not (Test-Path $Root)) { throw "目录不存在: $Root" }

$purposePath = Join-Path $Root "folders.json"
$purpose = @{}
if (Test-Path $purposePath) {
  $json = Get-Content $purposePath -Raw -Encoding UTF8 | ConvertFrom-Json
  foreach ($p in $json.PSObject.Properties) { $purpose[$p.Name] = $p.Value }
}

$statusPath = Join-Path $Root "status.md"
$status = if (Test-Path $statusPath) { (Get-Content $statusPath -Raw -Encoding UTF8).Trim() } else { "_(未提供状态说明)_" }

$sb = New-Object System.Text.StringBuilder
[void]$sb.AppendLine("# 索引 · integration-rank-stability")
[void]$sb.AppendLine("")
[void]$sb.AppendLine("**课题**：单细胞批次整合方法排名稳定性的预注册评估")
[void]$sb.AppendLine("**代码仓库**：https://github.com/Yenefa/integration-rank-stability （私有）")
[void]$sb.AppendLine("**索引生成时间**：$(Get-Date -Format 'yyyy-MM-dd HH:mm')")
[void]$sb.AppendLine("")
[void]$sb.AppendLine("## 当前状态")
[void]$sb.AppendLine("")
[void]$sb.AppendLine($status)
[void]$sb.AppendLine("")
[void]$sb.AppendLine("## 目录说明")
[void]$sb.AppendLine("")
[void]$sb.AppendLine("| 目录 | 用途 | 文件数 | 合计大小 |")
[void]$sb.AppendLine("|---|---|---|---|")

$rows = @()
foreach ($d in (Get-ChildItem $Root -Directory | Sort-Object Name)) {
  $files = @(Get-ChildItem $d.FullName -Recurse -File -ErrorAction SilentlyContinue)
  $kb = if ($files.Count -gt 0) { [math]::Round(($files | Measure-Object Length -Sum).Sum / 1KB, 1) } else { 0 }
  $p = if ($purpose.ContainsKey($d.Name)) { $purpose[$d.Name] } else { "—" }
  [void]$sb.AppendLine("| $($d.Name) | $p | $($files.Count) | $kb KB |")
  $rows += [pscustomobject]@{ Dir = $d.Name; Files = $files }
}

[void]$sb.AppendLine("")
[void]$sb.AppendLine("## 文件清单")
foreach ($r in $rows) {
  if ($r.Files.Count -eq 0) { continue }
  [void]$sb.AppendLine("")
  [void]$sb.AppendLine("### $($r.Dir)")
  [void]$sb.AppendLine("")
  [void]$sb.AppendLine("| 文件 | 大小 | 最后修改 |")
  [void]$sb.AppendLine("|---|---|---|")
  foreach ($f in ($r.Files | Sort-Object Name)) {
    $kb = [math]::Round($f.Length / 1KB, 1)
    [void]$sb.AppendLine("| $($f.Name) | $kb KB | $($f.LastWriteTime.ToString('yyyy-MM-dd HH:mm')) |")
  }
}

$out = Join-Path $Root "00_索引_INDEX.md"
[System.IO.File]::WriteAllText($out, $sb.ToString(), (New-Object System.Text.UTF8Encoding $false))
Write-Output "索引已更新: $out"
Write-Output ("目录数: " + (Get-ChildItem $Root -Directory).Count + " | 文件总数: " + (Get-ChildItem $Root -Recurse -File).Count)
