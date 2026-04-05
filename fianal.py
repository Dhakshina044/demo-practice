from flask import Flask,jsonify,request
from flask_sqlalchemy import SQLAlchemy

app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='mysql+pymysql://root:4321@localhost/shop'

db=SQLAlchemy(app)
class ProductModel(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    primarytitle = db.Column(db.String(100))
    primarysubtitle = db.Column(db.String(100))
    primarydescription = db.Column(db.String(200))
    primarysubdescription = db.Column(db.String(200))


class CategoryModel(db.Model):
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    primarytitle = db.Column(db.String(100))
    primarysubtitle = db.Column(db.String(100))
    primarydescription = db.Column(db.String(200))


class ProductCategory(db.Model):
    __tablename__ = "product_category"

    id = db.Column(db.Integer, primary_key=True)

    product_id = db.Column(db.Integer, db.ForeignKey("products.id"))
    category_id = db.Column(db.Integer, db.ForeignKey("categories.id"))
    @app.route("/link", methods=["POST"])
    def link_product_category():
        data = request.json
        new_link = ProductCategory(
         product_id=data["product_id"],
         category_id=data["category_id"]
    )
        db.session.add(new_link) 

        db.session.commit()
        return {"message": "linked successfully"}
@app.route("/products")
def get_products():

    data = db.session.query(ProductModel, CategoryModel)\
    .join(ProductCategory, ProductModel.id == ProductCategory.product_id)\
    .join(CategoryModel, CategoryModel.id == ProductCategory.category_id)\
    .all()

    result = []

    for p, c in data:
        result.append({
            "product": p.primarytitle,
            "category": c.primarytitle
        })
    return jsonify(result)

app.run(debug=True)
    