turma = [
    {"nome": "Thaíssa", "curso": "TDS", "materias":["Artes", "Arquitetura"]},
    {"nome": "Emannuelli","curso": "TDS", "materias":["Arquitetura", "Banco"]},
    {"nome": "Antônio", "curso": "SER", "materias":["Artes", "Web"]},
    {"nome": "Luiza", "curso": "SER", "materias":["Banco", "Arquitetura"]}]
    

cursos = set()
for aluno in turma:
    cursos.add(aluno["curso"])
    
materias=set()
for aluno in turma:
    for materia in aluno["materias"]:
        materias.add(materia)  
        
materias.discard("Banco") 

grupo_a=set(turma[0]["materias"])
grupo_b=set(turma[1]["materias"])             

print("Cursos:",cursos)
print("Matérias:",materias)
print("Juntos:",grupo_a|grupo_b)
print("Em comum:",grupo_a & grupo_b)
print("Só no grupo A:",grupo_a-grupo_b)

