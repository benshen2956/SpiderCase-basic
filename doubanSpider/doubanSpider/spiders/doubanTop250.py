import scrapy


class Doubantop250Spider(scrapy.Spider):
    name = "doubanTop250"
    allowed_domains = ["movie.douban.com"]
    start_urls = ["https://movie.douban.com/top250"]

    def parse(self, response,**kwargs):
        _item = 
