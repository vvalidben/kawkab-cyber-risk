param([string]$FileName='Kawkab_Assurances_Comite_Risques_Final.pptx',[string]$ReportPath='slides/build/editability_check.json')
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$source=Join-Path $root ('deliverables/'+$FileName)
$test=Join-Path $PSScriptRoot 'build/editability_test.pptx'
Copy-Item -LiteralPath $source -Destination $test -Force
$app=New-Object -ComObject PowerPoint.Application
$pres=$app.Presentations.Open($test,0,0,-1)
$pres.Windows.Item(1).WindowState=2
try{
 $t=($pres.Slides.Item(4).Shapes | Where-Object {$_.HasTable -eq -1} | Select-Object -First 1).Table
 $first=[string]$t.Cell(2,1).Shape.TextFrame.TextRange.Text
 $last=[string]$t.Cell($t.Rows.Count,$t.Columns.Count).Shape.TextFrame.TextRange.Text
 $t.Cell(2,1).Shape.TextFrame.TextRange.Text=$first+' ESSAI'
 $t.Cell($t.Rows.Count,$t.Columns.Count).Shape.TextFrame.TextRange.Text=$last+' ESSAI'
 $ch=($pres.Slides.Item(11).Shapes | Where-Object {$_.HasChart -eq -1} | Select-Object -First 1).Chart
 $ch.ChartData.Activate();$wb=$ch.ChartData.Workbook;$name=$wb.Name
 $ws=$wb.Worksheets.Item(1)
 $old=[double]$ws.Cells.Item(2,2).Value2
 $expected=$old+123
 $ws.Cells.Item(2,2).Value2=[double]$expected
 $wb.Close($true)
 $ch.Refresh()
 $pres.Save()
}finally{$pres.Close()}
$pres=$app.Presentations.Open($test,0,0,-1);$pres.Windows.Item(1).WindowState=2
try{
 $t=($pres.Slides.Item(4).Shapes | Where-Object {$_.HasTable -eq -1} | Select-Object -First 1).Table
 $ch=($pres.Slides.Item(11).Shapes | Where-Object {$_.HasChart -eq -1} | Select-Object -First 1).Chart
 $ch.ChartData.Activate();$wb=$ch.ChartData.Workbook;$name=$wb.Name
 $ws=$wb.Worksheets.Item(1)
 $value=[double]$ws.Cells.Item(2,2).Value2
 $sourceFound=$false
 for($r=1;$r -le 12;$r++){if([string]$ws.Cells.Item($r,1).Value2 -eq 'Source'){$sourceFound=$true}}
 $report=[pscustomobject]@{application='PowerPoint/Excel COM';test_copy=$test;delivered_file_modified=$false;source_sha256=(Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant();
  table_first_cell=([string]$t.Cell(2,1).Shape.TextFrame.TextRange.Text -eq $first+' ESSAI');
  table_last_cell=([string]$t.Cell($t.Rows.Count,$t.Columns.Count).Shape.TextFrame.TextRange.Text -eq $last+' ESSAI');
  chart_value=([Math]::Abs($value-$expected) -lt 0.000001 -and [Math]::Abs([double]@($ch.SeriesCollection(1).Values)[0]-$expected) -lt 0.000001);embedded_source=$sourceFound;
  original_value=$old;test_value=$value;expected_test_value=$expected}
 $wb.Close($false)
 $report | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $root $ReportPath) -Encoding UTF8
 Write-Output ($report | ConvertTo-Json -Compress)
}finally{$pres.Close();[void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)}
