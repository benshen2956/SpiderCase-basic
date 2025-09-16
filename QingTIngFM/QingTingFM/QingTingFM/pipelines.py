# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

import pymongo
import os

from pandas.core.missing import clean_fill_method


class QingtingfmPipeline:
    @classmethod
    def clean_filename(self,filename):
        illegal_chars = {'\\', '/', ':', '*', '?', '"', '<', '>', '|'}
        # 遍历非法字符，逐个替换为下划线
        for char in illegal_chars:
            filename = filename.replace(char, '_')
        return filename if filename else "unknown_image"
    def process_item(self, item, spider):
        # mongo_client = pymongo.MongoClient('localhost', 27017)
        # collection = mongo_client['py_spider']['QingTingFM']
        # collection.insert_one(item)
        download_path = os.getcwd() + '\\download\\'
        print(download_path)
        if not os.path.exists(download_path):
            os.makedirs(download_path)
        image_name = self.clean_filename(item.get('image_name')) + '.jpeg'
        image_content = item.get('image_content')
        if image_name:
            with open(download_path + image_name, 'wb') as f:
                f.write(image_content)
                print('保存成功：',image_name)



