
@echo off
setlocal

cd /d "C:\Users\Rushikesh\projects\num_pand_projec\ATS_resume_analyzer\AI_SQL_Analytics.py"

if not exist "logs" mkdir "logs"

echo Starting AI SQL Analytics Pipeline...

powershell -NoProfile -ExecutionPolicy Bypass -Command "$env:GOOGLE_API_KEY = [Environment]::GetEnvironmentVariable('GOOGLE_API_KEY','User'); Set-Location 'C:\Users\Rushikesh\projects\num_pand_projec\ATS_resume_analyzer\AI_SQL_Analytics.py'; if (-not $env:GOOGLE_API_KEY) { Write-Host 'Gemini API key missing'; exit 1 }; Write-Host 'Gemini API key loaded successfully'; python -u -m run_pipeline; exit $LASTEXITCODE" >> "logs\pipeline_log.txt" 2>&1

set "PIPELINE_EXIT_CODE=%ERRORLEVEL%"

echo Pipeline finished with exit code %PIPELINE_EXIT_CODE%.

exit /b %PIPELINE_EXIT_CODE%
