from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    # Renders the initial empty HTML calculator interface page
    return render_template('index.html', result=None, error=None)

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        # 1. Capture user inputs sent from the HTML frontend form
        num1 = float(request.form['num1'])
        operator = request.form['operator']
        num2 = float(request.form['num2'])

        # 2. Mathematical processing logic
        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            if num2 == 0:
                return render_template('index.html', error="❌ Cannot divide by zero!", num1=num1, num2=num2, operator=operator)
            result = num1 / num2
        else:
            return render_template('index.html', error="❌ Invalid Operator", num1=num1, num2=num2, operator=operator)

        # Simplify trailing decimal values cleanly (e.g., 5.0 displays as 5)
        if result.is_integer():
            result = int(result)

        # 3. Send the computed answer back to the HTML page view
        return render_template('index.html', result=result, num1=num1, num2=num2, operator=operator)

    except ValueError:
        return render_template('index.html', error="❌ Please enter valid numeric values.")

if __name__ == '__main__':
    # Launches the local web application server engine
    app.run(debug=True)
