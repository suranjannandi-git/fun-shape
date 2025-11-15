# fun-shape
Adding this repo for auto hosting in EKS

python3.12 -m venv venv-dev
source venv-dev/bin/activate

pip install -r requirements.txt

streamlit run home.py 

docker build -t fun-shape .
docker stop fun-shape-container
docker rm fun-shape-container
docker run -p 8501:8501 --name fun-shape-container fun-shape:latest
docker logs -f fun-shape-container

docker start -a fun-shape-container
docker exec -it fun-shape-container /bin/bash
