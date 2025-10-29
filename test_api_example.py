import requests

def test_api_status_code():
    """
    Verifica se a API pública retorna código 200 (OK)
    """
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    assert response.status_code == 200

def test_api_conteudo():
    """
    Verifica se o retorno contém uma lista de posts
    """
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0
