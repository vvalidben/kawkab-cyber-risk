param([int]$Start=1,[int]$End=0,[string]$FileName='Kawkab_Assurances_Comite_Risques_Final.pptx')
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$path=Join-Path $root ('deliverables/'+$FileName)
$render=Join-Path $PSScriptRoot 'build/rendered'
New-Item -ItemType Directory -Force -Path $render | Out-Null
$app=New-Object -ComObject PowerPoint.Application
$pres=$app.Presentations.Open($path,-1,0,0)
$records=[System.Collections.Generic.List[object]]::new()
try {
 if($End -le 0){$End=$pres.Slides.Count}
 for($i=$Start;$i -le [Math]::Min($End,$pres.Slides.Count);$i++){
  $slide=$pres.Slides.Item($i)
  $file=Join-Path $render ('slide_{0:D2}.png' -f $i)
  $slide.Export($file,'PNG',1440,810)
  $tables=0;$charts=0
  foreach($sh in $slide.Shapes){if($sh.HasTable -eq -1){$tables++};if($sh.HasChart -eq -1){$charts++}}
  $records.Add([pscustomobject]@{slide=$i;file=$file;tables=$tables;charts=$charts;notes_characters=$slide.NotesPage.Shapes.Placeholders.Item(2).TextFrame.TextRange.Text.Length})
  Write-Output ('Rendu PowerPoint '+$i+'/'+$pres.Slides.Count)
 }
 [pscustomobject]@{application='Microsoft PowerPoint';version=$app.Version;opened_saved_file=$path;
  slide_count=$pres.Slides.Count;start=$Start;end=$End;renders=@($records)} |
  ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $PSScriptRoot ('build/render_record_'+$Start+'_'+$End+'.json')) -Encoding UTF8
}finally{$pres.Close();[void][Runtime.InteropServices.Marshal]::ReleaseComObject($pres);[void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)}
