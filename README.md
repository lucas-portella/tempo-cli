# Tempo: Informações sobre o tempo na sua cidade

# Instalação
Crie sua conta em [Open Wheather](https://openweathermap.org/) para gerar sua chave API gratuita.
Então, crie um arquivo _.env_ exatamente como mostrado no arquivo _.env_exemplo_.

Para rodar localmente, instale as dependências com:

```bash 
  pip install --no-cache-dir -r requirements.txt
```

Ou então:

```bash 
  python3 -m pip install --no-cache-dir -r requirements.txt
```

Para rodar o programa via docker, execute o código abaixo, estando no diretório do programa:

```bash
  docker build -t tempo .
  docker run --env-file .env tempo
```
