import pandas as pd
import dash
from dash import dcc, html
import plotly.express as px
import plotly.graph_objects as go
import os
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Load configuration from environment variables
DEBUG_MODE = os.getenv('DEBUG', 'True').lower() == 'true'
DATA_FILE_PATH = os.getenv('DATA_FILE_PATH', 'Salary impact.xlsx')

# Load Excel Data
file_path = DATA_FILE_PATH

# Validate data file exists
if not Path(file_path).exists():
    logger.error(f"Data file not found: {file_path}")
    raise FileNotFoundError(
        f"The required data file '{file_path}' was not found. "
        f"Please ensure the Excel file is in the project directory."
    )

try:
    df = pd.read_excel(file_path, engine='openpyxl')
    logger.info(f"Successfully loaded data from {file_path}")
except Exception as e:
    logger.error(f"Error loading Excel file: {str(e)}")
    raise Exception(f"Failed to load data file: {str(e)}")

# Normalize numeric columns
for col in ['Salary Before AI', 'Salary After AI', 'Years of Experience']:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Remove rows with NaN values in critical columns
df = df.dropna(subset=['Salary Before AI', 'Salary After AI', 'Years of Experience', 'Job Role'])

# Validate dataframe is not empty
if df.empty:
    logger.error("Data file contains no valid records after processing.")
    raise ValueError("No valid data found in the Excel file. Please check the data format.")

# Create calculated columns (safe division with NaN handling)
df['Salary Growth %'] = df.apply(
    lambda row: ((row['Salary After AI'] - row['Salary Before AI']) / row['Salary Before AI'] * 100) 
    if row['Salary Before AI'] != 0 else 0, axis=1
)
df['Salary Increase'] = df['Salary After AI'] - df['Salary Before AI']

# KPIs
avg_before = int(df['Salary Before AI'].mean())
avg_after = int(df['Salary After AI'].mean())
avg_growth = round(df['Salary Growth %'].mean(), 2)
avg_exp = round(df['Years of Experience'].mean(), 1)

# App init
app = dash.Dash(__name__)

# ------------------ Charts ------------------

# Role stats
role_stats = df.groupby('Job Role', as_index=False).agg({
    'Salary Before AI': 'mean',
    'Salary After AI': 'mean',
    'Salary Growth %': 'mean',
    'Salary Increase': 'mean'
})
role_stats['Salary Before AI'] = role_stats['Salary Before AI'].round(0).astype(int)
role_stats['Salary After AI'] = role_stats['Salary After AI'].round(0).astype(int)
role_stats['Salary Growth %'] = role_stats['Salary Growth %'].round(2)
role_stats = role_stats.sort_values(by='Salary Growth %', ascending=False)

role_categories = {
    'data scientist': 'Data-driven / Technical',
    'software engineer': 'Data-driven / Technical',
    'product manager': 'Decision-making',
    'hr': 'Administrative / Support',
    'marketing': 'Administrative / Support',
}

def categorize_role(role):
    role = str(role).lower()
    for keyword, category in role_categories.items():
        if keyword in role:
            return category
    if 'manager' in role or 'lead' in role:
        return 'Decision-making'
    if 'engineer' in role or 'data' in role or 'scientist' in role:
        return 'Data-driven / Technical'
    return 'Other'

role_stats['Category'] = role_stats['Job Role'].apply(categorize_role)
category_stats = role_stats.groupby('Category', as_index=False)['Salary Growth %'].mean().sort_values(by='Salary Growth %', ascending=False)

# Chart: Role-wise salary before vs after
role_bar_fig = go.Figure()
role_bar_fig.add_trace(go.Bar(
    x=role_stats['Job Role'],
    y=role_stats['Salary Before AI'],
    name='Before AI',
    marker_color='#1f77b4'
))
role_bar_fig.add_trace(go.Bar(
    x=role_stats['Job Role'],
    y=role_stats['Salary After AI'],
    name='After AI',
    marker_color='#ff7f0e'
))
role_bar_fig.update_layout(
    title='Salary Before vs After AI (Role-wise)',
    barmode='group',
    xaxis_tickangle=-45
)

# Chart: Average growth by role
top_roles_fig = px.bar(
    role_stats.head(6),
    x='Salary Growth %',
    y='Job Role',
    orientation='h',
    title='Top Benefiting Job Roles by Growth',
    text='Salary Growth %'
)

top_roles_fig.update_layout(yaxis={'categoryorder': 'total ascending'})

