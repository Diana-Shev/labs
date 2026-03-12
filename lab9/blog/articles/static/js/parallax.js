$(document).ready(function(){
    var scrolled = 0;
    var $parallaxElements = $('.icons-for-parallax img');
    var $logo = $('.header .logo');

    $(window).scroll(function() {
        scrolled = $(window).scrollTop();
        
        // параллакс для иконок
        for (var i = 0; i < $parallaxElements.length; i++){
            var yPosition = scrolled * 0.15 * (i + 1);
            $parallaxElements.eq(i).css({ 'margin-top': (100 - yPosition) + 'px' });
        }
        
        // параллакс для логотипа
        $logo.css({ 'margin-top': scrolled * 0.05 + 'px' });
    });
});