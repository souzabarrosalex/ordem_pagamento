from flask import Flask, request
import pandas as pd

app = Flask(__name__)

@app.route('/')
def home():
    return "API funcionando!"

@app.route('/webhook', methods=['POST'])
def receber_msg():
    data = request.json

    # 🔥 pega a mensagem correta da Z-API
    mensagem = ''
    if 'text' in data and 'message' in data['text']:
        mensagem = data['text']['message']

    print("Mensagem recebida:", mensagem)

    linhas = mensagem.split('\n')

    info = {}
    for linha in linhas:
        if ':' in linha:
            chave, valor = linha.split(':', 1)
            info[chave.strip()] = valor.strip()

    df = pd.DataFrame([info])

    try:
        df_existente = pd.read_excel('pagamentos.xlsx')
        df_final = pd.concat([df_existente, df], ignore_index=True)
    except:
        df_final = df

    df_final.to_excel('pagamentos.xlsx', index=False)

    return 'OK'


if __name__ == '__main__':
    app.run(debug=True, port=5000)