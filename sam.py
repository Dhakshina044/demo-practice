from flask import Flask,jsonify
from flask_sqlalchemy import SQLAlchemy
app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]="mysql+pymysql://root:4321@localhost/new"
db=SQLAlchemy(app)
class Product(db.Model):
    __tablename__="product"
    id=db.Column(db.Integer,primary_key=True,)
    name=db.Column(db.String(100))
    price=db.Column(db.Integer)
   
    def final(self):
        data={
            "name":self.name,
            "price":self.price,
        
        }
        return data
    
with app.app_context():
    db.drop_all()
    db.create_all()

    data1=[
        {"name":"laptop","price":23000},
        {"name":"phone","price":12000},
        {"name":"shirt","price":120},
        {"name":"nekless","price":600},
        {"name":"white shoe","price":12000},
    
    ]
    for item in data1:
        p1=Product(name=item["name"],price=item["price"])
        db.session. add(p1)
        db.session.commit()
    
    db.create_all()

@app.route("/user",methods=["GET"])
def new():
    newp=Product.query.all()
    return jsonify([p.final() for p in newp])


app.run()