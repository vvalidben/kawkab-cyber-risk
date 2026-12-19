$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$taskRoot=Get-Location
$matrixData=Get-Content -LiteralPath 'results/risk_matrices.json' -Raw -Encoding UTF8 | ConvertFrom-Json
$palette=@{'Faible'='#D9EAD3';'Modéré'='#FFF2CC';'Élevé'='#F9CB9C';'Critique'='#EA9999'}
$labels=@{'inherent'='inhérente';'current'='actuelle';'target'='cible conditionnelle'}
foreach($stateName in @('inherent','current','target')) {
    $bitmap=New-Object System.Drawing.Bitmap 1100,840
    $graphics=[System.Drawing.Graphics]::FromImage($bitmap)
    $graphics.Clear([System.Drawing.Color]::White)
    $graphics.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $graphics.TextRenderingHint=[System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
    $black=[System.Drawing.Brushes]::Black
    $fontTitle=New-Object System.Drawing.Font 'Arial',19,([System.Drawing.FontStyle]::Bold)
    $fontBody=New-Object System.Drawing.Font 'Arial',11
    $fontRisk=New-Object System.Drawing.Font 'Arial',15,([System.Drawing.FontStyle]::Bold)
    $fontAxis=New-Object System.Drawing.Font 'Arial',16
    $graphics.DrawString(('Kawkab — matrice '+$labels[$stateName]+' · Sprint 5'),$fontTitle,$black,75,18)
    $subtitle='Points centraux · horizon 01/12/2026–30/11/2027 · critères v1 conservés'
    if($stateName -eq 'target') {$subtitle='Hypothèse fin M12 · annualisée après validation · non réalisée, non acceptée'}
    $graphics.DrawString($subtitle,$fontBody,$black,75,57)
    foreach($cell in $matrixData.$stateName.cells) {
        $cellX=100+($cell.impact-1)*190
        $cellY=110+(5-$cell.likelihood)*112
        $brush=New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml($palette[$cell.decision_band]))
        $graphics.FillRectangle($brush,$cellX,$cellY,188,110)
        $graphics.DrawString(('S'+$cell.score+' · '+$cell.decision_band),$fontBody,$black,($cellX+10),($cellY+12))
        $riskIds=@($cell.risk_ids)
        for($j=0;$j -lt $riskIds.Count;$j+=3) {
            $chunk=@($riskIds[$j..([Math]::Min($j+2,$riskIds.Count-1))]) -join ', '
            $graphics.DrawString($chunk,$fontRisk,$black,($cellX+10),($cellY+43+24*[Math]::Floor($j/3)))
        }
        $brush.Dispose()
    }
    for($v=1;$v -le 5;$v++) {$graphics.DrawString([string]$v,$fontAxis,$black,60,(150+(5-$v)*112))}
    for($i=1;$i -le 5;$i++) {$graphics.DrawString([string]$i,$fontAxis,$black,(180+($i-1)*190),683)}
    $graphics.DrawString('V',$fontBody,$black,22,95)
    $graphics.DrawString('Impact I = maximum des 6 dimensions',$fontBody,$black,440,722)
    $graphics.DrawString('Couleur = décision ; I4 ≥ Élevé, I5 = Critique. S = V × I, indice ordinal.',$fontBody,$black,75,767)
    $graphics.DrawString('La borne haute, la confiance C et les obligations priment pour le circuit de décision.',$fontBody,$black,75,795)
    $bitmap.Save((Join-Path $taskRoot ('results/matrice_'+$stateName+'.png')),[System.Drawing.Imaging.ImageFormat]::Png)
    foreach($obj in @($fontTitle,$fontBody,$fontRisk,$fontAxis,$graphics,$bitmap)) {$obj.Dispose()}
}
Write-Output 'Trois matrices Sprint5 rendues ; inspection à consigner après affichage réel.'
