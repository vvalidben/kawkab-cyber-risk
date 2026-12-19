param([int]$Limit=0,[string]$OutputName='Kawkab_Assurances_Comite_Risques_Final.pptx')
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$spec=Get-Content -LiteralPath (Join-Path $PSScriptRoot 'deck_content.json') -Encoding UTF8 -Raw | ConvertFrom-Json
$build=Join-Path $PSScriptRoot 'build'
$output=Join-Path $root ('deliverables/'+$OutputName)
$audit=[System.Collections.Generic.List[object]]::new()
$chartAudit=[System.Collections.Generic.List[object]]::new()
$script:currentSlide=0
$script:currentMain=$false
$script:font=[string]$spec.font
$script:navy=[string]$spec.colors.navy

function RGB-Hex([string]$hex) {
 return [int]([Convert]::ToInt32($hex.Substring(0,2),16)+256*[Convert]::ToInt32($hex.Substring(2,2),16)+65536*[Convert]::ToInt32($hex.Substring(4,2),16))
}

function Format-Text($shape,[string]$value,[double]$size,[string]$color,[bool]$bold=$false,[string]$align='left') {
 # Les cellules imposent leur retour à la ligne et n'acceptent pas tous les setters TextFrame.
 try {$shape.TextFrame2.WordWrap=-1}catch{}
 try {$shape.TextFrame.AutoSize=0}catch{}
 try {$shape.TextFrame2.AutoSize=0}catch{}
 $shape.TextFrame.TextRange.Text=$value
 $shape.TextFrame.MarginLeft=0; $shape.TextFrame.MarginRight=0
 $shape.TextFrame.MarginTop=0; $shape.TextFrame.MarginBottom=0
 $r=$shape.TextFrame.TextRange
 $r.Font.Name=$script:font; $r.Font.Size=[single]$size
 $r.Font.Color.RGB=(RGB-Hex $color)
 $r.Font.Bold= $(if($bold){-1}else{0})
 $r.ParagraphFormat.SpaceBefore=0; $r.ParagraphFormat.SpaceAfter=0
 $r.ParagraphFormat.Bullet.Visible=0
 $r.ParagraphFormat.Alignment= $(if($align -eq 'center'){2}elseif($align -eq 'right'){3}else{1})
 $shape.TextFrame2.VerticalAnchor=1
}

function Fit-Text($shape,[double]$requested,[double]$minimum) {
 $size=$requested
 while($size -gt $minimum -and $shape.TextFrame2.TextRange.BoundHeight -gt ($shape.Height+1)) {
  $size-=0.5
  $shape.TextFrame.TextRange.Font.Size=[single]$size
 }
 $audit.Add([pscustomobject]@{slide=$script:currentSlide;name=$shape.Name;kind='text';requested=$requested;actual=$size;
    height=[double]$shape.Height;bound_height=[double]$shape.TextFrame2.TextRange.BoundHeight;
    overflow=($shape.TextFrame2.TextRange.BoundHeight -gt ($shape.Height+1));text=$shape.TextFrame.TextRange.Text})
}

function Add-Text($slide,$e) {
 $sh=$slide.Shapes.AddTextbox(1,[single]$e.x,[single]$e.y,[single]$e.w,[single]$e.h)
 $sh.Name=[string]$e.role+' '+$slide.Shapes.Count
 $sh.Line.Visible=0
 if($e.fill){$sh.Fill.Solid();$sh.Fill.ForeColor.RGB=(RGB-Hex $e.fill)}else{$sh.Fill.Visible=0}
 Format-Text $sh ([string]$e.text) ([double]$e.size) ([string]$e.color) ([bool]$e.bold) ([string]$e.align)
 $sh.Left=[single]$e.x;$sh.Top=[single]$e.y;$sh.Width=[single]$e.w;$sh.Height=[single]$e.h
 if($e.role -eq 'Date'){$sh.TextFrame.TextRange.Font.Italic=-1}
 $min= $(if($e.role -eq 'Title'){28}elseif($e.role -eq 'Subtitle'){13}elseif($script:currentMain){14}else{12})
 Fit-Text $sh ([double]$e.size) $min
 return $sh
}

