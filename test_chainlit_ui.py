#!/usr/bin/env python3
"""
Test script for the Chainlit Business Analyst UI

This script tests the core functionality without requiring the full Chainlit interface.
"""

import asyncio
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

# Test the core functions
async def test_excel_processing():
    """Test Excel file processing"""
    print("🧪 Testing Excel file processing...")
    
    from chainlit_business_analyst import process_excel_file, MOCK_EXCEL_DATA
    
    # Test with mock data
    result = await process_excel_file("/fake/path", "Beregning CC.xlsx")
    
    assert result["success"] == True
    assert "key_insights" in result
    assert len(result["key_insights"]) > 0
    
    print("✅ Excel processing test passed")
    print(f"   Insights: {len(result['key_insights'])} items")
    print(f"   Business context: {result['business_context']}")


async def test_business_insights():
    """Test business insights generation"""
    print("\n🧪 Testing business insights generation...")
    
    from chainlit_business_analyst import get_business_insights
    
    # Test fee-related question
    file_context = {"files": [{"name": "test.xlsx"}]}
    result = await get_business_insights("Skal vi implementere et gebyr på små ordrer?", file_context)
    
    assert "response" in result
    assert "questions" in result
    assert "suggestions" in result
    
    print("✅ Business insights test passed")
    print(f"   Response length: {len(result['response'])} characters")
    print(f"   Questions: {len(result['questions'])}")
    print(f"   Suggestions: {len(result['suggestions'])}")


async def test_multi_agent_analysis():
    """Test multi-agent analysis simulation"""
    print("\n🧪 Testing multi-agent analysis...")
    
    from chainlit_business_analyst import run_multi_agent_analysis
    
    result = await run_multi_agent_analysis()
    
    assert "executive_summary" in result
    assert "key_findings" in result
    assert "implementation_phases" in result
    assert len(result["implementation_phases"]) == 3
    
    print("✅ Multi-agent analysis test passed")
    print(f"   Key findings: {len(result['key_findings'])}")
    print(f"   Implementation phases: {len(result['implementation_phases'])}")
    print(f"   ROI: {result['financial_impact']['roi_3_years']}")


async def test_conversation_context():
    """Test conversation context management"""
    print("\n🧪 Testing conversation context...")
    
    from chainlit_business_analyst import conversation_context
    
    # Reset context
    conversation_context.clear()
    conversation_context.update({
        "uploaded_files": [],
        "business_context": "",
        "analysis_focus": [],
        "key_metrics": {},
        "current_scenario": None,
        "chat_history": [],
    })
    
    # Test file processing adds to context
    from chainlit_business_analyst import process_excel_file
    await process_excel_file("/fake/path", "Beregning CC.xlsx")
    
    assert len(conversation_context["uploaded_files"]) > 0
    assert conversation_context["uploaded_files"][0]["name"] == "Beregning CC.xlsx"
    
    # Test chat adds to context
    from chainlit_business_analyst import get_business_insights
    await get_business_insights("Test message", {})
    
    assert len(conversation_context["chat_history"]) >= 2  # User + assistant
    
    print("✅ Conversation context test passed")
    print(f"   Uploaded files: {len(conversation_context['uploaded_files'])}")
    print(f"   Chat history: {len(conversation_context['chat_history'])}")


def test_imports():
    """Test that all required modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        import chainlit as cl
        print("✅ Chainlit imported successfully")
    except ImportError as e:
        print(f"❌ Chainlit import failed: {e}")
        print("   Install with: pip install chainlit")
        return False
    
    try:
        import pandas as pd
        print("✅ Pandas imported successfully")
    except ImportError as e:
        print(f"❌ Pandas import failed: {e}")
        print("   Install with: pip install pandas")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✅ Python-dotenv imported successfully")
    except ImportError as e:
        print(f"❌ Python-dotenv import failed: {e}")
        print("   Install with: pip install python-dotenv")
        return False
    
    return True


async def main():
    """Run all tests"""
    print("🚀 Testing Chainlit Business Analyst UI Components")
    print("=" * 60)
    
    # Test imports first
    if not test_imports():
        print("\n❌ Import tests failed. Please install missing dependencies.")
        return
    
    # Test core functionality
    try:
        await test_excel_processing()
        await test_business_insights()
        await test_multi_agent_analysis()
        await test_conversation_context()
        
        print("\n" + "=" * 60)
        print("🎉 All tests passed! The Chainlit interface is ready to use.")
        print("\n📋 Next steps:")
        print("1. Set up your .env file with API keys")
        print("2. Run: chainlit run chainlit_business_analyst.py")
        print("3. Navigate to: http://localhost:8000")
        print("4. Upload Excel files and start chatting!")
        
    except Exception as e:
        print(f"\n❌ Test failed: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())