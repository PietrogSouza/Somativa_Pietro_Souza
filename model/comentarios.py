from database.conexao import conectar

def mostrar_comentarios():
    conexao, cursor = conectar()

    cursor.execute("""

                    SELECT cod_comentario, nome, comentario FROM tb_comentario;

                    """)
    
    comentarios = cursor.fetchall()
    conexao.close()
    return comentarios

def adicionar_requisito(nome:str, comentario:str) -> bool:

    try:
        conexao, cursor = conectar()

        cursor.execute("""

                        INSERT INTO tb_comentario
                            (nome, comentario)
                        VALUES
                            (%s, %s);
                        """,
                        [nome, comentario]
                        )
        
        conexao.commit()
        conexao.close()

        return True
    except Exception as erro:
        print(erro)
        return False