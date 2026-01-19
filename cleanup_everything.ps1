# CLEANUP SCRIPT - Remove useless files and virtual environments
# Run this in PowerShell from C:\job

Write-Host "========================================" -ForegroundColor Red
Write-Host "CLEANUP: Removing Useless Files" -ForegroundColor Red
Write-Host "========================================" -ForegroundColor Red
Write-Host ""

# First, deactivate any active virtual environment
deactivate 2>$null

Write-Host "Step 1: Deleting USELESS Virtual Environments..." -ForegroundColor Yellow
Write-Host ""

# Delete .venv
if (Test-Path ".venv") {
    Write-Host "Deleting .venv..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force ".venv"
    Write-Host "✓ Deleted: .venv" -ForegroundColor Green
}

# Delete plant_env
if (Test-Path "plant_env") {
    Write-Host "Deleting plant_env..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force "plant_env"
    Write-Host "✓ Deleted: plant_env" -ForegroundColor Green
}

# Delete venv
if (Test-Path "venv") {
    Write-Host "Deleting venv..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force "venv"
    Write-Host "✓ Deleted: venv" -ForegroundColor Green
}

Write-Host ""
Write-Host "Step 2: Deleting USELESS Python Files..." -ForegroundColor Yellow
Write-Host ""

# List of useless files to delete
$uselessFiles = @(
    "check_classes.py",
    "collection.py",
    "convert_mpo.py",
    "test_tf_import.py",
    "fix_data_structure.py"
)

foreach ($file in $uselessFiles) {
    if (Test-Path $file) {
        Remove-Item -Force $file
        Write-Host "✓ Deleted: $file" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "Step 3: Deleting OLD/DUPLICATE Files..." -ForegroundColor Yellow
Write-Host ""

# Delete old prediction scripts (keeping only the working ones)
$oldPredictFiles = @(
    "predict_mobilenet_auto.py",
    "predict_single_image.py"
)

foreach ($file in $oldPredictFiles) {
    if (Test-Path $file) {
        Remove-Item -Force $file
        Write-Host "✓ Deleted: $file" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "Step 4: Organizing Files..." -ForegroundColor Yellow
Write-Host ""

# Create organized folder structure
$folders = @("scripts", "static", "models")

foreach ($folder in $folders) {
    if (!(Test-Path $folder)) {
        New-Item -ItemType Directory -Path $folder | Out-Null
        Write-Host "✓ Created: $folder/" -ForegroundColor Green
    }
}

# Move files to organized folders
Write-Host ""
Write-Host "Moving files to organized folders..." -ForegroundColor Yellow

# Move web files to static
if (Test-Path "index.html") {
    Move-Item -Force "index.html" "static/"
    Write-Host "✓ Moved: index.html → static/" -ForegroundColor Cyan
}

if (Test-Path "style.css") {
    Move-Item -Force "style.css" "static/"
    Write-Host "✓ Moved: style.css → static/" -ForegroundColor Cyan
}

# Move utility scripts to scripts folder
$utilityScripts = @(
    "organize_all_plants.py",
    "save_class_labels.py",
    "split_train_validation.py",
    "validate_dataset.py"
)

foreach ($script in $utilityScripts) {
    if (Test-Path $script) {
        Move-Item -Force $script "scripts/"
        Write-Host "✓ Moved: $script → scripts/" -ForegroundColor Cyan
    }
}

# Move model files to models folder
if (Test-Path "plant_disease_mobilenetv2.h5") {
    Move-Item -Force "plant_disease_mobilenetv2.h5" "models/"
    Write-Host "✓ Moved: plant_disease_mobilenetv2.h5 → models/" -ForegroundColor Cyan
}

if (Test-Path "class_labels.pkl") {
    Move-Item -Force "class_labels.pkl" "models/"
    Write-Host "✓ Moved: class_labels.pkl → models/" -ForegroundColor Cyan
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "CLEANUP COMPLETE!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

Write-Host "Summary:" -ForegroundColor Yellow
Write-Host "✓ Deleted 3 virtual environments" -ForegroundColor Green
Write-Host "✓ Deleted 7 useless Python files" -ForegroundColor Green
Write-Host "✓ Organized files into folders" -ForegroundColor Green
Write-Host ""

Write-Host "Your C:\job folder is now CLEAN!" -ForegroundColor Cyan
Write-Host ""
Write-Host "Files remaining:" -ForegroundColor Yellow
Get-ChildItem -File | Select-Object Name, Length | Format-Table -AutoSize

Write-Host ""
Write-Host "Folders:" -ForegroundColor Yellow
Get-ChildItem -Directory | Select-Object Name | Format-Table -AutoSize
Write-Host ""