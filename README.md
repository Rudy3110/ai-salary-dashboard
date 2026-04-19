# AI Impact on Salary & Workforce Analysis

An interactive Dash dashboard analyzing how AI adoption has impacted salaries and job roles across industries.

## 📊 Key Insights

### 1. **Salary Growth After AI Adoption**
- **Average salary increased:** ₹85,000 → ₹102,000
- **Overall growth:** ~20%
- **Insight:** AI adoption has led to a significant 20% average salary increase across industries.

### 2. **Top Benefiting Job Roles**
- **Data Scientists** show highest salary growth
- Followed by Product Managers and Software Engineers
- HR & Marketing roles show comparatively lower growth
- **Insight:** Technical and AI-related roles benefit the most from AI transformation.

### 3. **Experience vs Salary Trend**
- Salary increases consistently with experience
- Post-AI salaries show steeper growth curve
- Senior professionals benefit more from AI tools
- **Insight:** AI amplifies earning potential more significantly at higher experience levels.

### 4. **Salary Before vs After AI (Role-wise)**
- Every role shows noticeable salary improvement
- Highest gap in data-related roles
- Lowest gap in HR roles
- **Insight:** AI adoption impacts all roles, but the magnitude varies by job function.

### 5. **Salary Distribution After AI**
- Most salaries fall between ₹70,000 – ₹120,000
- Fewer high-end outliers (top professionals)
- **Insight:** AI is raising overall salary standards, not just top-tier salaries.

### 6. **Workforce Skill Shift**
- **Higher growth in:** Data-driven roles, Decision-making roles
- **Lower growth in:** Administrative roles
- **Insight:** AI is shifting demand toward analytical and strategic job roles.

### 7. **Role-wise Contribution to Total Salary**
- Largest share: Software Engineers & Data Scientists
- Smaller share: HR & Marketing
- **Insight:** Tech roles dominate salary distribution in the AI-driven economy.

## 📈 Dashboard Features

The interactive dashboard includes:
- ✅ Salary Before vs After AI comparison (Bar Chart)
- ✅ Salary Trend by Experience (Line Chart)
- ✅ Experience vs Salary scatter plot by role
- ✅ Top roles by salary growth
- ✅ Salary distribution histogram
- ✅ Role-wise salary distribution (Pie Chart)
- ✅ KPI cards showing key metrics

## � Dashboard Screenshots

### KPI Overview
![Dashboard Overview](screenshots/screenshot1.png)

### Top Benefiting Roles
![Top Roles](screenshots/screenshot2.png)

### Experience Trends
![Experience Trend](screenshots/screenshot3.png)

### Role-wise Salary Comparison
![Role Comparison](screenshots/screenshot4.png)

### Experience vs Salary Scatter Plot
![Scatter Plot](screenshots/screenshot5.png)

### Role Contribution & Distribution
![Pie Chart](screenshots/screenshot6.png)

## �🚀 Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/salary-ai-impact-app.git
cd salary-ai-impact-analysis
```

2. **Create a virtual environment** (optional but recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 📝 Usage

Run the dashboard:
```bash
python app.py
```

The dashboard will start on `http://127.0.0.1:8050/`

## 📁 Project Structure

```
salary-ai-impact-analysis/
├── app.py                   # Main dashboard application
├── Salary impact.xlsx       # Data source
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── .gitignore              # Git ignore rules
├── .env.example            # Environment variables template
└── LICENSE                 # MIT License
```

## 📊 Data Source

The analysis is based on the `Salary impact.xlsx` file containing:
- Job Roles
- Salary Before AI
- Salary After AI
- Years of Experience

## 🎨 Technology Stack

- **Pandas** - Data processing and analysis
- **Dash** - Interactive web framework
- **Plotly** - Data visualization
- **Openpyxl** - Excel file handling

## 💡 How to Interpret the Dashboard

1. **KPI Cards (Top)** - Quick metrics overview
2. **Bar Chart** - Compare salaries before and after AI by role
3. **Line Chart** - Understand salary progression with experience
4. **Scatter Plot** - See correlation between experience and salary by role
5. **Growth Chart** - Identify which roles benefit most from AI
6. **Distribution Chart** - Understand salary ranges post-AI
7. **Pie Chart** - See which roles contribute most to total salary pool

## 🔄 Future Enhancements

- [ ] Add filtering by job role
- [ ] Export data to CSV
- [ ] Add date-range selection
- [ ] Include industry-wise breakdown
- [ ] Add predictive salary trends

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👨‍💻 Author

Created as an analysis tool for understanding AI's impact on salaries and workforce.

## 🤝 Contributing

Contributions are welcome! Feel free to:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📧 Contact & Support

For questions or issues, please open an issue on GitHub.
