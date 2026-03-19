from database.conexao import conectar

def mostrar_alunos():
    conexao, cursor = conectar()

    cursor.execute("""

                    SELECT cod_aluno, nome, situacao, foto FROM tb_aluno;
                    
                    """)
    
    alunos = cursor.fetchall()
    conexao.close()
    return alunos


