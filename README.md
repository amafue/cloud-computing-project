# cloud-computing-project
AWS Lambda image processing and scalability evaluation using CloudWatch.

## Setup

create a virtual environment

```powershell
py -m venv .venv
```

activate it


```powershell
.\.venv\Scripts\Activate.ps1
```

in case actuvation doesnt work, run this and try again

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

install the required libraries

```powershell
pip install -r requirements.txt
```