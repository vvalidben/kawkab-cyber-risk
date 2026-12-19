$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$spec=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'deck_content.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$script:font='Arial'
$parseErrors=$null;$tokens=$null
$ast=[Management.Automation.Language.Parser]::ParseFile((Join-Path $PSScriptRoot 'build_powerpoint.ps1'),[ref]$tokens,[ref]$parseErrors)
$f=$ast.FindAll({param($n) $n -is [Management.Automation.Language.FunctionDefinitionAst] -and $n.Name -eq 'Add-Notes'},$false)[0]
Invoke-Expression $f.Extent.Text
$app=New-Object -ComObject PowerPoint.Application
$pres=$app.Presentations.Open((Join-Path $root 'deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx'),0,0,-1)
$pres.Windows.Item(1).WindowState=2
try{Add-Notes $pres.Slides.Item(84) $spec.slides[83];$pres.Save();Write-Output 'Notes finales des dates juridiques synchronisées.'}
finally{$pres.Close();[void][Runtime.InteropServices.Marshal]::ReleaseComObject($pres);[void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)}
