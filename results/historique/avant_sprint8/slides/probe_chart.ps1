$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$spec=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'deck_content.json') -Encoding UTF8 -Raw | ConvertFrom-Json
$audit=[System.Collections.Generic.List[object]]::new();$chartAudit=[System.Collections.Generic.List[object]]::new()
$script:font='Arial';$script:navy='173448';$script:currentMain=$true;$script:currentSlide=1
$ast=[System.Management.Automation.Language.Parser]::ParseFile((Join-Path $PSScriptRoot 'build_powerpoint.ps1'),[ref]$null,[ref]$null)
foreach($fn in $ast.FindAll({param($n)$n -is [System.Management.Automation.Language.FunctionDefinitionAst]},$true)){Invoke-Expression $fn.Extent.Text}
$app=New-Object -ComObject PowerPoint.Application
$pres=$app.Presentations.Add(-1);$pres.Windows.Item(1).WindowState=2
try{
 $pres.PageSetup.SlideWidth=960;$pres.PageSetup.SlideHeight=540
 $sl=$pres.Slides.Add(1,12)
 $e=$spec.slides[10].elements | Where-Object kind -eq 'chart'
 [void](Add-Chart $sl $e)
 $pres.SaveAs((Join-Path $PSScriptRoot 'build/chart_probe.pptx'),24)
 $sl.Export((Join-Path $PSScriptRoot 'build/chart_probe.png'),'PNG',1440,810)
 Write-Output 'Graphique créé, sauvegardé et rendu.'
}finally{$pres.Close()}
