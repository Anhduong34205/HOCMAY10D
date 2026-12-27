FROM python:3.12-slim
RUN groupadd --gid 10001 learner && useradd --uid 10001 --gid 10001 --no-create-home learner
WORKDIR /opt/vivacode
COPY execute.py /opt/vivacode/execute.py
USER 10001:10001
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONIOENCODING=utf-8
ENTRYPOINT ["python", "-I", "-B", "/opt/vivacode/execute.py"]
