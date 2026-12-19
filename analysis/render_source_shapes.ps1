# Vue de lecture des formes natives : géométrie OOXML, jamais modification du PPTX.
param([int[]]$SlideNumbers = @(4, 12, 10))
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$projectRoot = Split-Path -Parent $PSScriptRoot
$layoutPath = Join-Path $projectRoot 'data/source_layout.json'
$layout = Get-Content -LiteralPath $layoutPath -Raw -Encoding UTF8 | ConvertFrom-Json
$outputDirectory = Join-Path $projectRoot 'sources/lecture_formes'
New-Item -ItemType Directory -Force -Path $outputDirectory | Out-Null
$scaleFactor = 1920.0 / $layout.width_emu
function Brush-FromHex([string]$hexColor) {
    return [System.Drawing.SolidBrush]::new([System.Drawing.ColorTranslator]::FromHtml('#' + $hexColor))
}
foreach ($slideNumber in $SlideNumbers) {
    $slide = $layout.slides | Where-Object { $_.number -eq $slideNumber }
    $bitmap = [System.Drawing.Bitmap]::new(1920,1080)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $graphics.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
    $graphics.Clear([System.Drawing.ColorTranslator]::FromHtml('#' + $slide.background))
    foreach ($shape in $slide.shapes) {
        $x = [single]($shape.x * $scaleFactor); $y = [single]($shape.y * $scaleFactor)
        $w = [single]($shape.w * $scaleFactor); $h = [single]($shape.h * $scaleFactor)
        $rectangle = [System.Drawing.RectangleF]::new($x,$y,$w,$h)
        if ($shape.geometry -eq 'line') {
            if ($shape.line_color) {
                $pen = [System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml('#'+$shape.line_color), [single][Math]::Max(1,$shape.line_width_emu*$scaleFactor))
                if ($shape.head_arrow -eq 'triangle') { $pen.StartCap = [System.Drawing.Drawing2D.LineCap]::ArrowAnchor }
                if ($shape.tail_arrow -eq 'triangle') { $pen.EndCap = [System.Drawing.Drawing2D.LineCap]::ArrowAnchor }
                $graphics.DrawLine($pen, $x,$y,($x+$w),($y+$h)); $pen.Dispose()
            }
        } else {
            if ($shape.fill) { $brush=Brush-FromHex $shape.fill; $graphics.FillRectangle($brush,$rectangle); $brush.Dispose() }
            if ($shape.line_color) {
                $pen = [System.Drawing.Pen]::new([System.Drawing.ColorTranslator]::FromHtml('#'+$shape.line_color), [single][Math]::Max(1,$shape.line_width_emu*$scaleFactor))
                $graphics.DrawRectangle($pen,$x,$y,$w,$h); $pen.Dispose()
            }
        }
        if ($shape.text) {
            $style = [System.Drawing.FontStyle]::Regular
            if ($shape.bold) { $style = [System.Drawing.FontStyle]::Bold }
            $fontPixels = [single]($shape.font_size_pt * 12700 * $scaleFactor)
            $font = [System.Drawing.Font]::new($shape.font_family,$fontPixels,$style,[System.Drawing.GraphicsUnit]::Pixel)
            $format = [System.Drawing.StringFormat]::new()
            $format.Trimming = [System.Drawing.StringTrimming]::None
            $format.Alignment = switch ($shape.align) { 'ctr' { [System.Drawing.StringAlignment]::Center } 'r' {[System.Drawing.StringAlignment]::Far} default {[System.Drawing.StringAlignment]::Near} }
            $format.LineAlignment = switch ($shape.anchor) { 'ctr' { [System.Drawing.StringAlignment]::Center } 'b' {[System.Drawing.StringAlignment]::Far} default {[System.Drawing.StringAlignment]::Near} }
            $savedState = $graphics.Save()
            if ($shape.rotation_degrees -ne 0) {
                $graphics.TranslateTransform(($x+$w/2),($y+$h/2))
                $graphics.RotateTransform([single]$shape.rotation_degrees)
                $rectangle = [System.Drawing.RectangleF]::new((-$w/2),(-$h/2),$w,$h)
            }
            $brush = Brush-FromHex $shape.text_color
            $graphics.DrawString([string]$shape.text,$font,$brush,$rectangle,$format)
            $graphics.Restore($savedState)
            $brush.Dispose(); $font.Dispose(); $format.Dispose()
        }
    }
    $targetPath = Join-Path $outputDirectory ('source_{0:D2}.png' -f $slideNumber)
    $bitmap.Save($targetPath,[System.Drawing.Imaging.ImageFormat]::Png)
    $graphics.Dispose(); $bitmap.Dispose()
    Write-Output $targetPath
}
