import scrapy


class CryptoSpider(scrapy.Spider):
    name = "crypto_prices"
    allowed_domains = ["coingecko.com"]
    start_urls = ["https://www.coingecko.com/en"]

    custom_settings = {
        "DOWNLOAD_DELAY": 1,  # avoid hitting site too fast
        "USER_AGENT": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/123.0 Safari/537.36"
    }

    def parse(self, response):
        # Each row = one cryptocurrency
        for row in response.css('table.table tbody tr'):
            yield {
                "name": row.css('a.tw-hidden.font-bold::text').get(default="N/A").strip(),
                "symbol": row.css('span.coin-item-symbol::text').get(default="N/A").strip(),
                "price_usd": self.clean_number(row.css('td.td-price span::text').get()),
                "24h_change": self.clean_number(row.css('td.td-change24h span::text').get()),
                "market_cap": self.clean_number(row.css('td.td-market_cap span::text').get()),
                "volume_24h": self.clean_number(row.css('td.td-liquidity_score span::text').get()),
                "circulating_supply": self.clean_number(row.css('td.td-supply span::text').get())
            }

        # Handle pagination (next page button)
        next_page = response.css("a.page-link[rel=next]::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def clean_number(self, text):
        """Convert '$1,234.56' or '5.67%' → '1234.56' or '5.67'."""
        if not text:
            return None
        return (
            text.replace("$", "")
                .replace(",", "")
                .replace("%", "")
                .strip()
        )
