import asyncio
from app.async_tools import async_get_order, async_get_customer


# Run two independent tasks in parallel
async def run_parallel_tasks():

    print("Starting parallel tasks...")

    order_result, customer_result = await asyncio.gather(
        async_get_order(1042),
        async_get_customer(5)
    )

    # Aggregate both results into one answer
    final_answer = {
        "order_details": order_result,
        "customer_details": customer_result
    }

    print("\nCombined Result:")
    print(final_answer)

    return final_answer


if __name__ == "__main__":
    asyncio.run(run_parallel_tasks())