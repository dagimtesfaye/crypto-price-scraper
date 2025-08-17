import scrapy


class CryptoSpider(scrapy.Spider):
    name = "crypto_prices"
    allowed_domains = ["coingecko.com"]
    start_urls = ["https://www.coingecko.com/en"]

    def parse(self, response):
        # Each row contains one cryptocurrency
        for row in response.css('table.table tbody tr'):
            yield {
                'name': row.css('a.tw-hidden.font-bold::text').get(),
                'symbol': row.css('span.coin-item-symbol::text').get(),
                'price_usd': row.css('td.td-price span::text').get(),
                '24h_change': row.css('td.td-change24h span::text').get(),
                'market_cap': row.css('td.td-market_cap span::text').get(),
            }
