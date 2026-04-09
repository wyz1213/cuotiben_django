#coding:utf-8
__author__ = "ila"
from django.db import models
from .model import BaseModel
from datetime import datetime
class cuoti(BaseModel):#错题
	__doc__ = u'''cuoti'''

	__authTables__ = {'zhanghao': 'yonghu', }
	__tablename__ = 'cuoti'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	mingcheng=models.CharField ( max_length=255, null=False, unique=False, verbose_name='名称' )
	cuotitupian=models.TextField   ( null=False, unique=False,  verbose_name='错题图片' )
	suoshukecheng=models.CharField ( max_length=255, null=False, unique=False, verbose_name='所属课程' )
	zhishidian=models.CharField ( max_length=255, null=False, unique=False, verbose_name='知识点' )
	timuleixing=models.CharField ( max_length=255, null=False, unique=False, verbose_name='题目类型' )
	zhengquedaan=models.CharField ( max_length=255, null=False, unique=False, verbose_name='正确答案' )
	cuotifenxi=models.TextField   ( null=False, unique=False,  verbose_name='错题分析' )
	kaodianfenxi=models.TextField   ( null=False, unique=False,  verbose_name='考点分析' )
	zhanghao=models.CharField ( max_length=255, null=False, unique=False, verbose_name='账号' )
	xingming=models.CharField ( max_length=255, null=False, unique=False, verbose_name='姓名' )
	discussnum=models.IntegerField ( null=False, unique=False,verbose_name='评论数' )
	storeupnum=models.IntegerField ( null=False, unique=False,verbose_name='收藏数' )

	class Meta:
		db_table = 'cuoti'
		verbose_name = verbose_name_plural = '错题'


class discusscuoti(BaseModel):#错题评论表
	__doc__ = u'''discusscuoti'''
	__authTables__ = {}
	__tablename__ = 'discusscuoti'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	refid=models.BigIntegerField ( null=False, unique=False,verbose_name='关联表id' )
	userid=models.BigIntegerField ( null=False, unique=False,verbose_name='用户id' )
	avatarurl=models.TextField   ( null=False, unique=False,  verbose_name='头像' )
	nickname=models.CharField ( max_length=255, null=False, unique=False, verbose_name='用户名' )
	content=models.TextField   ( null=False, unique=False,  verbose_name='评论内容' )
	reply=models.TextField   ( null=False, unique=False,  verbose_name='回复内容' )

	class Meta:
		db_table = 'discusscuoti'
		verbose_name = verbose_name_plural = '错题评论表'


class discusskechengxinxi(BaseModel):#课程信息评论表
	__doc__ = u'''discusskechengxinxi'''
	__authTables__ = {}
	__tablename__ = 'discusskechengxinxi'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	refid=models.BigIntegerField ( null=False, unique=False,verbose_name='关联表id' )
	userid=models.BigIntegerField ( null=False, unique=False,verbose_name='用户id' )
	avatarurl=models.TextField   ( null=False, unique=False,  verbose_name='头像' )
	nickname=models.CharField ( max_length=255, null=False, unique=False, verbose_name='用户名' )
	content=models.TextField   ( null=False, unique=False,  verbose_name='评论内容' )
	reply=models.TextField   ( null=False, unique=False,  verbose_name='回复内容' )

	class Meta:
		db_table = 'discusskechengxinxi'
		verbose_name = verbose_name_plural = '课程信息评论表'


class discusszhishidian(BaseModel):#知识点评论表
	__doc__ = u'''discusszhishidian'''
	__authTables__ = {}
	__tablename__ = 'discusszhishidian'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	refid=models.BigIntegerField ( null=False, unique=False,verbose_name='关联表id' )
	userid=models.BigIntegerField ( null=False, unique=False,verbose_name='用户id' )
	avatarurl=models.TextField   ( null=False, unique=False,  verbose_name='头像' )
	nickname=models.CharField ( max_length=255, null=False, unique=False, verbose_name='用户名' )
	content=models.TextField   ( null=False, unique=False,  verbose_name='评论内容' )
	reply=models.TextField   ( null=False, unique=False,  verbose_name='回复内容' )

	class Meta:
		db_table = 'discusszhishidian'
		verbose_name = verbose_name_plural = '知识点评论表'


class forum(BaseModel):#交流论坛
	__doc__ = u'''forum'''
	__authTables__ = {}
	__tablename__ = 'forum'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	title=models.CharField ( max_length=255, null=False, unique=False, verbose_name='帖子标题' )
	content=models.TextField   ( null=False, unique=False,  verbose_name='帖子内容' )
	parentid=models.BigIntegerField ( null=False, unique=False,verbose_name='父节点id' )
	userid=models.BigIntegerField ( null=False, unique=False,verbose_name='用户id' )
	username=models.CharField ( max_length=255, null=False, unique=False, verbose_name='用户名' )
	avatarurl=models.TextField   ( null=False, unique=False,  verbose_name='头像' )
	isdone=models.CharField ( max_length=255, null=False, unique=False, verbose_name='状态' )
	istop=models.IntegerField ( null=False, unique=False,verbose_name='是否置顶' )
	toptime=models.DateTimeField ( null=True, unique=False,verbose_name='置顶时间' )

	class Meta:
		db_table = 'forum'
		verbose_name = verbose_name_plural = '交流论坛'


