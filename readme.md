后端启动
```bash
cd D:\VSCode\Test> 
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn xxxx:app --reload
cpolar http 8000