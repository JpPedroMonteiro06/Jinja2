from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def index():
    return '''
        <h1>Atividade Jinja2</h1>
        <ul>
            <li><a href="/ex1">Exercício 1 - Olá, Nome</a></li>
            <li><a href="/ex2">Exercício 2 - Nome e Idade</a></li>
            <li><a href="/ex3">Exercício 3 - Dicionário do Usuário</a></li>
            <li><a href="/ex4">Exercício 4 - Lista de Alunos</a></li>
            <li><a href="/ex5">Exercício 5 - Aprovado ou Reprovado</a></li>
        </ul>
    '''


@app.route('/ex1')
def exercicio1():
    return render_template('ex1.html', nome='João')


@app.route('/ex2')
def exercicio2():
    return render_template('ex2.html', nome='João', idade=19)


@app.route('/ex3')
def exercicio3():
    usuario = {'nome': 'João', 'email': 'João@email.com'}
    return render_template('ex3.html', usuario=usuario)


@app.route('/ex4')
def exercicio4():
    alunos = ['João', 'Maria', 'Pedro', 'Carla', 'Bruno']
    return render_template('ex4.html', alunos=alunos)


@app.route('/ex5')
def exercicio5():
    nota = 8.5
    return render_template('ex5.html', nota=nota)


if __name__ == '__main__':
    app.run(debug=True)