function Simple-Text($slide,[string]$value,[double]$x,[double]$y,[double]$w,[double]$h,[double]$size=17,[bool]$bold=$false,[string]$color='253B49',[string]$role='Body') {
 return Add-Text $slide ([pscustomobject]@{text=$value;x=$x;y=$y;w=$w;h=$h;size=$size;bold=$bold;color=$color;role=$role;align='left'})
}

function Add-Table($slide,$e) {
 $rowCount=@($e.rows).Count+1; $colCount=@($e.headers).Count
 $shape=$slide.Shapes.AddTable($rowCount,$colCount,[single]$e.x,[single]$e.y,[single]$e.w,[single]$e.h)
 $shape.Name='Editable table '+$slide.Shapes.Count
 $t=$shape.Table
 if($e.widths){
  $total=0.0;foreach($v in $e.widths){$total+=[double]$v}
  for($c=1;$c -le $colCount;$c++){$t.Columns.Item($c).Width=[single]([double]$e.w*[double]$e.widths[$c-1]/$total)}
 }
 $size=[double]$e.size
 for($r=1;$r -le $rowCount;$r++) {
  for($c=1;$c -le $colCount;$c++) {
   $cell=$t.Cell($r,$c).Shape
   $value= $(if($r -eq 1){[string]$e.headers[$c-1]}else{[string]$e.rows[$r-2][$c-1]})
   Format-Text $cell $value $size $(if($r -eq 1){'FFFFFF'}else{'253B49'}) ($r -eq 1)
   $cell.TextFrame.MarginLeft=6;$cell.TextFrame.MarginRight=6;$cell.TextFrame.MarginTop=2;$cell.TextFrame.MarginBottom=2
   $cell.TextFrame2.VerticalAnchor=3
   $cell.Fill.Solid()
   $cell.Fill.ForeColor.RGB= $(if($r -eq 1){RGB-Hex '173448'}elseif($r%2 -eq 0){RGB-Hex 'F1F5F7'}else{RGB-Hex 'FFFFFF'})
   if($r -gt 1 -and @($e.bands).Count -ge ($r-1) -and $c -eq $colCount) {
    $band=[string]$e.bands[$r-2];$cell.Fill.ForeColor.RGB=(RGB-Hex ([string]$spec.colors.bands.$band))
   }
   # Les valeurs numériques comparables restent alignées à droite.
   if($r -gt 1 -and $value -match '^[-−+]?\d[\d ,./%]*$'){$cell.TextFrame.TextRange.ParagraphFormat.Alignment=3}
   foreach($edge in @(1,2,3,4)){$t.Cell($r,$c).Borders.Item($edge).ForeColor.RGB=(RGB-Hex 'D9E2E7');$t.Cell($r,$c).Borders.Item($edge).Weight=0.5}
  }
 }
 # Ajuster les hauteurs selon le texte réel, puis la taille commune à toute la table.
 $min= $(if($script:currentMain){14.0}else{11.5})
 $fits=$false
 while(-not $fits) {
  $heights=@();$sum=0.0
  for($r=1;$r -le $rowCount;$r++){
   $need=0.0
   for($c=1;$c -le $colCount;$c++){
    $cell=$t.Cell($r,$c).Shape;$cell.TextFrame.TextRange.Font.Size=[single]$size
    $need=[Math]::Max($need,[double]$cell.TextFrame2.TextRange.BoundHeight+5)
   }
   $heights+=,[Math]::Max($size+7,$need);$sum+=$heights[-1]
  }
  if($sum -le [double]$e.h+1 -or $size -le $min){$fits=$true}else{$size-=0.5}
 }
 $extra=[Math]::Max(0,([double]$e.h-$sum)/$rowCount)
 for($r=1;$r -le $rowCount;$r++){$t.Rows.Item($r).Height=[single]($heights[$r-1]+$extra)}
 $audit.Add([pscustomobject]@{slide=$script:currentSlide;name=$shape.Name;kind='table';requested=[double]$e.size;actual=$size;
   height=[double]$e.h;bound_height=[double]$shape.Height;overflow=($shape.Top+$shape.Height -gt 493);rows=$rowCount;columns=$colCount})
 return $shape
}

