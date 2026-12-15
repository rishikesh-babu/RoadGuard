@echo off 

cls 

echo ====================================
echo Road Accident Detection Setup
echo ====================================

REM Create virtual environment
echo.
call acc_venv\Scripts\deactivate.bat

echo. 
echo Creating acc_venv
python -m venv acc_venv

@REM  if errorlevel 1 (
@REM      echo Failed to create virtual environment!
@REM      exit /b 1
@REM  )

REM Activating Virtual Environmet
echo Activating virtual environment...
call acc_venv\Scripts\activate.bat

echo. 
echo Check Status of env
where python

echo. 
pause

REM Upgrade pip 
echo. 
echo Upgrading pip
python -m pip install --upgrade pip

@REM  echo. 
@REM  echo Checking for NVIDIA GPU...

@REM  nvidia-smi >nul 2>&1

@REM  if %errorlevel% == 0 (
@REM      echo NVIDIA GPU detected!
@REM      echo Installing PyTorch with CUDA 12.4...

@REM      python -m pip install torch==2.6.0 torchvision==0.21.0 --index-url https://download.pytorch.org/whl/cu124
@REM  ) else (
@REM      echo NVIDIA GPU not detected.
@REM      echo Installing CPU-based PyTorch...

@REM      python -m pip install torch==2.6.0 torchvision==0.21.0 --index-url https://download.pytorch.org/whl/cpu
@REM  )


REM Install packages in requirement.txt
echo.
echo Installing remaining requirements...

python -m pip install -r requirements.txt

REM Verify installation
echo.
python -c "import torch, torchvision; print('PyTorch:', torch.__version__); print('TorchVision:', torchvision.__version__); print('CUDA Available:', torch.cuda.is_available())"

echo.
echo ====================================
echo Installation completed!
echo ====================================

echo. 
pause 