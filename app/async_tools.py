
import asyncio
import random
import time

from app.tools import get_order, get_customer, check_policy


async def async_get_order(order_id):
    await asyncio.sleep(1)
    return get_order(order_id)


async def async_get_customer(customer_id):
    await asyncio.sleep(1)
    return get_customer(customer_id)


async def async_check_policy(order_id):
    await asyncio.sleep(1)
    return check_policy(order_id)


async def tool_with_retry(tool_function, *args):
    for attempt in range(3):
        try:
            if random.random() < 0.3:
                raise TimeoutError("Tool timeout")

            return await tool_function(*args)

        except Exception as error:
            print("Tool failed:", error)

            if attempt < 2:
                print("Retry:", attempt + 1)
                await asyncio.sleep(0.5)
            else:
                return {"error": str(error)}


async def run_parallel():
    start = time.time()

    results = await asyncio.gather(
        tool_with_retry(async_get_order, 1042),
        tool_with_retry(async_get_customer, 5),
        tool_with_retry(async_check_policy, 1042)
    )

    end = time.time()

    print("\nParallel Results:")
    print("Order:", results[0])
    print("Customer:", results[1])
    print("Policy:", results[2])

    print(
        "\nParallel execution time:",
        round(end - start, 2),
        "seconds"
    )

    return results


async def main():
    print("SEQUENTIAL EXECUTION")

    start = time.time()

    order = await async_get_order(1042)
    customer = await async_get_customer(5)
    policy = await async_check_policy(1042)

    sequential_time = time.time() - start

    print("Order:", order)
    print("Customer:", customer)
    print("Policy:", policy)

    print("\nSequential time:", round(sequential_time, 2), "seconds")

    print("\nPARALLEL EXECUTION")

    await run_parallel()


if __name__ == "__main__":
    asyncio.run(main())
