const base = {
    get() {
        return {
            url : "http://localhost:8080/djangoe7r74rtd/",
            name: "djangoe7r74rtd",
            // 退出到首页链接
            indexUrl: 'http://localhost:8080/djangoe7r74rtd/front/dist/index.html'
        };
    },
    getProjectName(){
        return {
            projectName: "在线错题本的设计与实现"
        } 
    }
}
export default base
