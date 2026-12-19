param([int]$Start=1,[int]$End=84)
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$path=Join-Path $root 'deliverables/soumission_finale/Kawkab_Assurances_Soumission_Final.pptx'
$render=Join-Path $PSScriptRoot 'build/sprint8/rendered'
New-Item -ItemType Directory -Force -Path $render | Out-Null
$app=New-Object -ComObject PowerPoint.Application
$pres=$app.Presentations.Open($path,-1,0,0)
$records=[Collections.Generic.List[object]]::new();$geometry=[Collections.Generic.List[object]]::new()
try {
 for($i=$Start;$i -le [Math]::Min($End,$pres.Slides.Count);$i++){
  $slide=$pres.Slides.Item($i)
  $file=Join-Path $render ('slide_{0:D2}.png' -f $i)
  $slide.Export($file,'PNG',1440,810)
  $tables=0;$charts=0
  foreach($sh in $slide.Shapes){
   if($sh.HasTable -eq -1){
    $tables++
    $geometry.Add([pscustomobject]@{slide=$i;name=$sh.Name;kind='table';overflow=($sh.Top+$sh.Height -gt 493);height=[double]$sh.Height})
    for($r=1;$r -le $sh.Table.Rows.Count;$r++){
     for($c=1;$c -le $sh.Table.Columns.Count;$c++){
      $cell=$sh.Table.Cell($r,$c).Shape
      $bh=[double]$cell.TextFrame2.TextRange.BoundHeight
      $available=$cell.Height-$cell.TextFrame.MarginTop-$cell.TextFrame.MarginBottom
      $geometry.Add([pscustomobject]@{slide=$i;name=$sh.Name+" [$r,$c]";kind='cell';height=[double]$available;bound_height=$bh;font=[double]$cell.TextFrame.TextRange.Font.Size;overflow=($bh -gt $available+1);text=$cell.TextFrame.TextRange.Text})
     }
    }
   }elseif($sh.HasChart -eq -1){$charts++}
   elseif($sh.HasTextFrame -eq -1 -and $sh.TextFrame.HasText -eq -1){
    $bh=[double]$sh.TextFrame2.TextRange.BoundHeight
    $available=$sh.Height-$sh.TextFrame.MarginTop-$sh.TextFrame.MarginBottom
    $geometry.Add([pscustomobject]@{slide=$i;name=$sh.Name;kind='text';height=[double]$available;bound_height=$bh;font=[double]$sh.TextFrame.TextRange.Font.Size;overflow=($bh -gt $available+1);text=$sh.TextFrame.TextRange.Text})
   }
  }
  $records.Add([pscustomobject]@{slide=$i;file=$file;tables=$tables;charts=$charts;notes_characters=$slide.NotesPage.Shapes.Placeholders.Item(2).TextFrame.TextRange.Text.Length})
  Write-Output ('Inspection PowerPoint '+$i+'/'+$pres.Slides.Count)
 }
 [pscustomobject]@{application='Microsoft PowerPoint';version=$app.Version;opened_saved_file=$path;slide_count=$pres.Slides.Count;source_sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant();renders=@($records)} | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $root ('results/sprint8/render_record_'+$Start+'_'+$End+'.json')) -Encoding UTF8
 $geometry | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $root ('results/sprint8/geometry_'+$Start+'_'+$End+'.json')) -Encoding UTF8
}finally{$pres.Close();[void][Runtime.InteropServices.Marshal]::ReleaseComObject($pres);[void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)}
