from app import create_app

# Pede à nossa factory 'create_app' (do arquivo __init__.py) para criar a aplicação
app = create_app()

if __name__ == '__main__':
    # Liga o servidor
    # debug=True faz com que o servidor reinicie sozinho a cada mudança no código.
    app.run(debug=True)
