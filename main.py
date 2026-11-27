import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='DashCovid', layout='wide')

df = pd.read_csv('WHO_time_series.csv')

st.title('DASHCOVID: Dados sobre Covid-19 - Ano 2020')

df['Date_reported'] = pd.to_datetime(df['Date_reported'])

fig1 = px.line (df, x = 'Date_reported', y = 'Cumulative_cases', color = 'Country',
                title = 'COVID-19 no mundo - Ano 2020')
fig1.update_layout(xaxis_title = 'Data', yaxis_title = 'Número de Casos Acumulados', title_font_size = 30)
fig1.show()

st.plotly_chart(fig1, use_container_width=True)
