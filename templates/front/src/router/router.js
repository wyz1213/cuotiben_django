import VueRouter from 'vue-router'

//引入组件
import Index from '../pages'
import Home from '../pages/home/home'
import Login from '../pages/login/login'
import Register from '../pages/register/register'
import Center from '../pages/center/center'
import Forum from '../pages/forum/list'
import ForumAdd from '../pages/forum/add'
import ForumDetail from '../pages/forum/detail'
import MyForumList from '../pages/forum/myForumList'
import Storeup from '../pages/storeup/list'
import News from '../pages/news/news-list'
import NewsDetail from '../pages/news/news-detail'
import payList from '../pages/pay'

import yonghuList from '../pages/yonghu/list'
import yonghuDetail from '../pages/yonghu/detail'
import yonghuAdd from '../pages/yonghu/add'
import timuleixingList from '../pages/timuleixing/list'
import timuleixingDetail from '../pages/timuleixing/detail'
import timuleixingAdd from '../pages/timuleixing/add'
import kechengxinxiList from '../pages/kechengxinxi/list'
import kechengxinxiDetail from '../pages/kechengxinxi/detail'
import kechengxinxiAdd from '../pages/kechengxinxi/add'
import zhishidianList from '../pages/zhishidian/list'
import zhishidianDetail from '../pages/zhishidian/detail'
import zhishidianAdd from '../pages/zhishidian/add'
import cuotiList from '../pages/cuoti/list'
import cuotiDetail from '../pages/cuoti/detail'
import cuotiAdd from '../pages/cuoti/add'
import newstypeList from '../pages/newstype/list'
import newstypeDetail from '../pages/newstype/detail'
import newstypeAdd from '../pages/newstype/add'
import systemintroList from '../pages/systemintro/list'
import systemintroDetail from '../pages/systemintro/detail'
import systemintroAdd from '../pages/systemintro/add'
import discusskechengxinxiList from '../pages/discusskechengxinxi/list'
import discusskechengxinxiDetail from '../pages/discusskechengxinxi/detail'
import discusskechengxinxiAdd from '../pages/discusskechengxinxi/add'
import discusszhishidianList from '../pages/discusszhishidian/list'
import discusszhishidianDetail from '../pages/discusszhishidian/detail'
import discusszhishidianAdd from '../pages/discusszhishidian/add'
import discusscuotiList from '../pages/discusscuoti/list'
import discusscuotiDetail from '../pages/discusscuoti/detail'
import discusscuotiAdd from '../pages/discusscuoti/add'

const originalPush = VueRouter.prototype.push
VueRouter.prototype.push = function push(location) {
	return originalPush.call(this, location).catch(err => err)
}

//配置路由
export default new VueRouter({
	routes:[
		{
      path: '/',
      redirect: '/index/home'
    },
		{
			path: '/index',
			component: Index,
			children:[
				{
					path: 'home',
					component: Home
				},
				{
					path: 'center',
					component: Center,
				},
				{
					path: 'pay',
					component: payList,
				},
				{
					path: 'forum',
					component: Forum
				},
				{
					path: 'forumAdd',
					component: ForumAdd
				},
				{
					path: 'forumDetail',
					component: ForumDetail
				},
				{
					path: 'myForumList',
					component: MyForumList
				},
				{
					path: 'storeup',
					component: Storeup
				},
				{
					path: 'news',
					component: News
				},
				{
					path: 'newsDetail',
					component: NewsDetail
				},
				{
					path: 'yonghu',
					component: yonghuList
				},
				{
					path: 'yonghuDetail',
					component: yonghuDetail
				},
				{
					path: 'yonghuAdd',
					component: yonghuAdd
				},
				{
					path: 'timuleixing',
					component: timuleixingList
				},
				{
					path: 'timuleixingDetail',
					component: timuleixingDetail
				},
				{
					path: 'timuleixingAdd',
					component: timuleixingAdd
				},
				{
					path: 'kechengxinxi',
					component: kechengxinxiList
				},
				{
					path: 'kechengxinxiDetail',
					component: kechengxinxiDetail
				},
				{
					path: 'kechengxinxiAdd',
					component: kechengxinxiAdd
				},
				{
					path: 'zhishidian',
					component: zhishidianList
				},
				{
					path: 'zhishidianDetail',
					component: zhishidianDetail
				},
				{
					path: 'zhishidianAdd',
					component: zhishidianAdd
				},
				{
					path: 'cuoti',
					component: cuotiList
				},
				{
					path: 'cuotiDetail',
					component: cuotiDetail
				},
				{
					path: 'cuotiAdd',
					component: cuotiAdd
				},
				{
					path: 'newstype',
					component: newstypeList
				},
				{
					path: 'newstypeDetail',
					component: newstypeDetail
				},
				{
					path: 'newstypeAdd',
					component: newstypeAdd
				},
				{
					path: 'systemintro',
					component: systemintroList
				},
				{
					path: 'systemintroDetail',
					component: systemintroDetail
				},
				{
					path: 'systemintroAdd',
					component: systemintroAdd
				},
				{
					path: 'discusskechengxinxi',
					component: discusskechengxinxiList
				},
				{
					path: 'discusskechengxinxiDetail',
					component: discusskechengxinxiDetail
				},
				{
					path: 'discusskechengxinxiAdd',
					component: discusskechengxinxiAdd
				},
				{
					path: 'discusszhishidian',
					component: discusszhishidianList
				},
				{
					path: 'discusszhishidianDetail',
					component: discusszhishidianDetail
				},
				{
					path: 'discusszhishidianAdd',
					component: discusszhishidianAdd
				},
				{
					path: 'discusscuoti',
					component: discusscuotiList
				},
				{
					path: 'discusscuotiDetail',
					component: discusscuotiDetail
				},
				{
					path: 'discusscuotiAdd',
					component: discusscuotiAdd
				},
			]
		},
		{
			path: '/login',
			component: Login
		},
		{
			path: '/register',
			component: Register
		},
	]
})
