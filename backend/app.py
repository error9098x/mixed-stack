from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/health')
def health():
    return jsonify({'status': 'ok'})

@app.route('/api/data')
def get_data():
    # This is actually secure but might trigger false positive
    data = {'message': 'Hello from backend'}
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False, port=5000)
