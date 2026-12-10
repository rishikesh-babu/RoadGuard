@echo off 

echo. 
jupyter nbconvert --to script --no-prompt validation/check_video.ipynb

echo.
jupyter nbconvert --to script --no-prompt extract_features.ipynb
