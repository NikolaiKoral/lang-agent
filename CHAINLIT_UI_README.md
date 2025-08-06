# 🚀 Conversational Business Analyst UI - Chainlit

This is a conversational interface for the Langroid Business Analyst System that replicates the chat-based workflow from the original React tool.

## 🎯 Features

- **📁 File Upload**: Upload Excel files and discuss them through natural conversation
- **💬 Conversational Flow**: Chat about your business data before running formal analysis
- **🇩🇰 Danish Business Standards**: Native support for Danish terminology and business practices
- **🤖 Multi-Agent Analysis**: Seamless integration with specialized business analyst agents
- **📊 Progressive Results**: From chat insights to comprehensive business cases

## 🛠️ Installation

### Prerequisites

```bash
# Install Chainlit
pip install chainlit

# Install required dependencies
pip install pandas openpyxl python-dotenv

# Install Langroid (if not already installed)
pip install -e ".[dev]"
```

### Setup Environment

1. **Create `.env` file** (if not exists):
```bash
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_API_KEY=AI...
```

2. **Configuration files** (already created):
- `.chainlit/config.toml` - Chainlit configuration
- `chainlit.md` - Welcome page content

## 🚀 Usage

### Start the Conversational Interface

```bash
cd /Users/nikolailind/Documents/GitHub/langroid
chainlit run chainlit_business_analyst.py
```

The interface will be available at: **http://localhost:8000**

### Workflow

1. **Upload Excel Files**: Start by uploading your business data (Excel files)
2. **Discuss Your Data**: Chat naturally about your business challenges
3. **Build Context**: The system remembers your conversation for analysis
4. **Trigger Analysis**: Say "kør analyse" to start comprehensive multi-agent analysis
5. **Get Results**: Receive detailed business case with Danish terminology

### Example Conversation Flow

```
🤖: "Velkommen! Upload dine Excel filer for at starte analysen."

👤: [Uploads Beregning CC.xlsx]

🤖: "Jeg kan se C&C data med 313.850 kr årligt tab på små ordrer. 
     Hvad overvejer I at gøre ved dette?"

👤: "Vi tænker på et 25 kr gebyr på ordrer under 150 kr"

🤖: "Glimrende! 73% af konkurrenter har lignende gebyrer. 
     Skal jeg analysere den fulde finansielle påvirkning?"

👤: "Ja, kør den fulde analyse"

🤖: [Starts multi-agent analysis with progress indicators]
     ✅ Danish Business Case Agent
     ✅ Financial Analyst Agent  
     ✅ Traffic Analysis Agent
     ✅ Phase Implementation Agent
     ✅ Excel Generator Agent

🤖: [Delivers comprehensive business case with Danish terminology]
```

## 🎛️ Configuration

### Chainlit Settings (`.chainlit/config.toml`)

- **Multi-modal**: Enabled for Excel file uploads
- **Theme**: Custom blue theme matching business branding
- **UI**: Danish business analyst branding

### Features Available

- **File Upload**: Excel (.xlsx, .xls) up to 10MB
- **Chat History**: Conversation context preserved
- **Progress Indicators**: Visual feedback during analysis
- **Results Formatting**: Professional business case output
- **Danish UI**: Titles and descriptions in Danish

## 🤖 AI Agents Integration

The conversational interface integrates with:

- **🇩🇰 DanishBusinessCaseAgent**: Danish terminology and standards
- **💰 FinancialAnalystAgent**: ROI and financial modeling
- **📊 TrafficAnalysisAgent**: E-commerce and conversion analysis
- **⚡ PhaseImplementationAgent**: Fase 1/2/3 planning
- **📋 ExcelGeneratorAgent**: Business case generation

## 📝 Commands & Triggers

- **"kør analyse"** / **"run analysis"** - Start formal multi-agent analysis
- **"fuld analyse"** - Comprehensive business case analysis
- **File upload** - Automatically processes and discusses Excel data
- **Natural questions** - Ask about ROI, implementation, competitors, etc.

## 🎨 Customization

### Modify Agent Responses

Edit `chainlit_business_analyst.py`:
- `get_business_insights()` - Customize chat responses
- `run_multi_agent_analysis()` - Modify analysis workflow
- `process_excel_file()` - Change file processing logic

### UI Styling

Edit `.chainlit/config.toml`:
- Theme colors
- UI layout
- File upload settings

### Content

Edit `chainlit.md`:
- Welcome message
- Instructions
- Feature descriptions

## 🐛 Troubleshooting

### Common Issues

1. **"Module not found" errors**: Ensure all dependencies are installed
2. **File upload failures**: Check file size (<10MB) and format (Excel)
3. **API errors**: Verify API keys in `.env` file
4. **Port conflicts**: Use `chainlit run --port 8001` for different port

### Debug Mode

Add logging to see what's happening:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 🔄 Development

### Adding New Features

1. **New Agent Integration**: Add agent imports and calls in main file
2. **Enhanced File Processing**: Modify `process_excel_file()` function  
3. **Custom Analysis Types**: Extend `get_business_insights()` logic
4. **UI Improvements**: Update Chainlit configuration

### Testing

Test the interface with different scenarios:
- Various Excel file formats
- Different business questions
- Error conditions
- Long conversations

## 📈 Future Enhancements

- **Real-time Charts**: Add visualization during conversation
- **Voice Input**: Speech-to-text for hands-free interaction
- **Multi-language**: Support for English alongside Danish
- **Advanced File Types**: PDF, CSV, and database connections
- **Collaborative Features**: Multi-user sessions

---

🎉 **Ready to analyze your business data conversationally!**

Start with: `chainlit run chainlit_business_analyst.py`