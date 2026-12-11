@echo off 

cls

call acc_venv\Scripts\deactivate.bat

echo Activating venv
call acc_venv\Scripts\activate.bat

echo. 
jupyter nbconvert --to script --no-prompt data_extraction.ipynb
jupyter nbconvert --to script --no-prompt feature_extraction.ipynb

echo.
echo Extract Features 
python data_extraction.py

echo. 
echo Feature Extraction 
python feature_extraction.py

rm data_extraction.py
rm feature_extraction.py

echo.
echo Finish 