# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import pymongo
import os
class DoubanspiderPipeline:
    def process_item(self, item, spider):
        _type = item.get('type')

        if _type == 'info':
            mongo_client = pymongo.MongoClient('localhost', 27017)
            collection = mongo_client['py_spider']['douban']
            collection.insert_one(item)
            print('插入成功！')


        elif _type == 'pic':

            download_path = os.getcwd() + '\\download\\'

            if not os.path.exists(download_path):
                os.makedirs(download_path)
            _pic_name = item.get('pic_name') + '.jpg'
            pic_data = item.get('pic_data')

            with open(download_path + _pic_name, 'wb') as f:
                f.write(pic_data)
                print('保存成功', _pic_name)
        else:
            print('类型不匹配！')