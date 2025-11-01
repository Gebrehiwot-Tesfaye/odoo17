odoo.define('theme_fastec.card_slider', function (require) {
    'use strict';

    var publicWidget = require('web.public.widget');
    var core = require('web.core');

    var CardSliderWidget = publicWidget.Widget.extend({
        selector: '.s_fastec_card_slider',
        disabledInEditableMode: false,

        events: {
            'click .slider-prev': '_onPrevClick',
            'click .slider-next': '_onNextClick',
            'click .slider-dot': '_onDotClick',
        },

        init: function() {
            this._super.apply(this, arguments);
            this.currentIndex = 0;
            this.cardsVisible = 3; // Standard: 3 Karten sichtbar
            this.autoPlayInterval = null;
        },

        start: function () {
            var self = this;
            
            // Elemente finden
            this.$container = this.$('.card-slider-container');
            this.$track = this.$('.card-slider-track');
            this.$cards = this.$('.slider-card');
            this.$prevBtn = this.$('.slider-prev');
            this.$nextBtn = this.$('.slider-next');
            this.$indicators = this.$('.slider-indicators');

            if (this.$cards.length === 0) {
                console.warn('Keine Slider-Karten gefunden');
                return Promise.resolve();
            }

            this.totalCards = this.$cards.length;
            
            // Responsive Anzahl der sichtbaren Karten
            this._updateCardsVisible();
            
            // Indikatoren erstellen
            this._createIndicators();
            
            // Initial state
            this._updateSlider();
            
            // Resize Handler
            $(window).on('resize.cardSlider', _.debounce(function() {
                self._updateCardsVisible();
                self._updateSlider();
            }, 250));

            // Auto-play starten (optional)
            // this._startAutoPlay();

            return Promise.resolve();
        },

        destroy: function() {
            if (this.autoPlayInterval) {
                clearInterval(this.autoPlayInterval);
            }
            $(window).off('resize.cardSlider');
            this._super.apply(this, arguments);
        },

        _updateCardsVisible: function() {
            var windowWidth = $(window).width();
            if (windowWidth <= 576) {
                this.cardsVisible = 1;
            } else if (windowWidth <= 768) {
                this.cardsVisible = 2;
            } else {
                this.cardsVisible = 3;
            }
        },

        _createIndicators: function() {
            if (!this.$indicators.length) return;
            
            this.$indicators.empty();
            
            var maxIndex = Math.max(0, this.totalCards - this.cardsVisible);
            
            for (var i = 0; i <= maxIndex; i++) {
                var $dot = $('<span class="slider-dot" data-index="' + i + '"></span>');
                this.$indicators.append($dot);
            }
        },

        _updateSlider: function() {
            if (!this.$track.length) return;

            // Maximalen Index berechnen
            var maxIndex = Math.max(0, this.totalCards - this.cardsVisible);
            
            // Index begrenzen
            this.currentIndex = Math.max(0, Math.min(this.currentIndex, maxIndex));
            
            // Transform berechnen
            var cardWidth = 100 / this.cardsVisible;
            var translateX = -(this.currentIndex * cardWidth);
            
            // Slider bewegen
            this.$track.css('transform', 'translateX(' + translateX + '%)');
            
            // Button States
            this.$prevBtn.prop('disabled', this.currentIndex <= 0);
            this.$nextBtn.prop('disabled', this.currentIndex >= maxIndex);
            
            // Indikator States
            this.$indicators.find('.slider-dot').removeClass('active');
            this.$indicators.find('.slider-dot[data-index="' + this.currentIndex + '"]').addClass('active');
        },

        _onPrevClick: function(e) {
            e.preventDefault();
            this._stopAutoPlay();
            
            if (this.currentIndex > 0) {
                this.currentIndex--;
                this._updateSlider();
            }
        },

        _onNextClick: function(e) {
            e.preventDefault();
            this._stopAutoPlay();
            
            var maxIndex = Math.max(0, this.totalCards - this.cardsVisible);
            if (this.currentIndex < maxIndex) {
                this.currentIndex++;
                this._updateSlider();
            }
        },

        _onDotClick: function(e) {
            e.preventDefault();
            this._stopAutoPlay();
            
            var index = parseInt($(e.currentTarget).data('index'));
            if (!isNaN(index)) {
                this.currentIndex = index;
                this._updateSlider();
            }
        },

        _startAutoPlay: function(interval) {
            var self = this;
            interval = interval || 5000; // 5 Sekunden Standard
            
            this._stopAutoPlay();
            
            this.autoPlayInterval = setInterval(function() {
                var maxIndex = Math.max(0, self.totalCards - self.cardsVisible);
                
                if (self.currentIndex >= maxIndex) {
                    self.currentIndex = 0; // Zurück zum Anfang
                } else {
                    self.currentIndex++;
                }
                
                self._updateSlider();
            }, interval);
        },

        _stopAutoPlay: function() {
            if (this.autoPlayInterval) {
                clearInterval(this.autoPlayInterval);
                this.autoPlayInterval = null;
            }
        },
    });

    publicWidget.registry.fastecCardSlider = CardSliderWidget;
    
    return CardSliderWidget;
});