function Add-Chart($slide,$e) {
 $type= $(if($e.chart_type -eq 'scatter'){75}else{51})
 $sh=$slide.Shapes.AddChart2(201,$type,[single]$e.x,[single]$e.y,[single]$e.w,[single]$e.h,$true)
 $sh.Name='Editable chart '+$slide.Shapes.Count
 $ch=$sh.Chart
 $ch.ChartData.Activate()
 $wb=$ch.ChartData.Workbook
 $workbookName=$wb.Name
 $excel=$wb.Application
 if(-not $excel -or -not ($excel | Get-Member -Name Visible)){
  Start-Sleep -Milliseconds 500
  $wb=$ch.ChartData.Workbook;$excel=$wb.Application
 }
 $oldVisible=$excel.Visible
 $oldAlerts=$excel.DisplayAlerts
 try {
  $excel.Visible=$false;$excel.DisplayAlerts=$false
  $ws=$wb.Worksheets.Item(1)
  $ws.Cells.Clear() | Out-Null
  $n= $(if($e.numeric_x){@($e.numeric_x).Count}else{@($e.categories).Count})
  $ns=@($e.series).Count
  # Écrire un tableau de variants en une opération évite le cache de liaison
  # COM de PowerShell entre en-tête texte et abscisses numériques.
  $chartValues=[object[,]]::new($n+1,$ns+1)
  $chartValues[0,0]= $(if($e.chart_type -eq 'scatter'){'Perte annuelle, kMAD'}else{'Categorie'})
  for($j=0;$j -lt $ns;$j++){$chartValues[0,($j+1)]=[string]$e.series[$j].name}
  for($i=0;$i -lt $n;$i++){
   $chartValues[($i+1),0]= $(if($e.numeric_x){[double]$e.numeric_x[$i]}else{[string]$e.categories[$i]})
   for($j=0;$j -lt $ns;$j++){$chartValues[($i+1),($j+1)]=[double]$e.series[$j].values[$i]}
  }
  $range=$ws.Range($ws.Cells.Item(1,1),$ws.Cells.Item($n+1,$ns+1))
  $range.Value2=$chartValues
  $ws.Cells.Item($n+4,1).Value2='Source'
  $ws.Cells.Item($n+5,1).Value2=[string]$e.source
  $ws.Cells.Item($n+6,1).Value2='Unite : '+[string]$e.unit
  $ws.UsedRange.Font.Name=$script:font;$ws.UsedRange.Font.Size=11
  $ws.Columns.Item(1).ColumnWidth=33
  for($j=0;$j -lt $ns;$j++){$ws.Columns.Item($j+2).ColumnWidth=25}
  $ws.Cells.Item($n+5,1).WrapText=$true
  if($e.percent){$ws.Range($ws.Cells.Item(2,2),$ws.Cells.Item($n+1,$ns+1)).NumberFormat='0.0%'}
  $sourceRange="='"+$ws.Name+"'!"+$range.Address($true,$true,1,$false)
  while($ch.SeriesCollection().Count -gt $ns){$ch.SeriesCollection($ch.SeriesCollection().Count).Delete()}
  while($ch.SeriesCollection().Count -lt $ns){[void]$ch.SeriesCollection().NewSeries()}
  for($j=1;$j -le $ns;$j++){
   $series=$ch.SeriesCollection($j)
   $series.Name=[string]$e.series[$j-1].name
   $series.Values=[double[]]@($e.series[$j-1].values)
   if($e.chart_type -eq 'scatter'){
    $series.XValues=[double[]]@($e.numeric_x)
    $series.Format.Line.ForeColor.RGB=(RGB-Hex $e.series[$j-1].color);$series.Format.Line.Weight=2.5
   }else{
    $series.XValues=[string[]]@($e.categories)
    $series.Format.Fill.ForeColor.RGB=(RGB-Hex $e.series[$j-1].color)
    $series.Format.Line.Visible=0
   }
   if($e.show_labels){
    $series.ApplyDataLabels()
    $dl=$series.DataLabels();$dl.ShowValue=$true;$dl.ShowCategoryName=$false;$dl.ShowSeriesName=$false;$dl.ShowLegendKey=$false
    $dl.Font.Name=$script:font;$dl.Font.Size=12
    $dl.NumberFormat= $(if($e.percent){'0.0%'}else{'# ##0'})
   }
  }
  $ch.HasTitle=$true;$ch.ChartTitle.Text=[string]$e.title
  $ch.ChartTitle.Font.Name=$script:font;$ch.ChartTitle.Font.Size=15;$ch.ChartTitle.Font.Bold=$true
  $ch.ChartTitle.Font.Color=(RGB-Hex '173448')
  $ch.HasLegend=(@($e.series).Count -gt 1)
  $ch.ChartArea.Font.Name=$script:font
  $ch.ChartArea.Format.Fill.ForeColor.RGB=(RGB-Hex 'FFFFFF')
  $ch.ChartArea.Format.Line.Visible=0
  $ch.PlotArea.Format.Fill.ForeColor.RGB=(RGB-Hex 'FFFFFF')
  $ch.Axes(2,1).MinimumScale=0
  $ch.Axes(2,1).TickLabels.Font.Name=$script:font;$ch.Axes(2,1).TickLabels.Font.Size=11
  $ch.Axes(1,1).TickLabels.Font.Name=$script:font;$ch.Axes(1,1).TickLabels.Font.Size=11
  if($e.percent){$ch.Axes(2,1).TickLabels.NumberFormat='0%';if($e.chart_type -eq 'scatter'){$ch.Axes(2,1).MaximumScale=0.4}}
  if($e.chart_type -eq 'scatter'){
   $ch.Axes(1,1).MinimumScale=0;$ch.Axes(1,1).HasTitle=$true;$ch.Axes(1,1).AxisTitle.Text='Perte annuelle, kMAD'
   $ch.Axes(1,1).AxisTitle.Font.Name=$script:font;$ch.Axes(1,1).AxisTitle.Font.Size=11
  }
  $chartAudit.Add([pscustomobject]@{slide=$script:currentSlide;shape=$sh.Name;type=$e.chart_type;categories=$n;series=$ns;source=$e.source;embedded_data_written=$true})
 }finally{
  try {$excel.DisplayAlerts=$oldAlerts}catch{}
  try {$wb.Close($true)}catch{}
  # Restaurer la visibilité de l'instance Excel si d'autres classeurs y restent ouverts.
  try {if($excel.Workbooks.Count -gt 0){$excel.Visible=$oldVisible}}catch{}
 }
 return $sh
}

