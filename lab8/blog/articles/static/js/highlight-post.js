$(document).ready(function(){
    $('.one-post').hover(function(event){
        $(event.currentTarget).find('.one-post-shadow').animate({opacity: '0.1'}, 300);
    }, function(event){
        $(event.currentTarget).find('.one-post-shadow').animate({opacity: '0'}, 300);
    });
});

// Находим текущую ширину логотипа
var logoWidth = $('.header img').width();
var logoHeight = $('.header img').height();

$('.header img').hover(function(){
    $(this).animate({
        width: logoWidth + 20,
        height: logoHeight + 20
    }, 300);
}, function(){
    $(this).animate({
        width: logoWidth,
        height: logoHeight
    }, 300);
});