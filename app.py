from flask import Flask, render_template,request,jsonify, redirect

app = Flask(__name__)  #the flask will be only in this file

@app.route('/')  #/ is  the home route
def home():
    return render_template("index.html")


@app.route('/contact')  #/ is  the home route
def contact():
    return render_template("contact.html")

# @app.route('/greet/<string:name>')  #/ is  the home route
# def greet(name):
#     return f"<h1>hi {name}<h1>"
# # @app.route('/accounts')

# @app.route("/portfolio")
# def portfolio():
#     return render_template("index.html")

# @app.route('/submit', methods['GET', 'POST'])
# def  submit():
#     if request.method=='POST':
#         return "Form submitted"
#     return "submit a form!!"

# @app.route("/givejson", mothods=["GET", "POST"])
# def givejson();
#     if request.method=="GET":
#         d={
#             "name":"bobby",
#             "email":"@fghjk"
#         }
#         return jsonify(d)
#     else:
#         d={
#             "msg":"POST not allowed on this route"
#         }
#         return jsonify(d), 405
    

# @app.route("/postjson", mothods=["POST"])
# def postjson():
#     data=request.get_json("username", "NULL")
#     if username != "NULL":
#         return jsonify({"mesg": "username entered done"}),200
#     else:
#         return jsonify({"msg":"enter a username"}),405


# @app.errorhandler(404)
# def page_not_found(e):
#     return render_template("errorpage.html")


if __name__ == "__main__":
    app.run(debug=True)