from models.usuario import Usuario

base_usuario = [Usuario(1, 'joao', 'joao@gmail').to_dict()]

#Listar todos os usuários
def listar_usuarios():
    return base_usuario

#Salvar novo usuário
def criar_usuario(nome, email):
    #percorrendo a base de usuário uma lista de id's
    lista_id_usuario = [usuario["id"] for usuario in base_usuario]
    if lista_id_usuario:
        ultimo_id = max(lista_id_usuario)
    else: 
        ultimo_id = 0
            
    usuario = Usuario((ultimo_id + 1), nome, email)
    base_usuario.append(usuario.to_dict())
    
def buscar_usuario(id):
    resultado = []
    for usuario in base_usuario:
        if int(usuario["id"]) == int(id):
            resultado.append(usuario)
    
    return resultado    

def atualizar_usuario(id, nome, email):
    for usuario in base_usuario:
        if int(usuario['id']) == int(id):
         usuario['nome'] = nome
         usuario['email'] = email

def deletar_usuario(id):
    for indice, usuario in enumerate(base_usuario):
        if int(usuario['id']) == int(id):
            del base_usuario[indice]
            break  