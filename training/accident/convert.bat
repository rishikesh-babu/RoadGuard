@echo off 

echo. 
jupyter nbconvert --to script --no-prompt data_extraction.ipynb

echo.
jupyter nbconvert --to script --no-prompt feature_extraction.ipynb
