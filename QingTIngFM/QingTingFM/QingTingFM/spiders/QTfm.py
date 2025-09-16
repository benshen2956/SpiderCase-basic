import scrapy
from docutils.nodes import title
from scrapy import cmdline


class QTfmSpider(scrapy.Spider):
    name = "QTfm"
    allowed_domains = ["m.qtfm.cn"]
    start_urls = ["https://m.qtfm.cn/rank"]

    def parse(self, response,**kwargs):
        print('1.',response.url)
        print('2.',response.request.headers)
        a_list = response.xpath('//div[@class="rank-list"]/a')
        for a_item in a_list:
            rank_num = a_item.xpath(".//div[@class='badge']/text()").extract_first()
            img_url = a_item.xpath("./img/@src").extract_first()
            title = a_item.xpath(".//div[@class='title']/text()").extract_first()
            desc = a_item.xpath(".//div[@class='desc']/text()").extract_first()
            yield {
                'rank_num':rank_num,
                'img_url':img_url,
                'title':title,
                'desc':desc
            }
if __name__ == '__main__':
    cmdline.execute('scrapy crawl QTfm'.split())
