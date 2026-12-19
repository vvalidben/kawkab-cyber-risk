$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$spec=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'deck_content.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$audit=[System.Collections.Generic.List[object]]::new()
$chartAudit=[System.Collections.Generic.List[object]]::new()
foreach($entry in (Get-Content -LiteralPath (Join-Path $PSScriptRoot 'build/geometry_audit.json') -Raw -Encoding UTF8 | ConvertFrom-Json)){
 if([int]$entry.slide -notin @(72,73,77,78)){$audit.Add($entry)}
}
$script:font='Arial';$script:navy='173448';$script:currentMain=$false
$ast=[System.Management.Automation.Language.Parser]::ParseFile((Join-Path $PSScriptRoot 'build_powerpoint.ps1'),[ref]$null,[ref]$null)
foreach($fn in $ast.FindAll({param($n)$n -is [System.Management.Automation.Language.FunctionDefinitionAst]},$true)){Invoke-Expression $fn.Extent.Text}
$app=New-Object -ComObject PowerPoint.Application
$pres=$app.Presentations.Open((Join-Path $PSScriptRoot 'build/Kawkab_candidate.pptx'),0,0,-1)
$pres.Windows.Item(1).WindowState=2
try{
 foreach($number in @(72,73,77,78)){
  $script:currentSlide=$number
  $slide=$pres.Slides.Item($number)
  for($j=$slide.Shapes.Count;$j -ge 1;$j--){if($slide.Shapes.Item($j).HasTable -eq -1){$slide.Shapes.Item($j).Delete()}}
  $table=$spec.slides[$number-1].elements | Where-Object kind -eq 'table'
  [void](Add-Table $slide $table)
 }
 foreach($shape in $pres.Slides.Item(1).Shapes){
  if($shape.Name -like 'Date *'){$shape.TextFrame.TextRange.Text='19 décembre 2026'}
  elseif($shape.HasTextFrame -eq -1 -and $shape.TextFrame.TextRange.Text -like 'Horizon actuel*'){$shape.TextFrame.TextRange.Text='Horizon actuel : du 01/12/2026 au 30/11/2027'}
 }
 $pres.Save()
 $audit | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'build/geometry_audit.json') -Encoding UTF8
 Write-Output 'Quatre tableaux allégés, notes intégrales conservées, couverture datée du 19 décembre.'
}finally{$pres.Close();[void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)}