class kechengxinxi(BaseModel):#课程信息
	__doc__ = u'''kechengxinxi'''
	__authTables__ = {}
	__tablename__ = 'kechengxinxi'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	kechengmingcheng=models.CharField ( max_length=255, null=False, unique=False, verbose_name='课程名称' )
	kechengfengmian=models.TextField   ( null=False, unique=False,  verbose_name='课程封面' )
	kechengxingzhi=models.CharField ( max_length=255, null=False, unique=False, verbose_name='课程性质' )
	shoukeduixiang=models.CharField ( max_length=255, null=False, unique=False, verbose_name='授课对象' )
	xueshi=models.IntegerField ( null=False, unique=False,verbose_name='学时' )
	shoukejiaoshi=models.CharField ( max_length=255, null=False, unique=False, verbose_name='授课教师' )
	shangkedidian=models.CharField ( max_length=255, null=False, unique=False, verbose_name='上课地点' )
	shangkeshijian=models.DateTimeField ( null=True, unique=False,verbose_name='上课时间' )
	shoukejiaoan=models.TextField   ( null=False, unique=False,  verbose_name='授课教案' )
	shoukeneirong=models.TextField   ( null=False, unique=False,  verbose_name='授课内容' )
	discussnum=models.IntegerField ( null=False, unique=False,verbose_name='评论数' )
	storeupnum=models.IntegerField ( null=False, unique=False,verbose_name='收藏数' )

	class Meta:
		db_table = 'kechengxinxi'
		verbose_name = verbose_name_plural = '课程信息'


class news(BaseModel):#公告信息
	__doc__ = u'''news'''
	__authTables__ = {}
	__tablename__ = 'news'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	title=models.CharField ( max_length=255, null=False, unique=False, verbose_name='标题' )
	introduction=models.TextField   ( null=False, unique=False,  verbose_name='简介' )
	typename=models.CharField ( max_length=255, null=False, unique=False, verbose_name='分类名称' )
	name=models.CharField ( max_length=255, null=False, unique=False, verbose_name='发布人' )
	headportrait=models.TextField   ( null=False, unique=False,  verbose_name='头像' )
	clicknum=models.IntegerField ( null=False, unique=False,verbose_name='点击次数' )
	clicktime=models.DateTimeField ( null=True, unique=False,verbose_name='最近点击时间' )
	thumbsupnum=models.IntegerField ( null=False, unique=False,verbose_name='赞' )
	crazilynum=models.IntegerField ( null=False, unique=False,verbose_name='踩' )
	storeupnum=models.IntegerField ( null=False, unique=False,verbose_name='收藏数' )
	picture=models.TextField   ( null=False, unique=False,  verbose_name='图片' )
	content=models.TextField   ( null=False, unique=False,  verbose_name='内容' )

	class Meta:
		db_table = 'news'
		verbose_name = verbose_name_plural = '公告信息'


class newstype(BaseModel):#公告信息分类
	__doc__ = u'''newstype'''
	__authTables__ = {}
	__tablename__ = 'newstype'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	typename=models.CharField ( max_length=255, null=False, unique=False, verbose_name='分类名称' )

	class Meta:
		db_table = 'newstype'
		verbose_name = verbose_name_plural = '公告信息分类'


class storeup(BaseModel):#收藏表
	__doc__ = u'''storeup'''
	__authTables__ = {}
	__tablename__ = 'storeup'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	userid=models.BigIntegerField ( null=False, unique=False,verbose_name='用户id' )
	refid=models.BigIntegerField ( null=False, unique=False,verbose_name='商品id' )
	tablename=models.CharField ( max_length=255, null=False, unique=False, verbose_name='表名' )
	name=models.CharField ( max_length=255, null=False, unique=False, verbose_name='名称' )
	picture=models.TextField   ( null=False, unique=False,  verbose_name='图片' )
	type=models.CharField ( max_length=255, null=False, unique=False, verbose_name='类型' )
	inteltype=models.CharField ( max_length=255, null=False, unique=False, verbose_name='推荐类型' )
	remark=models.CharField ( max_length=255, null=False, unique=False, verbose_name='备注' )

	class Meta:
		db_table = 'storeup'
		verbose_name = verbose_name_plural = '收藏表'


