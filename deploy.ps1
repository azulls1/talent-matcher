# ===================================================================
# SCRIPT DE DESPLIEGUE - IAgentek Talent Matcher
# ===================================================================

Write-Host "`n" -NoNewline
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  DESPLIEGUE A PRODUCCION" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "`n"

# ===================================================================
# PASO 1: BUILD DEL FRONTEND
# ===================================================================

Write-Host "1. Construyendo Frontend..." -ForegroundColor Green
cd frontend

# Verificar si node_modules existe
if (!(Test-Path "node_modules")) {
    Write-Host "   Instalando dependencias..." -ForegroundColor Yellow
    npm install
}

# Build de producción
Write-Host "   Ejecutando build de produccion..." -ForegroundColor Yellow
npm run build -- --configuration production

if ($LASTEXITCODE -ne 0) {
    Write-Host "`n ERROR: Build del frontend fallo" -ForegroundColor Red
    exit 1
}

Write-Host "   Build completado exitosamente" -ForegroundColor Green

# ===================================================================
# PASO 2: PREPARAR ARCHIVOS PARA SUBIR
# ===================================================================

Write-Host "`n2. Preparando archivos para Hostinger..." -ForegroundColor Green

$buildPath = "dist\frontend\browser"
$deployPath = "..\deploy-hostinger"

# Crear carpeta de despliegue
if (Test-Path $deployPath) {
    Remove-Item $deployPath -Recurse -Force
}
New-Item -ItemType Directory -Path $deployPath | Out-Null

# Copiar archivos
Write-Host "   Copiando archivos..." -ForegroundColor Yellow
Copy-Item -Path "$buildPath\*" -Destination $deployPath -Recurse

# Copiar .htaccess
if (Test-Path ".htaccess") {
    Copy-Item -Path ".htaccess" -Destination $deployPath
    Write-Host "   .htaccess copiado" -ForegroundColor Green
}

cd ..

Write-Host "   Archivos listos en: deploy-hostinger\" -ForegroundColor Green

# ===================================================================
# PASO 3: INSTRUCCIONES PARA HOSTINGER
# ===================================================================

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  PROXIMOS PASOS" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "`n"

Write-Host "FRONTEND (Hostinger):" -ForegroundColor Green
Write-Host "  1. Abre FileZilla o File Manager de Hostinger"
Write-Host "  2. Ve a la carpeta: public_html/"
Write-Host "  3. Sube TODO el contenido de: deploy-hostinger\"
Write-Host "     (NO la carpeta, solo su contenido)"
Write-Host "`n"

Write-Host "BACKEND (Railway):" -ForegroundColor Green
Write-Host "  1. Ve a: https://railway.app"
Write-Host "  2. Crea un nuevo proyecto"
Write-Host "  3. Sube la carpeta: backend\"
Write-Host "  4. Configura las variables de entorno"
Write-Host "  5. Copia la URL generada"
Write-Host "`n"

Write-Host "ACTUALIZAR URL DEL BACKEND:" -ForegroundColor Yellow
Write-Host "  1. Edita: frontend/src/environments/environment.prod.ts"
Write-Host "  2. Cambia apiUrl por la URL de Railway"
Write-Host "  3. Vuelve a ejecutar este script"
Write-Host "`n"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ARCHIVOS LISTOS PARA SUBIR" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "`n"

# Mostrar tamaño de los archivos
$totalSize = (Get-ChildItem -Path "deploy-hostinger" -Recurse | Measure-Object -Property Length -Sum).Sum
$sizeMB = [math]::Round($totalSize / 1MB, 2)
Write-Host "Tamano total: $sizeMB MB" -ForegroundColor Cyan

# Contar archivos
$fileCount = (Get-ChildItem -Path "deploy-hostinger" -Recurse -File).Count
Write-Host "Total de archivos: $fileCount" -ForegroundColor Cyan

Write-Host "`n"
Write-Host "Presiona cualquier tecla para continuar..." -ForegroundColor Yellow
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

