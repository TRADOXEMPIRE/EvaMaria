FROM python:3.10-slim-bookworm

RUN apt update && apt upgrade -y
RUN apt install git -y

WORKDIR /EvaMaria
COPY requirements.txt /EvaMaria/requirements.txt
RUN pip3 install --no-cache-dir -U pip && pip3 install --no-cache-dir -r requirements.txt

COPY . /EvaMaria

CMD ["python3", "bot.py"]

