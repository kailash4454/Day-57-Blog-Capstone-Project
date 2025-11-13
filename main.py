from flask import Flask, render_template
import requests
from post import Post

response = requests.get("https://api.npoint.io/cef323ac106c48e6038b")
all_posts = response.json()

post_objects = []
for post in all_posts:
    post_obj = Post(post['id'], post['title'], post['subtitle'], post['body'])
    post_objects.append(post_obj)


app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html", posts=all_posts)


@app.route("/post/<int:blog_id>")
def full_blog(blog_id):
    # blog = all_posts[blog_id - 1]

    blog = None
    for blog_post in post_objects:
        if blog_post.id == blog_id:
            blog = blog_post

    return render_template("post.html", blog=blog)


if __name__ == "__main__":
    app.run(debug=True)
