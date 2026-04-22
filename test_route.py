from app import app

with app.test_client() as c:
    r = c.get('/outputs/tree_1776894139.png')
    print('Status:', r.status_code)
    if r.status_code == 200:
        print('Image served correctly!')
    else:
        print('Error')