from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    expression = data.get('expression', '')
    try:
        # Safe evaluation - only allow math operations
        allowed = set('0123456789+-*/.() ')
        if all(c in allowed for c in expression):
            result = eval(expression)
            # Handle division by zero and float precision
            if isinstance(result, float):
                result = round(result, 10)
                if result == int(result):
                    result = int(result)
            return jsonify({'result': str(result), 'error': None})
        else:
            return jsonify({'result': None, 'error': 'Invalid expression'})
    except ZeroDivisionError:
        return jsonify({'result': None, 'error': 'Cannot divide by zero'})
    except Exception as e:
        return jsonify({'result': None, 'error': 'Invalid expression'})

if __name__ == '__main__':
    app.run(debug=True)
