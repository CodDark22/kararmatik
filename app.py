from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

@app.route('/')
def ana_sayfa():
    return render_template('index.html')

@app.route('/karar-ver', methods=['POST'])
def karar_verme_fonksiyonu(): # İsim çakışmaması için değiştirdim
    try:
        veriler = request.get_json()
        secenekler_listesi = veriler.get('secenekler', [])
        
        if not secenekler_listesi:
            return jsonify({'error': 'Liste boş'}), 400
            
        kazanan = random.choice(secenekler_listesi)
        return jsonify({'kazanan': kazanan})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)