function Add-Matrices($slide,$e) {
 $colors=@{'Faible'='DDEBDD';'Modéré'='FFF0BC';'Élevé'='FFD1A4';'Critique'='EBA5A0'}
 for($m=0;$m -lt 2;$m++){
  $baseX=[double]$e.x+$m*452
  [void](Simple-Text $slide ([string]$e.titles[$m]) ($baseX+36) ([double]$e.y-5) 350 30 20 $true '173448' 'Panel heading')
  $state=[string]$e.states[$m]
  for($v=1;$v -le 5;$v++){
   [void](Simple-Text $slide ([string]$v) $baseX ([double]$e.y+35+(5-$v)*43) 23 31 14)
   for($i=1;$i -le 5;$i++){
    $score=$v*$i
    $band= $(if($i -eq 5 -or $score -ge 16){'Critique'}elseif($i -eq 4 -or $score -ge 10){'Élevé'}elseif($score -ge 5){'Modéré'}else{'Faible'})
    $ids=@()
    foreach($p in $e.risks.PSObject.Properties){$a=$p.Value.$state;if([int]$a[0] -eq $v -and [int]$a[1] -eq $i){$ids+=,[string]$p.Name}}
    $sh=$slide.Shapes.AddShape(1,[single]($baseX+30+($i-1)*75),[single]([double]$e.y+34+(5-$v)*43),73,41)
    $sh.Line.Visible=0;$sh.Fill.ForeColor.RGB=(RGB-Hex $colors[$band])
    $labels= $(if($ids.Count -ge 3){($ids[0..1] -join ' ')+"`r"+$ids[2]}else{$ids -join ' '})
    Format-Text $sh $labels 12 '253B49' ($ids.Count -gt 0) 'center'
    $sh.TextFrame.MarginTop=2;$sh.TextFrame.MarginBottom=2;$sh.TextFrame2.VerticalAnchor=3
   }
  }
  for($i=1;$i -le 5;$i++){[void](Simple-Text $slide ([string]$i) ($baseX+55+($i-1)*75) ([double]$e.y+252) 30 23 14)}
  [void](Simple-Text $slide 'V' $baseX ([double]$e.y+8) 25 22 13 $true)
  [void](Simple-Text $slide 'Impact I maximal' ($baseX+125) ([double]$e.y+277) 250 24 14)
 }
}

