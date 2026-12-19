$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$spec=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'deck_content.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$old=Get-Content -LiteralPath (Join-Path $root 'results/historique/avant_sprint8/slides/deck_content.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$folder=Join-Path $root 'deliverables/soumission_finale'
New-Item -ItemType Directory -Force -Path $folder | Out-Null
$output=Join-Path $folder 'Kawkab_Assurances_Soumission_Final.pptx'
Copy-Item -LiteralPath (Join-Path $root 'results/historique/avant_sprint8/deliverables/Kawkab_Assurances_Comite_Risques_Final.pptx') -Destination $output -Force
# Réutiliser les mêmes fonctions natives que le constructeur complet.
$parseErrors=$null;$tokens=$null
$ast=[Management.Automation.Language.Parser]::ParseFile((Join-Path $PSScriptRoot 'build_powerpoint.ps1'),[ref]$tokens,[ref]$parseErrors)
foreach($f in $ast.FindAll({param($n) $n -is [Management.Automation.Language.FunctionDefinitionAst]},$false)){
 Invoke-Expression $f.Extent.Text
}
$audit=[Collections.Generic.List[object]]::new()
$script:font='Arial';$script:navy='173448'
$app=New-Object -ComObject PowerPoint.Application
$pres=$app.Presentations.Open($output,0,0,-1)
$pres.Windows.Item(1).WindowState=2
try {
 for($i=1;$i -le $pres.Slides.Count;$i++){
  $script:currentSlide=$i;$s=$spec.slides[$i-1];$o=$old.slides[$i-1];$script:currentMain=[bool]$s.main
  $sl=$pres.Slides.Item($i)
  $pairs=[Collections.Generic.List[object]]::new()
  $pairs.Add(@([string]$o.title,[string]$s.title));$pairs.Add(@([string]$o.subtitle,[string]$s.subtitle))
  $pairs.Add(@([string]$o.source_footer,[string]$s.source_footer))
  $oe=@($o.elements | Where-Object {$_.kind -eq 'text'})
  $ne=@($s.elements | Where-Object {$_.kind -eq 'text' -and $_.role -ne 'Risk legend'})
  for($k=0;$k -lt $oe.Count;$k++){$pairs.Add(@([string]$oe[$k].text,[string]$ne[$k].text))}
  foreach($sh in $sl.Shapes){
   if($sh.HasTextFrame -eq -1){
    foreach($p in $pairs){
     if($p[0] -ne $p[1] -and $sh.TextFrame.TextRange.Text.Replace("`r","`n") -eq $p[0]){
      $sh.TextFrame.TextRange.Text=$p[1];$sh.TextFrame.TextRange.ParagraphFormat.Bullet.Visible=0
     }
    }
   }
  }
  $ot=@($o.elements | Where-Object {$_.kind -eq 'table'})
  $nt=@($s.elements | Where-Object {$_.kind -eq 'table'})
  if(($ot | ConvertTo-Json -Depth 20 -Compress) -ne ($nt | ConvertTo-Json -Depth 20 -Compress)){
   for($k=$sl.Shapes.Count;$k -ge 1;$k--){if($sl.Shapes.Item($k).HasTable -eq -1){$sl.Shapes.Item($k).Delete()}}
   foreach($e in $nt){[void](Add-Table $sl $e)}
  }
  foreach($e in @($s.elements | Where-Object {$_.role -eq 'Risk legend'})){[void](Add-Text $sl $e)}
  if($i -eq 13){
   foreach($sh in $sl.Shapes){
    if($sh.HasTextFrame -eq -1 -and $sh.Width -lt 74 -and $sh.TextFrame.TextRange.Text -match '^R\d\d'){
     $ids=$sh.TextFrame.TextRange.Text -split '\s+'
     if($ids.Count -ge 3){$sh.TextFrame.TextRange.Text=($ids[0..1] -join ' ')+"`r"+$ids[2]}
     $sh.TextFrame.TextRange.Font.Size=12
    }
   }
  }
  Add-Notes $sl $s
 }
 $pres.Save()
 Write-Output ('Sauvegardé : '+$output)
}finally{$pres.Close();[void][Runtime.InteropServices.Marshal]::ReleaseComObject($pres);[void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)}
$audit | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'build/sprint8_patch_geometry.json') -Encoding UTF8
