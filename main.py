import asyncio
import time

async def io_bound_task(task_id, delay):
    print(f"Task {task_id} boshlandi")
    await asyncio.sleep(delay)
    print(f"Task {task_id} tugadi")

async def main():
    start_time = time.time()

    tasks = [
        io_bound_task(1, 2),
        io_bound_task(2, 3),
        io_bound_task(3, 1),
        io_bound_task(4, 4),
        io_bound_task(5, 2)
    ]

    await asyncio.gather(*tasks)

    end_time = time.time()
    print(f"Tasklar tugagan vaqti: {end_time - start_time} soniya")

asyncio.run(main())
```

Kodni ishga tushirish uchun quyidagilarni amalga oshiring:

1. Python ni o'rnatib olgan bo'lsangiz, quyidagi kodni ishga tushirib ko'ring.
2. Agar siz Python ni o'rnatmagan bo'lsangiz, quyidagi link orqali Python ni o'rnatib olasiz: https://www.python.org/downloads/
3. Python ni o'rnatib olganidan keyin, quyidagi kodni ishga tushirib ko'ring.
