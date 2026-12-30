from step4_simple import LruCache

if __name__ == "__main__":
    cache = LruCache(capacity=2)
    cache.set("mouse", "page 1")
    cache.set("lamp", "page 2")
    cache.get("mouse")
    cache.set("desk", "page 3")  # full: who has to go?
    for key in ("mouse", "lamp", "desk"):
        print(f"{key}:", cache.get(key))