function Add-Timeline($slide,$e) {
 $nameX=[double]$e.x;$monthX=$nameX+245;$monthW=34.0;$rowH=31.0;$top=[double]$e.y+36
 [void](Simple-Text $slide 'Lot / coût kMAD' $nameX ([double]$e.y) 240 27 17 $true '173448' 'Panel heading')
 for($m=1;$m -le 12;$m++){[void](Simple-Text $slide ([string]$m) ($monthX+($m-1)*$monthW) ([double]$e.y) $monthW 25 13 $true)}
 [void](Simple-Text $slide 'Propriétaire' ($monthX+12*$monthW+18) ([double]$e.y) 190 27 17 $true '173448' 'Panel heading')
 for($i=0;$i -lt @($e.actions).Count;$i++){
  $a=$e.actions[$i];$y=$top+$i*$rowH
  [void](Simple-Text $slide ($a.id+'  '+$a.cost_year_one_kmad) $nameX $y 230 27 17)
  for($m=1;$m -le 12;$m++){
   $sh=$slide.Shapes.AddShape(1,[single]($monthX+($m-1)*$monthW),[single]$y,32,23)
   $sh.Line.Visible=0
   $sh.Fill.ForeColor.RGB= $(if($m -ge [int]$a.start_month -and $m -le [int]$a.end_month){RGB-Hex '007F86'}else{RGB-Hex 'EAF0F3'})
  }
  [void](Simple-Text $slide ([string]$a.responsible_owner_proposed) ($monthX+12*$monthW+18) $y 190 27 14)
 }
}

function Add-Notes($slide,$s) {
 $body=$slide.NotesPage.Shapes.Placeholders.Item(2)
 $lines=@('Notes')+@($s.cues)+@('','','Sources')+@($s.sources)
 $value=$lines -join "`r"
 $tr=$body.TextFrame.TextRange;$tr.Text=$value
 $tr.Font.Name=$script:font;$tr.Font.Size=11;$tr.Font.Color.RGB=0
 for($i=1;$i -le $tr.Paragraphs().Count;$i++){
  $p=$tr.Paragraphs($i)
  if($p.Text.Trim() -in @('Notes','Sources')){
   $p.Font.Bold=-1;$p.ParagraphFormat.Bullet.Visible=0
  }elseif($p.Text.Trim().Length -gt 0){
   $p.Font.Bold=0;$p.ParagraphFormat.Bullet.Visible=-1;$p.ParagraphFormat.Bullet.Character=8226
  }else{$p.ParagraphFormat.Bullet.Visible=0}
 }
}