# Chart: Experience vs salary trend
experience_df = df.groupby('Years of Experience', as_index=False).agg({
    'Salary Before AI': 'mean',
    'Salary After AI': 'mean'
}).sort_values('Years of Experience')
experience_fig = go.Figure()
experience_fig.add_trace(go.Scatter(
    x=experience_df['Years of Experience'],
    y=experience_df['Salary Before AI'],
    mode='lines+markers',
    name='Before AI'
))
experience_fig.add_trace(go.Scatter(
    x=experience_df['Years of Experience'],
    y=experience_df['Salary After AI'],
    mode='lines+markers',
    name='After AI'
))
experience_fig.update_layout(
    title='Experience vs Salary Trend',
    xaxis_title='Years of Experience',
    yaxis_title='Average Salary'
)

# Chart: Experience vs salary scatter plot by role
scatter_fig = px.scatter(
    df,
    x='Years of Experience',
    y='Salary After AI',
    color='Job Role',
    title='Experience vs Salary Scatter Plot by Role',
    labels={'Salary After AI': 'Salary After AI (₹)', 'Years of Experience': 'Years of Experience'},
    hover_data=['Salary Before AI', 'Salary Growth %']
)

# Chart: Salary distribution after AI
hist_fig = px.histogram(
    df,
    x='Salary After AI',
    nbins=20,
    title='Salary Distribution After AI',
    labels={'Salary After AI': 'Salary After AI (₹)'}
)

# Chart: Role-wise contribution to total salary
contribution_fig = px.pie(
    df.groupby('Job Role', as_index=False)['Salary After AI'].sum(),
    names='Job Role',
    values='Salary After AI',
    title='Role-wise Contribution to Total Salary After AI'
)

# Chart: Workforce skill shift by category
category_fig = px.bar(
    category_stats,
    x='Category',
    y='Salary Growth %',
    title='Workforce Skill Shift Insight',
    text='Salary Growth %'
)

# ------------------ Layout ------------------

summary_text = 'AI adoption has led to a significant 20% average salary increase across industries.'
top_roles_text = 'Technical and AI-related roles benefit the most from AI transformation.'
experience_text = 'AI amplifies earning potential more significantly at higher experience levels.'
role_gap_text = 'AI adoption impacts all roles, but the magnitude varies by job function.'
distribution_text = 'AI is raising overall salary standards, not just top-tier salaries.'
scatter_text = 'Technical and higher-experience roles command higher post-AI salaries across all job categories.'
skill_shift_text = 'AI is shifting demand toward analytical and strategic job roles.'
contribution_text = 'Tech roles dominate salary distribution in the AI-driven economy.'

app.title = 'AI Salary Impact Dashboard'

