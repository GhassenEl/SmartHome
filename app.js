var createError = require('http-errors');
var express = require('express');
var path = require('path');
var cookieParser = require('cookie-parser');
var logger = require('morgan');
const http = require('http');

const { connectToMongoDB } = require('./db/db');

const body_parser = require('body-parser')

// import models
const HomeModel = require('./models/home.model');

// import routers
const homeRouter = require("./routers/home.router")

var app = express();

require("dotenv").config();

app.use(logger('dev'));
app.use(express.json());
app.use(express.urlencoded({ extended: false }));
app.use(cookieParser());
app.use(express.static(path.join(__dirname, 'public')));
app.use(body_parser.json());


// TODO : router

app.use('/home',homeRouter)



// catch 404 and forward to error handler
app.use(function (req, res, next) {
  next(createError(404));
});

// error handler
app.use(function (err, req, res, next) {
  // set locals, only providing error in development
  res.locals.message = err.message;
  res.locals.error = req.app.get('env') === 'development' ? err : {};



  // retourner l'erreur en JSON
  res.status(err.status || 500).json({
    status: false,
    message: err.message,
    error: req.app.get('env') === 'development' ? err : {}
  });
});

const server = http.createServer(app);
server.listen(process.env.PORT, '0.0.0.0',()=>{
  connectToMongoDB();
  console.log("app is running on port",process.env.PORT);
});

module.exports = app;
