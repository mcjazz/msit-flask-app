from flask import Flask, url_for, redirect, request, render_template
from blogs import Blog

app = Flask(__name__)
my_blog = Blog()

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':

        author = request.form.get("author")
        title = request.form.get("title")
        content = request.form.get("content")

        if not author or not title or not content:
            return "Please fill out all fields.", 400

        my_blog.add_post(author=author, title=title, content=content)
        return redirect(url_for('index'))

    return render_template('add.html')

@app.route('/delete/<int:post_id>', methods=["GET"])
def delete(post_id):
    if my_blog.delete_post(post_id):
        return redirect(url_for("index"))
    return f"Post with ID {post_id} not found.", 404


def fetch_post_by_id(post_id):
    pass


@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    post = my_blog.get_post_by_id(post_id)
    if not post:
        return f"Post with ID {post_id} not found.", 404

    if request.method == "POST":
        author = request.form.get("author")
        title = request.form.get("title")
        content = request.form.get("content")

        if not author or not title or not content:
            return "Please fill out all fields.", 400

        my_blog.update_post(post_id, author=author, title=title, content=content)
        return redirect(url_for("index"))

    return render_template("update.html", post=post)
@app.route('/')
def index():

    posts = my_blog.get_all_posts()
    return render_template("index.html", posts=posts)


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
