import aiohttp
import asyncio
import argparse

async def fetch (session: aiohttp.ClientSession, sem: asyncio.Semaphore, url: str, path: str):
    target = f"{url.rstrip('/')}/{path.lstrip('/')}"
    async with sem:
        try:
            async with session.get(target) as response:
                if response.status != 404:
                    print(f"[{response.status}] {target}")
        except (aiohttp.ClientError, asyncio.TimeoutError) as e:
            print(f"[ERR] {target} -> {e}")

async def main(args : argparse.Namespace):
    with open(args.wordlist, 'r', encoding='utf-8', errors='ignore') as f:
        worldlist = [line.strip() for line in f if line.strip()]

    print(f"[*] Starting scan on {args.url} with {args.threads} threads")
    sem = asyncio.Semaphore(args.threads)
    timeout = aiohttp.ClientTimeout(total=10)

    async with aiohttp.ClientSession(timeout=timeout) as session:
        tasks = [
            fetch(session, sem, args.url, word + ext)
            for word in worldlist 
            for ext in ['', *args.extensions]
        ]
        await asyncio.gather(*tasks)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-u", "--url", required=True, help="Target base URL")
    parser.add_argument('-w', '--wordlist', required=True, help="Path to wordlist")
    parser.add_argument('-t', '--threads', type=int, default=10, help='Concurrency limit')
    parser.add_argument('-x', '--extensions', type=lambda x: x if x.startswith('.') else f'.{x}', nargs='+', default=[],help='List of extensions to append to each word')
    args = parser.parse_args()
    asyncio.run(main(args))
