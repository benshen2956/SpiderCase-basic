# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

import pymongo
class QingtingfmPipeline:
    def process_item(self, item, spider):
        mongo_client = pymongo.MongoClient('localhost', 27017)
        collection = mongo_client['py_spider']['QingTingFM']
        collection.insert_one(item)


