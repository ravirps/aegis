# test_connection.py
from app.kernel import create_kernel

async def main():
    kernel = create_kernel(verbose=True)
    
    # Simple test prompt
    result = await kernel.invoke_prompt(
        "Say 'Aegis Security System is ready!' in one sentence."
    )
    
    print("\n✅ Test Result:", result)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())