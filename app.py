from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Required for flashing messages

# Provide current_year to templates
@app.context_processor
def inject_current_year():
    from datetime import datetime
    return {"current_year": datetime.now().year}

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")

@app.route('/story')
def story():
    return render_template("story.html")

@app.route('/contact')
def contact():
    return render_template("contact.html")

@app.route('/submit_contact', methods=['POST'])
def submit_contact():
    name = request.form.get('name', '')
    email = request.form.get('email', '')
    subject = request.form.get('subject', '')
    message = request.form.get('message', '')

    # (You can store this data or send an email here)

    flash('Your message has been sent successfully!', 'success')
    return redirect(url_for('contact'))

if __name__ == '__main__':
    app.run(debug=True)
