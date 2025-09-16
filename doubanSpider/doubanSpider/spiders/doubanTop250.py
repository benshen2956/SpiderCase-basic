import scrapy
from scrapy import cmdline
from sympy.polys.ring_series import rs_series_from_list


class Doubantop250Spider(scrapy.Spider):
    name = "doubanTop250"
    allowed_domains = ["movie.douban.com","doubanio.com"]
    start_urls = ["https://movie.douban.com/top250"]

    def parse(self, response,**kwargs):
        a_list = response.xpath('//ol[@class="grid_view"]/li')
        for a_item in a_list:
            title = a_item.xpath(".//a/span[@class='title']/text()").extract_first()
            rating_num = a_item.xpath(".//span[@class='rating_num']/text()").extract_first()
            reviewer_num = a_item.xpath(".//div[@class='bd']/div/span[4]/text()").extract_first()
            quote = a_item.xpath(".//div[@class='bd']/p[@class='quote']/span/text()").extract_first()
            pic_url = a_item.xpath(".//a/img/@src").extract_first()
            yield {
                "type":'info',
                "title": title,
                "rating_num": rating_num,
                "reviewer_num": reviewer_num,
                'quote': quote,
            }
            yield scrapy.Request(url=pic_url,callback=self.pic_parse,cb_kwargs={'pic_name':title})
        next_url = response.xpath('//span[@class="next"]/a/@href').extract_first()
        if next_url:
            next_url = response.urljoin(next_url)
            print('开始抓取下一页')
            yield scrapy.Request(url=next_url,callback=self.parse)
        else:
            print("全部抓取成功！")

    @staticmethod
    def pic_parse(response,pic_name):
        yield {
            'type':'pic',
            'pic_name':pic_name,
            'pic_data':response.body,
            }

if __name__ == '__main__':
    cmdline.execute('scrapy crawl doubanTop250'.split())

