import streamlit as st
import pandas as pd
import numpy as np
import time

# 1. Título da Aplicação
st.title('Demonstração Completa do Streamlit')

# 2. Exibindo Texto com Markdown
st.header('1. Exibindo Texto')
st.markdown('Esta é uma demonstração de como usar o `st.markdown` para exibir texto formatado.')

# 3. Exibindo um Dataframe
st.header('2. Exibindo Dados')
df = pd.DataFrame({
    'Primeira Coluna': [1, 2, 3, 4],
    'Segunda Coluna': [10, 20, 30, 40]
})
st.write("Aqui está um exemplo de Dataframe:")
st.dataframe(df)

# 4. Usando o Magic Commands
st.write("Você também pode usar 'Magic Commands' para exibir variáveis e texto:")
df  # Isso exibirá o dataframe magicamente

# 5. Gráfico de Linhas
st.header('3. Gráficos')
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c'])
st.line_chart(chart_data)

# 6. Mapa
st.header('4. Mapa Interativo')
map_data = pd.DataFrame(
    np.random.randn(1000, 2) / [50, 50] + [-20.31, -40.33],
    columns=['lat', 'lon'])
st.map(map_data)

# 7. Widgets Interativos - Slider
st.header('5. Widgets Interativos')
x = st.slider('Selecione um valor para x', 0, 100, 25)
st.write(f'O valor selecionado para x é: {x}')

# 8. Widgets Interativos - Checkbox
if st.checkbox('Mostrar dados brutos'):
    st.subheader('Dados Brutos')
    st.write(df)

# 9. Widgets Interativos - Selectbox
option = st.selectbox(
    'Qual seu framework favorito?',
    ['Streamlit', 'Django', 'Flask'])
st.write('Sua escolha:', option)

# 10. Layout com Colunas
st.header('6. Layout com Colunas')
col1, col2, col3 = st.columns(3)
with col1:
    st.header("Coluna 1")
    st.write("Conteúdo da coluna 1.")
with col2:
    st.header("Coluna 2")
    st.write("Conteúdo da coluna 2.")
with col3:
    st.header("Coluna 3")
    st.write("Conteúdo da coluna 3.")

# 11. Sidebar
st.sidebar.header('Barra Lateral')
sidebar_option = st.sidebar.selectbox(
    'Escolha uma opção na barra lateral',
    ['Opção A', 'Opção B', 'Opção C']
)
st.sidebar.write(f'Você escolheu: {sidebar_option}')

# 12. Cache com st.cache_data
st.header('7. Otimização com Cache')

@st.cache_data
def long_running_function(param1, param2):
    time.sleep(3)  # Simula uma computação demorada
    return f"Resultado da computação demorada com {param1} e {param2}"

if st.button('Executar função demorada'):
    result = long_running_function('parametro1', 'parametro2')
    st.write(result)
    st.info('Da próxima vez que você clicar, o resultado será carregado do cache e será instantâneo.')

# 13. Session State
st.header('8. Gerenciamento de Estado com Session State')

if 'counter' not in st.session_state:
    st.session_state.counter = 0

if st.button('Incrementar contador'):
    st.session_state.counter += 1

st.write(f'O contador está em: {st.session_state.counter}')

# 14. Formulários
st.header('9. Formulários')
with st.form("meu_formulario"):
    st.write("Dentro do formulário")
    slider_val = st.slider("Slider do formulário")
    checkbox_val = st.checkbox("Checkbox do formulário")
    submitted = st.form_submit_button("Enviar")
    if submitted:
        st.write("Slider:", slider_val, "Checkbox:", checkbox_val)

# 15. Exibindo Código
st.header('10. Exibindo Código')
with st.echo():
    # Todo o código dentro deste bloco será exibido no app.
    def minha_funcao():
        return "Olá do st.echo()!"
    st.write(minha_funcao())

# 16. Mídia - Imagem
st.header('11. Mídia')
st.image('https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png', caption='Logo do Streamlit')

# 17. Barras de Progresso e Status
st.header('12. Progresso e Status')
if st.button('Iniciar processo longo'):
    'Iniciando um processo longo...'
    my_bar = st.progress(0)
    for percent_complete in range(100):
        time.sleep(0.01)
        my_bar.progress(percent_complete + 1)
    '...e processo finalizado!'

# 18. Spinner
with st.spinner('Aguarde...'):
    time.sleep(2)
st.success('Pronto!')

# 19. Balões
if st.button('Comemorar!'):
    st.balloons()

# 20. Mensagens de Status
st.header('13. Mensagens de Status')
st.success('Esta é uma mensagem de sucesso.')
st.info('Esta é uma mensagem de informação.')
st.warning('Esta é uma mensagem de aviso.')
st.error('Esta é uma mensagem de erro.')
e = RuntimeError('Este é um exemplo de exceção')
st.exception(e)

# 21. Chat Input
st.header("14. Chat")
prompt = st.chat_input("Diga algo")
if prompt:
    st.write(f"O usuário digitou: {prompt}")

# 22. Chat Message
with st.chat_message("user"):
    st.write("Olá 👋")
    st.line_chart(np.random.randn(30, 3))