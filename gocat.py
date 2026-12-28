import aiohttp
import asyncio
import argparse
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-u", "--url", required=True, help="Target base URL")
    parser.add_argument('-w', '--wordlist', required=True, help="Path to wordlist")
    parser.add_argument('-t', '--threads', type=int, default=10, help='Concurrency limit')
    parser.add_argument('-x', '--extensions', type=lambda x: x if x.startswith('.') else f'.{x}', nargs='+', default=[],help='List of extensions to append to each word')
    args = parser.parse_args()
    asyncio.run(main(args))
