import webbrowser
import time

urls = [
    "https://www.youtube.com/watch?v=6ir6hMifJXE&list=PLDThIjId_H9U",
    "https://www.youtube.com/watch?v=GDD52QtiZLo&list=PLOBLSXmxQjI0",
    "https://www.youtube.com/watch?v=8KX_4yJizh0&list=PLdsJwRHscZZQ",
    "https://www.youtube.com/watch?v=wCr7Nrs5_08&list=PLS9zAll53vcE&pp=sAgC",
    "https://www.youtube.com/watch?v=NDnW6fxpWcQ&list=PLVYzXE4MCP-4",
    "https://www.youtube.com/watch?v=aiEnnmf9GoI&list=PLd00iNoO6w3k",
    "https://www.youtube.com/watch?v=zmtlw-AFNhI&list=PLZKmSnHvlemU",
    "https://www.youtube.com/watch?v=Khd7YHBbBHc&list=PLDRmTaI4E4jM&pp=sAgC",
    "https://www.youtube.com/watch?v=dMwrIktPUcM&list=PLSD47AcmSuMA&pp=sAgC"
]

for url in urls:
    webbrowser.open_new_tab(url)
    time.sleep(0)  # Wait 1 second before opening the next tab