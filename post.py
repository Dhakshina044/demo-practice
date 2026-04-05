from flask import Flask, request,jsonify
from flask_sqlalchemy import SQLAlchemy
app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]="mysql+pymysql://root:4321@localhost/well"
db=SQLAlchemy(app)
class Rice(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=False)
    price=db.Column(db.Integer,nullable=False)

    """def rce(self):
        return {
            "id":self.id,
            "name":self.name,
            "price":self.price}"""
    

with app.app_context():
    db.create_all()
@app.route("/user",methods=["POST"])
def hell():
    data=request.get_json()
    p=Rice(name=data["name"],price=data["price"])
    db.session.add(p)
    db.session.commit()
    return jsonify({"add" :"successfully"})


"""@app.route("/geter",methods=["GET"])
def fall():
    f1=Rice.query.all()
    return jsonify([i.rce() for i in f1])"""
app.run()

