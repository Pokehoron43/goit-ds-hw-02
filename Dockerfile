
FROM python:3.12.6

WORKDIR /goit-ds-hw-02

COPY . .


RUN pip install pipenv


RUN pipenv install --system --deploy

CMD ["python", "main.py"]