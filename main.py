from flask import Blueprint, Flask
from routes.home import home_route
from routes.cliente import cliente_route


app = Flask(__name__)

app.register_blueprint(home_route, url_prefix='/')
app.register_blueprint(cliente_route, url_prefix='/clientes')

# inicialização do Flask


#atualizar a flask sem precisar reiniciar o servidor
app.run(debug=True)