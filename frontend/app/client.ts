import axios from "axios";

const api = axios.create({
 baseURL: "http://10.36.114.10:5000",

});

export default api;
