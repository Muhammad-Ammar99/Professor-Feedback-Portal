from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import streamlit as st

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///tasks.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False

db=SQLAlchemy(app)


class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    professor_name = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(100), nullable=False)
    institution = db.Column(db.String(100), nullable=False)
    teaching_rating = db.Column(db.Integer, nullable=False)
    knowledge_rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()

@app.route("/")
def home_page():
    return render_template("home.html")

@app.route("/submit_review", methods=["GET", "POST"])
def submit_review():
    if request.method=="POST":
        professor_name=request.form["professor_name"]
        subject=request.form["subject"]
        institution=request.form["institution"]
        teaching_rating=int(request.form["teaching_rating"])
        knowledge_rating=int(request.form["knowledge_rating"])
        comment=request.form.get("comment", "")
        new_review=Review(
            professor_name=professor_name,
            subject=subject,
            institution=institution,
            teaching_rating=teaching_rating,
            knowledge_rating=knowledge_rating,
            comment=comment
            )
        db.session.add(new_review)
        db.session.commit()
        return redirect(url_for("view_reviews"))
    return render_template("submit_review.html")


@app.route("/reviews")
def view_reviews(methods=["GET"]):
    reviews=Review.query.order_by(Review.created_at.desc()).all()
    return render_template("view_reviews.html", reviews=reviews)    




@app.route("/delete_review/<int:id>",methods=["POST"])
def delete_review(id):
    review=Review.query.get_or_404(id)
    db.session.delete(review)
    db.session.commit()
    return redirect(url_for("view_reviews"))



if __name__ == "__main__":
    app.run(debug=True)