$app=New-Object -ComObject PowerPoint.Application
$pres=$app.Presentations.Add(-1)
$pres.Windows.Item(1).WindowState=2
try {
 $pres.PageSetup.SlideWidth=[single]$spec.width_pt;$pres.PageSetup.SlideHeight=[single]$spec.height_pt
 $master=$pres.SlideMaster
 $master.Background.Fill.Solid();$master.Background.Fill.ForeColor.RGB=(RGB-Hex 'FFFFFF')
 $master.TextStyles.Item(1).Levels.Item(1).Font.Name=$script:font
 $master.TextStyles.Item(2).Levels.Item(1).Font.Name=$script:font
 # Mise en page native partagée : titres et sous-titres restent des espaces réservés.
 $blank=$master.CustomLayouts.Item(7)
 $layout=$blank.Duplicate();$layout.Name='Kawkab, restitution'
 for($i=$layout.Shapes.Count;$i -ge 1;$i--){$layout.Shapes.Item($i).Delete()}
 $slot=$layout.Shapes.AddPlaceholder(1,48,40,864,50);$slot.Name='Title'
 Format-Text $slot '' 32 '173448' $true
 $slot.Height=50;$slot.Width=864
 $subslot=$layout.Shapes.AddPlaceholder(4,48,99,864,38);$subslot.Name='Subtitle'
 Format-Text $subslot '' 15 '586D79'
 $subslot.Height=38;$subslot.Width=864
 $sourceSlot=$layout.Shapes.AddPlaceholder(2,48,506,822,24);$sourceSlot.Name='Source'
 Format-Text $sourceSlot '' 8.5 '586D79'
 $sourceSlot.Height=24;$sourceSlot.Width=822
 # Numéro natif, et non une image ou un numéro tapé en doublon.
 $num=$layout.Shapes.AddTextbox(1,880,507,32,22);$num.Name='Page number'
 Format-Text $num '' 10 '586D79' $false 'right'
 [void]$num.TextFrame.TextRange.InsertSlideNumber()

 $count=@($spec.slides).Count
 if($Limit -gt 0){$count=[Math]::Min($Limit,$count)}
 for($index=0;$index -lt $count;$index++){
  $s=$spec.slides[$index];$script:currentSlide=$index+1;$script:currentMain=[bool]$s.main
  if($s.layout -eq 'cover'){
   $slide=$pres.Slides.Add($index+1,12);$slide.DisplayMasterShapes=0
   $slide.FollowMasterBackground=0;$slide.Background.Fill.ForeColor.RGB=(RGB-Hex '173448')
   [void](Simple-Text $slide ([string]$s.title) 58 135 844 145 42 $true 'FFFFFF' 'Title')
   [void](Simple-Text $slide ([string]$s.subtitle) 58 294 844 40 21 $false 'C3E3E5' 'Subtitle')
  }else{
   $slide=$pres.Slides.AddSlide($index+1,$layout)
   foreach($sh in $slide.Shapes){
    if($sh.Type -eq 14){
     switch([int]$sh.PlaceholderFormat.Type){
      1 {Format-Text $sh ([string]$s.title) 32 '173448' $true;$sh.Name='Title';Fit-Text $sh 32 28}
      4 {Format-Text $sh ([string]$s.subtitle) 15 '586D79';$sh.Name='Subtitle';Fit-Text $sh 15 13}
      2 {Format-Text $sh ([string]$s.source_footer) 8.5 '586D79';$sh.Name='Source'}
     }
    }
   }
  }
  foreach($e in $s.elements){
   switch($e.kind){
    'text' {$sh=Add-Text $slide $e;if($s.layout -eq 'cover'){$sh.TextFrame.TextRange.Font.Color.RGB=(RGB-Hex 'FFFFFF')}}
    'table' {[void](Add-Table $slide $e)}
    'chart' {[void](Add-Chart $slide $e)}
    'matrices' {Add-Matrices $slide $e}
    'timeline' {Add-Timeline $slide $e}
   }
  }
  Add-Notes $slide $s
  $slide.SlideShowTransition.AdvanceOnClick=-1
  $slide.SlideShowTransition.AdvanceOnTime=0
  $slide.SlideShowTransition.AdvanceTime=[single]$s.duration_seconds
  if(-not $s.main){$slide.SlideShowTransition.Hidden=-1}
  if(($index+1)%5 -eq 0){
   $audit | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $build 'geometry_audit_running.json') -Encoding UTF8
  }
  if($index -eq 11 -and $Limit -eq 0){
   $pres.SaveAs((Join-Path $build 'checkpoint_12.pptx'),24)
   $preview=Join-Path $build 'preview';New-Item -ItemType Directory -Force -Path $preview | Out-Null
   for($k=1;$k -le 12;$k++){$pres.Slides.Item($k).Export((Join-Path $preview ('slide_{0:D2}.png' -f $k)),'PNG',1440,810)}
  }
  Write-Output ('Diapositive {0}/{1} : {2}' -f ($index+1),$count,$s.title.Replace("`n",' '))
 }
 [void]$pres.SectionProperties.AddBeforeSlide(1,'Restitution, 22 diapositives')
 if($count -gt 22){[void]$pres.SectionProperties.AddBeforeSlide(23,'Annexes techniques, hors vingt minutes')}
 $pres.SaveAs($output,24)
 $audit | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $build 'geometry_audit.json') -Encoding UTF8
 $chartAudit | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $build 'chart_audit.json') -Encoding UTF8
 Write-Output ('Fichier sauvegardé : '+$output)
}finally{
 $pres.Close()
 [void][Runtime.InteropServices.Marshal]::ReleaseComObject($pres)
 [void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)
}
