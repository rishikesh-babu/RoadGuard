@echo off 

cls

call acc_venv\Scripts\deactivate.bat

echo Activating venv
call acc_venv\Scripts\activate.bat

echo. 
jupyter nbconvert --to script --no-prompt data_extraction.ipynb

echo.
jupyter nbconvert --to script --no-prompt feature_extraction.ipynb

echo.
jupyter nbconvert --to script --no-prompt train.ipynb