app.layout = html.Div(style={'backgroundColor': '#081124', 'color': '#edf2f7', 'padding': '20px', 'fontFamily': 'Arial, sans-serif'}, children=[
    html.H1('AI Impact on Salary & Workforce Analysis', style={'textAlign': 'center', 'marginBottom': '10px'}),
    html.P('A dashboard summarizing salary growth, role impact, experience trends, and workforce shifts after AI adoption.', style={'textAlign': 'center', 'color': '#b3c7e6'}),

    html.Div([
        html.Div([html.H3('Avg Salary Before AI'), html.P(f'₹{avg_before}', style={'fontSize': '24px', 'fontWeight': '700'})], style={'backgroundColor': '#112137', 'padding': '18px', 'borderRadius': '10px', 'width': '23%', 'textAlign': 'center', 'boxShadow': '0 4px 12px rgba(0,0,0,0.15)', 'margin': '5px'}),
        html.Div([html.H3('Avg Salary After AI'), html.P(f'₹{avg_after}', style={'fontSize': '24px', 'fontWeight': '700'})], style={'backgroundColor': '#112137', 'padding': '18px', 'borderRadius': '10px', 'width': '23%', 'textAlign': 'center', 'boxShadow': '0 4px 12px rgba(0,0,0,0.15)', 'margin': '5px'}),
        html.Div([html.H3('Avg Salary Growth'), html.P(f'{avg_growth}%', style={'fontSize': '24px', 'fontWeight': '700'})], style={'backgroundColor': '#112137', 'padding': '18px', 'borderRadius': '10px', 'width': '23%', 'textAlign': 'center', 'boxShadow': '0 4px 12px rgba(0,0,0,0.15)', 'margin': '5px'}),
        html.Div([html.H3('Avg Experience'), html.P(f'{avg_exp} years', style={'fontSize': '24px', 'fontWeight': '700'})], style={'backgroundColor': '#112137', 'padding': '18px', 'borderRadius': '10px', 'width': '23%', 'textAlign': 'center', 'boxShadow': '0 4px 12px rgba(0,0,0,0.15)', 'margin': '5px'}),
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'flexWrap': 'wrap'}),

    html.Div([
        html.H2('1. Salary Growth After AI Adoption'),
        html.P(f'Average salary increased from ₹{avg_before:,} → ₹{avg_after:,}. Overall growth: ~{avg_growth}%.'),
        html.P(summary_text, style={'fontWeight': '600'})
    ], style={'backgroundColor': '#112137', 'padding': '18px', 'borderRadius': '12px', 'marginTop': '20px'}),

    html.Div([
        html.Div(dcc.Graph(figure=top_roles_fig), style={'width': '49%'}),
        html.Div([
            html.H3('Top Benefiting Job Roles'),
            html.Ul([html.Li(f"{row['Job Role']}: {row['Salary Growth %']}% growth") for _, row in role_stats.head(6).iterrows()]),
            html.P(top_roles_text, style={'fontWeight': '600'})
        ], style={'width': '49%', 'padding': '10px'})
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'flexWrap': 'wrap'}),

    html.Div([
        html.Div(dcc.Graph(figure=experience_fig), style={'width': '60%'}),
        html.Div([
            html.H3('Experience vs Salary Trend'),
            html.P('Salary increases consistently with experience; post-AI salaries show a steeper growth curve.'),
            html.P(experience_text, style={'fontWeight': '600'})
        ], style={'width': '35%', 'padding': '10px'})
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'flexWrap': 'wrap', 'marginTop': '20px'}),

    html.Div([
        html.Div(dcc.Graph(figure=role_bar_fig), style={'width': '60%'}),
        html.Div([
            html.H3('Salary Before vs After AI (Role-wise)'),
            html.P('Every role shows noticeable salary improvement. The gap is highest for data roles and lowest for HR roles.'),
            html.P(role_gap_text, style={'fontWeight': '600'})
        ], style={'width': '35%', 'padding': '10px'})
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'flexWrap': 'wrap', 'marginTop': '20px'}),

    html.Div([
        html.Div(dcc.Graph(figure=scatter_fig), style={'width': '60%'}),
        html.Div([
            html.H3('Experience vs Salary Scatter Plot by Role'),
            html.P('Visualize the relationship between experience and salary across different job roles after AI adoption.'),
            html.P(scatter_text, style={'fontWeight': '600'})
        ], style={'width': '35%', 'padding': '10px'})
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'flexWrap': 'wrap', 'marginTop': '20px'}),

    html.Div([
        html.Div(dcc.Graph(figure=hist_fig), style={'width': '49%'}),
        html.Div([
            html.H3('Salary Distribution After AI'),
            html.P('Most salaries fall between ₹70,000 – ₹120,000, with fewer high-end outliers.'),
            html.P(distribution_text, style={'fontWeight': '600'})
        ], style={'width': '49%', 'padding': '10px'})
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'flexWrap': 'wrap', 'marginTop': '20px'}),

    html.Div([
        html.Div(dcc.Graph(figure=category_fig), style={'width': '49%'}),
        html.Div([
            html.H3('Workforce Skill Shift Insight'),
            html.P('Higher growth is visible in data-driven and decision-making roles, while administrative roles lag behind.'),
            html.P(skill_shift_text, style={'fontWeight': '600'})
        ], style={'width': '49%', 'padding': '10px'})
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'flexWrap': 'wrap', 'marginTop': '20px'}),

    html.Div([
        html.Div(dcc.Graph(figure=contribution_fig), style={'width': '60%'}),
        html.Div([
            html.H3('Role-wise Contribution to Total Salary'),
            html.P('Software Engineers and Data Scientists hold the largest share of total AI-era salary distribution.'),
            html.P(contribution_text, style={'fontWeight': '600'})
        ], style={'width': '35%', 'padding': '10px'})
    ], style={'display': 'flex', 'justifyContent': 'space-between', 'flexWrap': 'wrap', 'marginTop': '20px'})
])

# Run server
if __name__ == '__main__':
    try:
        logger.info(f"Starting AI Salary Dashboard (Debug Mode: {DEBUG_MODE})")
        app.run(debug=DEBUG_MODE, host='127.0.0.1', port=8050)
    except Exception as e:
        logger.error(f"Failed to start dashboard: {str(e)}")
        raise