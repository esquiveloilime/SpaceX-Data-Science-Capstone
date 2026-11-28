"""SpaceX dashboard — Emilio Manuel Esquivel Quiñonez.
Place the official IBM spacex_launch_dash.csv in the same directory.
"""
from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

spacex_df = pd.read_csv(Path(__file__).with_name('spacex_launch_dash.csv'))
app = Dash(__name__)
app.layout = html.Div([
    html.H1('SpaceX Launch Records Dashboard', style={'textAlign': 'center'}),
    # TASK 1
    dcc.Dropdown(id='site-dropdown', options=[{'label':'All Sites','value':'ALL'}] +
        [{'label':site,'value':site} for site in sorted(spacex_df['Launch Site'].unique())],
        value='ALL', placeholder='Select a Launch Site here', searchable=True, clearable=False),
    dcc.Graph(id='success-pie-chart'),
    html.P('Payload range (kg):'),
    # TASK 3
    dcc.RangeSlider(id='payload-slider', min=0, max=10000, step=1000,
                    marks={i:str(i) for i in range(0,10001,1000)}, value=[0,10000]),
    dcc.Graph(id='success-payload-scatter-chart')
], style={'maxWidth':'1200px','margin':'auto','padding':'20px'})

# TASK 2
@app.callback(Output('success-pie-chart','figure'), Input('site-dropdown','value'))
def get_pie_chart(entered_site):
    if entered_site == 'ALL':
        counts = spacex_df.groupby('Launch Site', as_index=False)['class'].sum()
        return px.pie(counts, names='Launch Site', values='class',
                      title='Total Successful Launches by Site')
    selected = spacex_df[spacex_df['Launch Site'] == entered_site]
    counts = selected['class'].value_counts().reindex([0,1],fill_value=0).rename_axis('class').reset_index(name='Count')
    counts['Outcome'] = counts['class'].map({0:'Failure',1:'Success'})
    return px.pie(counts, names='Outcome', values='Count',
                  title=f'Success vs. Failure — {entered_site}')

# TASK 4
@app.callback(Output('success-payload-scatter-chart','figure'),
              Input('site-dropdown','value'), Input('payload-slider','value'))
def get_scatter_chart(entered_site, payload_range):
    filtered = spacex_df[spacex_df['Payload Mass (kg)'].between(*payload_range)]
    if entered_site != 'ALL':
        filtered = filtered[filtered['Launch Site'] == entered_site]
    fig = px.scatter(filtered, x='Payload Mass (kg)', y='class',
                     color='Booster Version Category', hover_data=['Launch Site'],
                     title=f'Payload Mass vs. Launch Outcome — {entered_site}',
                     labels={'class':'Landing outcome (0 = Failure, 1 = Success)'})
    fig.update_yaxes(tickvals=[0,1], range=[-0.15,1.15])
    return fig

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8050, debug=False)
