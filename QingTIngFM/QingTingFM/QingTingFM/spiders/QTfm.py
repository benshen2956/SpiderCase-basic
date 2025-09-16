import scrapy

from scrapy import cmdline


class QTfmSpider(scrapy.Spider):
    name = "QTfm"
    allowed_domains = ["m.qtfm.cn","pic.qtfm.cn"]
    start_urls = ["https://m.qtfm.cn/rank"]

    def parse(self, response,**kwargs):
        print('1.',response.url)
        print('2.',response.request.headers)
        a_list = response.xpath('//div[@class="rank-list"]/a')
        for a_item in a_list:
            # rank_num = a_item.xpath(".//div[@class='badge']/text()").extract_first()
            img_url = a_item.xpath("./img/@src").extract_first()
            title = a_item.xpath(".//div[@class='title']/text()").extract_first()
            # desc = a_item.xpath(".//div[@class='desc']/text()").extract_first()
            # yield {
            #     'rank_num':rank_num,
            #     'img_url':img_url,
            #     'title':title,
            #     'desc':desc
            # }
            #cb_kwargs就是用于给callback传递参数的，而且必须严格对照
            yield scrapy.Request(img_url,callback=self.image_parse,cb_kwargs={'image_name':title})
    @staticmethod
    def image_parse(response,image_name):#response框架自己会构造的
        yield {
            'image_name':image_name,
            'image_content':response.body,
        }
if __name__ == '__main__':
    cmdline.execute('scrapy crawl QTfm'.split())
