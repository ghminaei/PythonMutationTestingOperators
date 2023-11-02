async def async_generator():
    for i in range(3):
        yield f'Item {i}'
