"""مولّد تلقائياً — مكتبة dupfilter لـ APL.

مكتبة dupfilter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dupfilter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DUPFILTER_FUNCS = {
    "دوبفيلتير_فيلتيرس_اسينك_افتراضي_صفّي": "dupfilter.filters.AsyncDefaultFilter",
    "دوبفيلتير_فيلتيرس_اسينك_افتراضي_صفّي_أدرج": "dupfilter.filters.AsyncDefaultFilter.insert",
    "دوبفيلتير_فيلتيرس_اسينك_افتراضي_صفّي_أدرج_كثير": "dupfilter.filters.AsyncDefaultFilter.insert_many",
    "دوبفيلتير_فيلتيرس_اسينك_افتراضي_صفّي_يكسيستس": "dupfilter.filters.AsyncDefaultFilter.exists",
    "دوبفيلتير_فيلتيرس_اسينك_افتراضي_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.AsyncDefaultFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_اسينك_افتراضي_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.AsyncDefaultFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_اسينك_افتراضي_صفّي_يكسيستس_كثير": "dupfilter.filters.AsyncDefaultFilter.exists_many",
    "دوبفيلتير_فيلتيرس_افتراضي_صفّي": "dupfilter.filters.DefaultFilter",
    "دوبفيلتير_فيلتيرس_افتراضي_صفّي_أدرج": "dupfilter.filters.DefaultFilter.insert",
    "دوبفيلتير_فيلتيرس_افتراضي_صفّي_أدرج_كثير": "dupfilter.filters.DefaultFilter.insert_many",
    "دوبفيلتير_فيلتيرس_افتراضي_صفّي_أغلق": "dupfilter.filters.DefaultFilter.close",
    "دوبفيلتير_فيلتيرس_افتراضي_صفّي_يكسيستس": "dupfilter.filters.DefaultFilter.exists",
    "دوبفيلتير_فيلتيرس_افتراضي_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.DefaultFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_افتراضي_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.DefaultFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_افتراضي_صفّي_يكسيستس_كثير": "dupfilter.filters.DefaultFilter.exists_many",
    "دوبفيلتير_فيلتيرس_باج_صفّي_كاونتير": "dupfilter.filters.PageFilterCounter",
    "دوبفيلتير_فيلتيرس_باج_صفّي_كاونتير_يملك_التالي": "dupfilter.filters.PageFilterCounter.has_next",
    "دوبفيلتير_فيلتيرس_ديكورات_ريسيت": "dupfilter.filters.decorate_reset",
    "دوبفيلتير_فيلتيرس_ديكورات_وارنينج": "dupfilter.filters.decorate_warning",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_اسينك_ريديس_بلوم_صفّي": "dupfilter.filters.redis.bloomfilter.AsyncRedisBloomFilter",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_اسينك_ريديس_بلوم_صفّي_أدرج": "dupfilter.filters.redis.bloomfilter.AsyncRedisBloomFilter.insert",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_اسينك_ريديس_بلوم_صفّي_أدرج_كثير": "dupfilter.filters.redis.bloomfilter.AsyncRedisBloomFilter.insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_اسينك_ريديس_بلوم_صفّي_يكسيستس": "dupfilter.filters.redis.bloomfilter.AsyncRedisBloomFilter.exists",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_اسينك_ريديس_بلوم_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.redis.bloomfilter.AsyncRedisBloomFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_اسينك_ريديس_بلوم_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.redis.bloomfilter.AsyncRedisBloomFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_اسينك_ريديس_بلوم_صفّي_يكسيستس_كثير": "dupfilter.filters.redis.bloomfilter.AsyncRedisBloomFilter.exists_many",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_ريديس_بلوم_صفّي": "dupfilter.filters.redis.bloomfilter.RedisBloomFilter",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_ريديس_بلوم_صفّي_أدرج": "dupfilter.filters.redis.bloomfilter.RedisBloomFilter.insert",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_ريديس_بلوم_صفّي_أدرج_كثير": "dupfilter.filters.redis.bloomfilter.RedisBloomFilter.insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_ريديس_بلوم_صفّي_يكسيستس": "dupfilter.filters.redis.bloomfilter.RedisBloomFilter.exists",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_ريديس_بلوم_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.redis.bloomfilter.RedisBloomFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_ريديس_بلوم_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.redis.bloomfilter.RedisBloomFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_ريديس_بلوم_صفّي_يكسيستس_كثير": "dupfilter.filters.redis.bloomfilter.RedisBloomFilter.exists_many",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_سيمبل_هاش": "dupfilter.filters.redis.bloomfilter.SimpleHash",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_سيمبل_هاش_هاش": "dupfilter.filters.redis.bloomfilter.SimpleHash.hash",
    "دوبفيلتير_فيلتيرس_ريديس_ريديس_صفّي": "dupfilter.filters.redis.RedisFilter",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_اسينك_ريديس_نص_صفّي": "dupfilter.filters.redis.stringfilter.AsyncRedisStringFilter",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_اسينك_ريديس_نص_صفّي_أدرج": "dupfilter.filters.redis.stringfilter.AsyncRedisStringFilter.insert",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_اسينك_ريديس_نص_صفّي_أدرج_كثير": "dupfilter.filters.redis.stringfilter.AsyncRedisStringFilter.insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_اسينك_ريديس_نص_صفّي_يكسيستس": "dupfilter.filters.redis.stringfilter.AsyncRedisStringFilter.exists",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_اسينك_ريديس_نص_صفّي_يكسيستس_كثير": "dupfilter.filters.redis.stringfilter.AsyncRedisStringFilter.exists_many",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_ريديس_نص_صفّي": "dupfilter.filters.redis.stringfilter.RedisStringFilter",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_ريديس_نص_صفّي_أدرج": "dupfilter.filters.redis.stringfilter.RedisStringFilter.insert",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_ريديس_نص_صفّي_أدرج_كثير": "dupfilter.filters.redis.stringfilter.RedisStringFilter.insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_ريديس_نص_صفّي_كونفيرم": "dupfilter.filters.redis.stringfilter.RedisStringFilter.confirm",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_ريديس_نص_صفّي_كونفيرم_كثير": "dupfilter.filters.redis.stringfilter.RedisStringFilter.confirm_many",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_ريديس_نص_صفّي_يكسيستس": "dupfilter.filters.redis.stringfilter.RedisStringFilter.exists",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_ريديس_نص_صفّي_يكسيستس_اند_قفل": "dupfilter.filters.redis.stringfilter.RedisStringFilter.exists_and_lock",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_ريديس_نص_صفّي_يكسيستس_اند_قفل_كثير": "dupfilter.filters.redis.stringfilter.RedisStringFilter.exists_and_lock_many",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_ريديس_نص_صفّي_يكسيستس_كثير": "dupfilter.filters.redis.stringfilter.RedisStringFilter.exists_many",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_اسينك_ريديس_مرتب_ضبط_صفّي": "dupfilter.filters.redis.sortedsetfilter.AsyncRedisSortedSetFilter",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_اسينك_ريديس_مرتب_ضبط_صفّي_أدرج": "dupfilter.filters.redis.sortedsetfilter.AsyncRedisSortedSetFilter.insert",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_اسينك_ريديس_مرتب_ضبط_صفّي_أدرج_كثير": "dupfilter.filters.redis.sortedsetfilter.AsyncRedisSortedSetFilter.insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_اسينك_ريديس_مرتب_ضبط_صفّي_يكسيستس": "dupfilter.filters.redis.sortedsetfilter.AsyncRedisSortedSetFilter.exists",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_اسينك_ريديس_مرتب_ضبط_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.redis.sortedsetfilter.AsyncRedisSortedSetFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_اسينك_ريديس_مرتب_ضبط_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.redis.sortedsetfilter.AsyncRedisSortedSetFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_اسينك_ريديس_مرتب_ضبط_صفّي_يكسيستس_كثير": "dupfilter.filters.redis.sortedsetfilter.AsyncRedisSortedSetFilter.exists_many",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_ريديس_مرتب_ضبط_صفّي": "dupfilter.filters.redis.sortedsetfilter.RedisSortedSetFilter",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_ريديس_مرتب_ضبط_صفّي_أدرج": "dupfilter.filters.redis.sortedsetfilter.RedisSortedSetFilter.insert",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_ريديس_مرتب_ضبط_صفّي_أدرج_كثير": "dupfilter.filters.redis.sortedsetfilter.RedisSortedSetFilter.insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_ريديس_مرتب_ضبط_صفّي_يكسيستس": "dupfilter.filters.redis.sortedsetfilter.RedisSortedSetFilter.exists",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_ريديس_مرتب_ضبط_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.redis.sortedsetfilter.RedisSortedSetFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_ريديس_مرتب_ضبط_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.redis.sortedsetfilter.RedisSortedSetFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_ريديس_مرتب_ضبط_صفّي_يكسيستس_كثير": "dupfilter.filters.redis.sortedsetfilter.RedisSortedSetFilter.exists_many",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_اسينك_ريديس_ضبط_صفّي": "dupfilter.filters.redis.setfilter.AsyncRedisSetFilter",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_اسينك_ريديس_ضبط_صفّي_أدرج": "dupfilter.filters.redis.setfilter.AsyncRedisSetFilter.insert",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_اسينك_ريديس_ضبط_صفّي_أدرج_كثير": "dupfilter.filters.redis.setfilter.AsyncRedisSetFilter.insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_اسينك_ريديس_ضبط_صفّي_يكسيستس": "dupfilter.filters.redis.setfilter.AsyncRedisSetFilter.exists",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_اسينك_ريديس_ضبط_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.redis.setfilter.AsyncRedisSetFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_اسينك_ريديس_ضبط_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.redis.setfilter.AsyncRedisSetFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_اسينك_ريديس_ضبط_صفّي_يكسيستس_كثير": "dupfilter.filters.redis.setfilter.AsyncRedisSetFilter.exists_many",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_ريديس_ضبط_صفّي": "dupfilter.filters.redis.setfilter.RedisSetFilter",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_ريديس_ضبط_صفّي_أدرج": "dupfilter.filters.redis.setfilter.RedisSetFilter.insert",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_ريديس_ضبط_صفّي_أدرج_كثير": "dupfilter.filters.redis.setfilter.RedisSetFilter.insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_ريديس_ضبط_صفّي_يكسيستس": "dupfilter.filters.redis.setfilter.RedisSetFilter.exists",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_ريديس_ضبط_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.redis.setfilter.RedisSetFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_ريديس_ضبط_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.redis.setfilter.RedisSetFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_ريديس_ضبط_صفّي_يكسيستس_كثير": "dupfilter.filters.redis.setfilter.RedisSetFilter.exists_many",
    "دوبفيلتير_فيلتيرس_ريسيت": "dupfilter.filters.Reset",
    "دوبفيلتير_فيلتيرس_ريسيت_جلب_تيمير": "dupfilter.filters.Reset.get_timer",
    "دوبفيلتير_فيلتيرس_ريسيت_ريسيت": "dupfilter.filters.Reset.reset",
    "دوبفيلتير_فيلتيرس_ريسيت_ضبط_تيمير": "dupfilter.filters.Reset.set_timer",
    "دوبفيلتير_فيلتيرس_سقل_SQL_صفّي": "dupfilter.filters.sql.SQLFilter",
    "دوبفيلتير_فيلتيرس_سقل_SQL_صفّي_أدرج": "dupfilter.filters.sql.SQLFilter.insert",
    "دوبفيلتير_فيلتيرس_سقل_SQL_صفّي_أدرج_كثير": "dupfilter.filters.sql.SQLFilter.insert_many",
    "دوبفيلتير_فيلتيرس_سقل_SQL_صفّي_أغلق": "dupfilter.filters.sql.SQLFilter.close",
    "دوبفيلتير_فيلتيرس_سقل_SQL_صفّي_يكسيستس": "dupfilter.filters.sql.SQLFilter.exists",
    "دوبفيلتير_فيلتيرس_سقل_SQL_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.sql.SQLFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_سقل_SQL_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.sql.SQLFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_سقل_SQL_صفّي_يكسيستس_كثير": "dupfilter.filters.sql.SQLFilter.exists_many",
    "دوبفيلتير_فيلتيرس_سقل_سقليت_SQ_ليت_صفّي": "dupfilter.filters.sql.sqlite.SQLiteFilter",
    "دوبفيلتير_فيلتيرس_سقل_ميسقل_اسينك_مي_SQL_صفّي": "dupfilter.filters.sql.mysql.AsyncMySQLFilter",
    "دوبفيلتير_فيلتيرس_سقل_ميسقل_اسينك_مي_SQL_صفّي_أدرج": "dupfilter.filters.sql.mysql.AsyncMySQLFilter.insert",
    "دوبفيلتير_فيلتيرس_سقل_ميسقل_اسينك_مي_SQL_صفّي_أدرج_كثير": "dupfilter.filters.sql.mysql.AsyncMySQLFilter.insert_many",
    "دوبفيلتير_فيلتيرس_سقل_ميسقل_اسينك_مي_SQL_صفّي_إنشاء_تابل": "dupfilter.filters.sql.mysql.AsyncMySQLFilter.create_table",
    "دوبفيلتير_فيلتيرس_سقل_ميسقل_اسينك_مي_SQL_صفّي_يكسيستس": "dupfilter.filters.sql.mysql.AsyncMySQLFilter.exists",
    "دوبفيلتير_فيلتيرس_سقل_ميسقل_اسينك_مي_SQL_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.sql.mysql.AsyncMySQLFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_سقل_ميسقل_اسينك_مي_SQL_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.sql.mysql.AsyncMySQLFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_سقل_ميسقل_اسينك_مي_SQL_صفّي_يكسيستس_كثير": "dupfilter.filters.sql.mysql.AsyncMySQLFilter.exists_many",
    "دوبفيلتير_فيلتيرس_سقل_ميسقل_مي_SQL_صفّي": "dupfilter.filters.sql.mysql.MySQLFilter",
    "دوبفيلتير_فيلتيرس_سقل_وراكل_اسينك_وراكل_SQL_صفّي": "dupfilter.filters.sql.oracle.AsyncOracleSQLFilter",
    "دوبفيلتير_فيلتيرس_سقل_وراكل_وراكل_SQL_صفّي": "dupfilter.filters.sql.oracle.OracleSQLFilter",
    "دوبفيلتير_فيلتيرس_صفّي": "dupfilter.filters.Filter",
    "دوبفيلتير_فيلتيرس_صفّي_أدرج": "dupfilter.filters.Filter.insert",
    "دوبفيلتير_فيلتيرس_صفّي_أدرج_كثير": "dupfilter.filters.Filter.insert_many",
    "دوبفيلتير_فيلتيرس_صفّي_أغلق": "dupfilter.filters.Filter.close",
    "دوبفيلتير_فيلتيرس_صفّي_كاونتير": "dupfilter.filters.FilterCounter",
    "دوبفيلتير_فيلتيرس_صفّي_كاونتير_أدرج_إحصاءات": "dupfilter.filters.FilterCounter.insert_stats",
    "دوبفيلتير_فيلتيرس_صفّي_كاونتير_أدرج_حالة": "dupfilter.filters.FilterCounter.insert_stat",
    "دوبفيلتير_فيلتيرس_صفّي_كاونتير_أي": "dupfilter.filters.FilterCounter.any",
    "دوبفيلتير_فيلتيرس_صفّي_كاونتير_ابيريد": "dupfilter.filters.FilterCounter.appeared",
    "دوبفيلتير_فيلتيرس_صفّي_كاونتير_ريتش": "dupfilter.filters.FilterCounter.reach",
    "دوبفيلتير_فيلتيرس_صفّي_كاونتير_عدد": "dupfilter.filters.FilterCounter.count",
    "دوبفيلتير_فيلتيرس_صفّي_كاونتير_كل": "dupfilter.filters.FilterCounter.all",
    "دوبفيلتير_فيلتيرس_صفّي_يكسيستس": "dupfilter.filters.Filter.exists",
    "دوبفيلتير_فيلتيرس_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.Filter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.Filter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_صفّي_يكسيستس_كثير": "dupfilter.filters.Filter.exists_many",
    "دوبفيلتير_فيلتيرس_ملف_ملف_ريسيت": "dupfilter.filters.file.FileReset",
    "دوبفيلتير_فيلتيرس_ملف_ملف_ريسيت_ريسيت": "dupfilter.filters.file.FileReset.reset",
    "دوبفيلتير_فيلتيرس_ملف_ملف_صفّي": "dupfilter.filters.file.FileFilter",
    "دوبفيلتير_فيلتيرس_ملف_ملف_صفّي_أدرج": "dupfilter.filters.file.FileFilter.insert",
    "دوبفيلتير_فيلتيرس_ملف_ملف_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.file.FileFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_ميموري_ميموري_ريسيت": "dupfilter.filters.memory.MemoryReset",
    "دوبفيلتير_فيلتيرس_ميموري_ميموري_ريسيت_ريسيت": "dupfilter.filters.memory.MemoryReset.reset",
    "دوبفيلتير_فيلتيرس_ميموري_ميموري_صفّي": "dupfilter.filters.memory.MemoryFilter",
    "دوبفيلتير_فيلتيرس_ميموري_ميموري_صفّي_أدرج": "dupfilter.filters.memory.MemoryFilter.insert",
    "دوبفيلتير_فيلتيرس_ميموري_ميموري_صفّي_أدرج_كثير": "dupfilter.filters.memory.MemoryFilter.insert_many",
    "دوبفيلتير_فيلتيرس_ميموري_ميموري_صفّي_يكسيستس": "dupfilter.filters.memory.MemoryFilter.exists",
    "دوبفيلتير_فيلتيرس_ميموري_ميموري_صفّي_يكسيستس_اند_أدرج": "dupfilter.filters.memory.MemoryFilter.exists_and_insert",
    "دوبفيلتير_فيلتيرس_ميموري_ميموري_صفّي_يكسيستس_اند_أدرج_كثير": "dupfilter.filters.memory.MemoryFilter.exists_and_insert_many",
    "دوبفيلتير_فيلتيرس_ميموري_ميموري_صفّي_يكسيستس_كثير": "dupfilter.filters.memory.MemoryFilter.exists_many",
    "دوبفيلتير_وتيلس_ديسيمال_2_سفب": "dupfilter.utils.decimal2sfb",
    "دوبفيلتير_وتيلس_مد_5": "dupfilter.utils.md5",
    "دوبفيلتير_وتيلس_هيكس_2_ب_64": "dupfilter.utils.hex2b64",
    "دوبفيلتير_وتيلس_هيكس_2_سفب": "dupfilter.utils.hex2sfb",
}

DUPFILTER_CONSTS = {
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_RESET_سكريبت": "dupfilter.filters.redis.bloomfilter.RESET_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_أدرج_سكريبت": "dupfilter.filters.redis.bloomfilter.INSERT_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_يكسيستس_AND_أدرج_سكريبت": "dupfilter.filters.redis.bloomfilter.EXISTS_AND_INSERT_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_بلومفيلتير_يكسيستس_سكريبت": "dupfilter.filters.redis.bloomfilter.EXISTS_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_أدرج_سكريبت": "dupfilter.filters.redis.stringfilter.INSERT_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_سترينجفيلتير_يكسيستس_سكريبت": "dupfilter.filters.redis.stringfilter.EXISTS_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_RESET_سكريبت": "dupfilter.filters.redis.sortedsetfilter.RESET_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_أدرج_سكريبت": "dupfilter.filters.redis.sortedsetfilter.INSERT_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_يكسيستس_AND_أدرج_سكريبت": "dupfilter.filters.redis.sortedsetfilter.EXISTS_AND_INSERT_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_سورتيدسيتفيلتير_يكسيستس_سكريبت": "dupfilter.filters.redis.sortedsetfilter.EXISTS_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_RESET_سكريبت": "dupfilter.filters.redis.setfilter.RESET_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_أدرج_سكريبت": "dupfilter.filters.redis.setfilter.INSERT_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_يكسيستس_AND_أدرج_سكريبت": "dupfilter.filters.redis.setfilter.EXISTS_AND_INSERT_SCRIPT",
    "دوبفيلتير_فيلتيرس_ريديس_سيتفيلتير_يكسيستس_سكريبت": "dupfilter.filters.redis.setfilter.EXISTS_SCRIPT",
    "دوبفيلتير_وتيلس_SFB_تشاراكتيرس": "dupfilter.utils.SFB_CHARACTERS",
}

IMPORT_MODULES = ['dupfilter', 'dupfilter.filters', 'dupfilter.filters.file', 'dupfilter.filters.memory', 'dupfilter.filters.redis', 'dupfilter.filters.redis.bloomfilter', 'dupfilter.filters.redis.setfilter', 'dupfilter.filters.redis.sortedsetfilter', 'dupfilter.filters.redis.stringfilter', 'dupfilter.filters.sql', 'dupfilter.filters.sql.mysql', 'dupfilter.filters.sql.oracle', 'dupfilter.filters.sql.sqlite', 'dupfilter.utils']
IMPORT_CHECK = r"(?<![\w.])(?:dupfilter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DUPFILTER_HELP = [
    "# dupfilter - مكتبة dupfilter للغة APL",
]

_DUPFILTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dupfilter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DUPFILTER_CONSTS:
        return DUPFILTER_CONSTS[word]
    if word in DUPFILTER_FUNCS:
        return DUPFILTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DUPFILTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DUPFILTER_TOKEN.sub(_dupfilter_replace, text)
