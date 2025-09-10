from models.usuario import Usuario

base_usuario = [Usuario(1, 'joao', 'joao@gmail').to_dict()]

#Listar todos os usuários
def listar_usuarios():
    return base_usuario

#Salvar novo usuário
def criar_usuario(nome, email):
    #percorrendo a base de usuário com uma lista de id's
    lista_id_usuario = [usuario["id"] for usuario in base_usuario]
    if lista_id_usuario:
        tltimo_id = max(lista_id_usuario)
    else: 
        ultimo_id = 0
            
    usuario = Usuario(1, nome, email)
    base_usuario.append(usuario.to_dict())