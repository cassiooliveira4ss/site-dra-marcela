Add-Type -AssemblyName System.Drawing

function Resize-ImageWeb {
    param(
        [string]$InputPath,
        [string]$OutputPath,
        [int]$MaxWidth,
        [long]$Quality = 85
    )
    if (!(Test-Path $InputPath)) { return }
    $img = [System.Drawing.Image]::FromFile($InputPath)
    $ratio = $MaxWidth / $img.Width
    if ($ratio -gt 1) { $ratio = 1 }
    $newWidth = [int]($img.Width * $ratio)
    $newHeight = [int]($img.Height * $ratio)
    $bmp = New-Object System.Drawing.Bitmap($newWidth, $newHeight)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::HighQuality
    $g.PixelOffsetMode = [System.Drawing.Drawing2D.PixelOffsetMode]::HighQuality
    $g.DrawImage($img, 0, 0, $newWidth, $newHeight)
    
    $codec = [System.Drawing.Imaging.ImageCodecInfo]::GetImageEncoders() | Where-Object { $_.MimeType -eq 'image/jpeg' }
    $encParams = New-Object System.Drawing.Imaging.EncoderParameters(1)
    $encParams.Param[0] = New-Object System.Drawing.Imaging.EncoderParameter([System.Drawing.Imaging.Encoder]::Quality, $Quality)
    
    $bmp.Save($OutputPath, $codec, $encParams)
    $g.Dispose()
    $bmp.Dispose()
    $img.Dispose()
    Write-Host "Criado: $OutputPath ($newWidth x $newHeight)"
}

Resize-ImageWeb -InputPath "assets\images\0J4A3151.jpeg" -OutputPath "assets\images\hero-dra-marcela.jpg" -MaxWidth 1200 -Quality 85
Resize-ImageWeb -InputPath "assets\images\0J4A3303.jpeg" -OutputPath "assets\images\sobre-dra-marcela.jpg" -MaxWidth 1000 -Quality 85
Resize-ImageWeb -InputPath "assets\images\617A4240.jpeg" -OutputPath "assets\images\destaque-congenitas.jpg" -MaxWidth 1000 -Quality 85
Resize-ImageWeb -InputPath "assets\images\0J4A3335.jpeg" -OutputPath "assets\images\atendimento-dra-marcela.jpg" -MaxWidth 1000 -Quality 85
Resize-ImageWeb -InputPath "assets\images\617A4255.jpeg" -OutputPath "assets\images\genetica-dra-marcela.jpg" -MaxWidth 1000 -Quality 85
Resize-ImageWeb -InputPath "assets\images\617A4368.jpeg" -OutputPath "assets\images\clinica-dra-marcela.jpg" -MaxWidth 1000 -Quality 85
Resize-ImageWeb -InputPath "assets\images\617A4339.jpeg" -OutputPath "assets\images\perfil-dra-marcela.jpg" -MaxWidth 800 -Quality 85
Resize-ImageWeb -InputPath "assets\images\0J4A3244.jpeg" -OutputPath "assets\images\consulta-dra-marcela.jpg" -MaxWidth 1000 -Quality 85
Resize-ImageWeb -InputPath "assets\images\0J4A3392.jpeg" -OutputPath "assets\images\equipe-dra-marcela.jpg" -MaxWidth 1000 -Quality 85
