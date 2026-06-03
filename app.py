from flask import Flask, render_template, url_for, request, flash, redirect
from openai import OpenAI
import requests
import os
from flask import Flask, render_template,request
import base64
app = Flask(__name__)
app.secret_key = b'a secret key'


@app.route("/image_generator",methods=["GET"])
def index_get():
    return render_template("index.html")
    

@app.route("/image_generator", methods=["POST"])
def image_generator():
    if request.method == "POST":
        Prompt = request.form["pmt"]
        
        client = OpenAI(api_key=open("API_KEY.txt", "r").read().strip())
        response = client.images.generate(
            model="gpt-image-1",
            prompt=Prompt,
            n=1,
            size="1024x1024",
        )

        
        image_b64 = response.data[0].b64_json
        
       
        image_path = "static/images/Generated_Image.png"
        with open(image_path, "wb") as file:
            file.write(base64.b64decode(image_b64))
            
        print(f"Image saved successfully to {image_path}")

        return render_template("index.html", image_path=image_path, prompt_value=Prompt)
    else:
        return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)