class systemintro(BaseModel):#系统简介
	__doc__ = u'''systemintro'''
	__authTables__ = {}
	__tablename__ = 'systemintro'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	title=models.CharField ( max_length=255, null=False, unique=False, verbose_name='标题' )
	subtitle=models.CharField ( max_length=255, null=False, unique=False, verbose_name='副标题' )
	content=models.TextField   ( null=False, unique=False,  verbose_name='内容' )
	picture1=models.TextField   ( null=False, unique=False,  verbose_name='图片1' )
	picture2=models.TextField   ( null=False, unique=False,  verbose_name='图片2' )
	picture3=models.TextField   ( null=False, unique=False,  verbose_name='图片3' )

	class Meta:
		db_table = 'systemintro'
		verbose_name = verbose_name_plural = '系统简介'


class timuleixing(BaseModel):#题目类型
	__doc__ = u'''timuleixing'''
	__authTables__ = {}
	__tablename__ = 'timuleixing'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	timuleixing=models.CharField ( max_length=255, null=False, unique=False, verbose_name='题目类型' )
	image=models.TextField   ( null=False, unique=False,  verbose_name='图片' )

	class Meta:
		db_table = 'timuleixing'
		verbose_name = verbose_name_plural = '题目类型'


class yonghu(BaseModel):#用户
	__doc__ = u'''yonghu'''
	__loginUser__ = 'zhanghao'
	__loginUserColumn__='zhanghao'
	__authTables__ = {}
	__tablename__ = 'yonghu'
	__authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__authPeople__='是'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	zhanghao=models.CharField ( max_length=255, null=False, unique=False, verbose_name='账号' )
	mima=models.CharField ( max_length=255, null=False, unique=False, verbose_name='密码' )
	xingming=models.CharField ( max_length=255, null=False, unique=False, verbose_name='姓名' )
	xingbie=models.CharField ( max_length=255, null=False, unique=False, verbose_name='性别' )
	youxiang=models.CharField ( max_length=255, null=False, unique=False, verbose_name='邮箱' )
	shoujihaoma=models.CharField ( max_length=255, null=False, unique=False, verbose_name='手机号码' )
	touxiang=models.TextField   ( null=False, unique=False,  verbose_name='头像' )

	class Meta:
		db_table = 'yonghu'
		verbose_name = verbose_name_plural = '用户'


class zhishidian(BaseModel):#知识点
	__doc__ = u'''zhishidian'''
	__authTables__ = {}
	__tablename__ = 'zhishidian'
	__authPeople__='否'#用户表，表属性loginUserColumn对应的值就是用户名字段，mima就是密码字段 
	__sfsh__='否'#表sfsh(是否审核，”是”或”否”)字段和sfhf(审核回复)字段，后台列表(page)的操作中要多一个”审核”按钮，点击”审核”弹出一个页面
	__authSeparate__='否'#后台列表权限
	__thumbsUp__='否'#表属性thumbsUp[是/否]，新增thumbsupnum赞和crazilynum踩字段
	__intelRecom__='否'#智能推荐功能(表属性：[intelRecom（是/否）],新增clicktime[前端不显示该字段]字段（调用info/detail接口的时候更新），按clicktime排序查询)
	__browseClick__='否'#表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1
	__foreEndListAuth__='否'#前台列表权限foreEndListAuth[是/否]；当foreEndListAuth=是，刷的表新增用户字段userid，前台list列表接口仅能查看自己的记录和add接口后台赋值userid的值
	__foreEndList__='否'#表属性[foreEndList]前台list:和后台默认的list列表页相似,只是摆在前台,否:指没有此页,是:表示有此页(不需要登陆即可查看),前要登:表示有此页且需要登陆后才能查看
	__isAdmin__='否'#表属性isAdmin=”是”,刷出来的用户表也是管理员，即page和list可以查看所有人的考试记录(同时应用于其他表)
	addtime=models.DateTimeField ( null=True, unique=False,verbose_name='创建时间' )
	mingcheng=models.CharField ( max_length=255, null=False, unique=False, verbose_name='名称' )
	timuleixing=models.CharField ( max_length=255, null=False, unique=False, verbose_name='题目类型' )
	fengmian=models.TextField   ( null=False, unique=False,  verbose_name='封面' )
	laiyuan=models.CharField ( max_length=255, null=False, unique=False, verbose_name='来源' )
	shiyongfanwei=models.CharField ( max_length=255, null=False, unique=False, verbose_name='适用范围' )
	zhongdiannandian=models.TextField   ( null=False, unique=False,  verbose_name='重点难点' )
	faburiqi=models.DateField ( null=True, unique=False,verbose_name='发布日期' )
	yaodianfenxi=models.TextField   ( null=False, unique=False,  verbose_name='要点分析' )
	discussnum=models.IntegerField ( null=False, unique=False,verbose_name='评论数' )
	storeupnum=models.IntegerField ( null=False, unique=False,verbose_name='收藏数' )

	class Meta:
		db_table = 'zhishidian'
		verbose_name = verbose_name_plural = '知识点'



